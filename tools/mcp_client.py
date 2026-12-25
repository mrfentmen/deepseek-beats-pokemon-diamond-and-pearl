#!/usr/bin/env python3
"""Env-driven streamable-HTTP MCP client for ONE ai-plays-online instance.

No network at import time. URL and session file come from MCP_URL / MCP_SESSION_FILE
at call time (or explicit Client overrides), so Diamond and Pearl cannot share a
client by accident. Re-init happens once on a stale session.

Public API: Client(url, session_file), tools(), call(name, args), state(), act(), text_of().
CLI: init | tools | state | call <tool> [json-args] | raw <method> [json-params]
"""
import base64
import json
import os
import sys
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PROTO = "2025-03-26"


def decode_response(raw, ctype):
    """Decode an MCP HTTP body (JSON or SSE) into the last JSON-RPC message, or None."""
    if not raw.strip():
        return None
    if "text/event-stream" in ctype:
        msgs = []
        for line in raw.splitlines():
            if line.startswith("data:"):
                s = line[5:].strip()
                if s:
                    msgs.append(json.loads(s))
        return msgs[-1] if msgs else None
    return json.loads(raw)


def text_of(res):
    """Text content of a tools/call result; raise on MCP tool errors."""
    if not isinstance(res, dict):
        raise RuntimeError("MCP call returned non-object: %r" % (type(res).__name__,))
    texts = [c.get("text", "") for c in (res.get("content") or []) if c.get("type") == "text"]
    if res.get("isError"):
        raise RuntimeError("TOOL ERROR: " + "\n".join(texts))
    return "\n".join(texts)


class Client:
    def __init__(self, url=None, session_file=None, timeout=180):
        self.url = url or os.environ.get("MCP_URL")
        if not self.url:
            raise RuntimeError("MCP_URL not set (e.g. MCP_URL=http://127.0.0.1:3030/mcp)")
        self.session_file = (session_file or os.environ.get("MCP_SESSION_FILE")
                             or os.path.join(HERE, ".mcp_session"))
        self.timeout = timeout

    def _post(self, payload, session=None):
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "MCP-Protocol-Version": PROTO,
        }
        if session:
            headers["Mcp-Session-Id"] = session
        req = urllib.request.Request(
            self.url, data=json.dumps(payload).encode(), headers=headers, method="POST"
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                sid = r.headers.get("Mcp-Session-Id")
                raw = r.read().decode("utf-8", "replace")
                ctype = r.headers.get("Content-Type", "")
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")
            raise RuntimeError("HTTP %d: %s" % (e.code, body[:600])) from e
        except urllib.error.URLError as e:
            raise RuntimeError("Cannot reach MCP server at %s: %s" % (self.url, e.reason)) from e
        return decode_response(raw, ctype), sid

    def _load_session(self):
        try:
            with open(self.session_file) as f:
                return f.read().strip() or None
        except OSError:
            return None

    def _save_session(self, sid):
        if sid:
            with open(self.session_file, "w") as f:
                f.write(sid)

    def _rpc(self, method, params=None, notify=False, session=None):
        payload = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            payload["params"] = params
        if not notify:
            payload["id"] = 1
        msg, sid = self._post(payload, session)
        self._save_session(sid)
        if msg is None:
            return None
        if "error" in msg:
            raise RuntimeError("RPC error: " + json.dumps(msg["error"])[:600])
        return msg.get("result")

    def _init(self):
        res = self._rpc("initialize", {
            "protocolVersion": PROTO,
            "capabilities": {},
            "clientInfo": {"name": "dp-dual", "version": "0.1"},
        })
        self._rpc("notifications/initialized", None, notify=True, session=self._load_session())
        return res

    def _with_session(self, fn):
        """Run fn(), re-initializing once if the session is stale (app restarted)."""
        if not self._load_session():
            self._init()
        try:
            return fn()
        except RuntimeError as e:
            msg = str(e).lower()
            if "http 400" in msg or "http 404" in msg or "session" in msg:
                try:
                    os.remove(self.session_file)
                except OSError:
                    pass
                self._init()
                return fn()
            raise

    def tools(self):
        res = self._with_session(lambda: self._rpc("tools/list", {}, session=self._load_session()))
        return (res or {}).get("tools", [])

    def call(self, name, args=None):
        """Full tools/call result; image content saved to <session_file>.images."""
        res = self._with_session(lambda: self._rpc(
            "tools/call", {"name": name, "arguments": args or {}}, session=self._load_session()))
        for i, c in enumerate(res.get("content") or []):
            if c.get("type") == "image" and c.get("data"):
                image_dir = self.session_file + ".images"
                os.makedirs(image_dir, exist_ok=True)
                ext = "jpg" if c.get("mimeType") == "image/jpeg" else "png"
                path = os.path.join(image_dir, "%s_%d.%s" % (name, i, ext))
                with open(path, "wb") as f:
                    f.write(base64.b64decode(c["data"]))
        return res

    def state(self):
        raw = text_of(self.call("get_state"))
        try:
            s = json.loads(raw)
        except ValueError as e:
            raise RuntimeError("get_state returned non-JSON: %s: %r" % (e, raw[:300])) from e
        if not isinstance(s, dict):
            raise RuntimeError("get_state returned non-object JSON: %s" % type(s).__name__)
        return s

    def act(self, a, why="play"):
        raw = text_of(self.call("act", {"action": a, "reasoning": why}))
        try:
            return json.loads(raw)
        except ValueError:
            return {"raw": raw}


def _default():
    return Client()


def tools():
    return _default().tools()


def call(name, args=None):
    return _default().call(name, args)


def state():
    return _default().state()


def act(a, why="play"):
    return _default().act(a, why)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        print(__doc__.strip())
        return 1
    cmd = argv[0]
    try:
        c = Client()
        if cmd == "init":
            res = c._init()
            info = (res or {}).get("serverInfo", {})
            print("server:", info.get("name"), info.get("version"))
            for t in c.tools():
                print("-", t.get("name"), (t.get("description") or "").strip().splitlines()[:1])
            return 0
        if cmd == "tools":
            for t in c.tools():
                print("-", t.get("name"), (t.get("description") or "").strip().splitlines()[:1])
            return 0
        if cmd == "state":
            print(json.dumps(c.state(), ensure_ascii=False)[:12000])
            return 0
        if cmd == "call":
            if len(argv) < 2:
                raise RuntimeError("usage: mcp_client.py call <tool> [json-args]")
            raw = argv[2] if len(argv) > 2 else "{}"
            if raw.startswith("@"):
                with open(raw[1:]) as f:
                    raw = f.read()
            res = c.call(argv[1], json.loads(raw))
            print(text_of(res) or json.dumps(res, ensure_ascii=False))
            return 0
        if cmd == "raw":
            if len(argv) < 2:
                raise RuntimeError("usage: mcp_client.py raw <method> [json-params]")
            params = json.loads(argv[2]) if len(argv) > 2 else {}
            res = c._with_session(lambda: c._rpc(argv[1], params, session=c._load_session()))
            print(json.dumps(res, ensure_ascii=False))
            return 0
    except (RuntimeError, ValueError, OSError) as e:
        print("ERROR: %s" % e, file=sys.stderr)
        return 1
    print(__doc__.strip())
    return 1


if __name__ == "__main__":
    sys.exit(main())
