#!/usr/bin/env python3
"""Extract trimmed message excerpts from the Freebuff/manicode chats that
played Pokemon Diamond & Pearl.

Reads  ~/.config/manicode/projects/Desktop/chats/<chat>/chat-messages.json
Writes evidence/manicode/<chat>/chat-meta.json + summary.json + index.json.
Message text is NOT exported. Streams the JSON array so the multi-hundred-MB
chats do not need to be loaded whole. Prompts/meta are sanitised.
"""
import json
import os
import re
import sys

BASE = os.environ.get('MANICODE_CHATS', os.path.expanduser('~/.config/manicode/projects/Desktop/chats'))
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), 'evidence', 'manicode')

KEYWORDS = ('POKEMON', 'DIMOND', 'PEARL', 'DIAMOND')

SECRET_RX = re.compile(
    r'(sk-[A-Za-z0-9_\-]{12,}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|'
    r'AIza[0-9A-Za-z_\-]{20,}|xox[baprs]-[A-Za-z0-9\-]{10,}|eyJ[A-Za-z0-9_\-]{20,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,})')
EMAIL_RX = re.compile(r'[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}')
PATH_RX = re.compile(r'(/Users/|/home/|[A-Za-z]:\\\\Users\\\\)([^/\\\s"\']+)')


def redact(s):
    return SECRET_RX.sub('[REDACTED]', s)


def sanitize(s):
    """Strip secrets, e-mails and personal paths (usernames) from text."""
    s = redact(s)
    s = EMAIL_RX.sub('[email]', s)
    s = PATH_RX.sub(lambda m: m.group(1) + '<user>', s)
    return s


def text_of(c):
    if c is None:
        return ''
    if isinstance(c, str):
        return c
    if isinstance(c, list):
        parts = []
        for b in c[:40]:
            if isinstance(b, dict):
                t = str(b.get('type') or '')
                if t == 'text':
                    parts.append(str(b.get('text') or ''))
                elif 'image' in t.lower():
                    parts.append('[image]')
                else:
                    parts.append(json.dumps(b)[:200])
            else:
                parts.append(str(b)[:200])
        return '\n'.join(parts)
    return json.dumps(c)[:500]


def stream_list(path, chunk=1 << 22):
    """Yield elements of a top-level JSON array without loading the file."""
    dec = json.JSONDecoder()
    with open(path, 'r', encoding='utf-8', errors='replace') as f:
        buf = ''
        i = 0
        eof = False
        while True:
            buf += f.read(chunk)
            s = buf.lstrip()
            if s:
                i = len(buf) - len(s)
                if s[0] == '[':
                    i += 1
                    break
            if not buf:
                return
        while True:
            while i < len(buf) and buf[i] in ' \n\r\t,':
                i += 1
            if i >= len(buf):
                if eof:
                    return
                more = f.read(chunk)
                if not more:
                    eof = True
                buf += more
                if i > (1 << 21):
                    buf = buf[i:]
                    i = 0
                continue
            if buf[i] == ']':
                return
            try:
                obj, end = dec.raw_decode(buf, i)
            except ValueError:
                more = f.read(chunk)
                if not more:
                    return
                buf += more
                continue
            i = end
            yield obj
            if i > (1 << 21):
                buf = buf[i:]
                i = 0


def main():
    os.makedirs(OUT, exist_ok=True)
    index = []
    for name in sorted(os.listdir(BASE)):
        d = os.path.join(BASE, name)
        meta_p = os.path.join(d, 'chat-meta.json')
        if not os.path.isfile(meta_p):
            continue
        try:
            meta = json.load(open(meta_p))
        except Exception:
            continue
        fp = str(meta.get('firstPrompt') or '')
        if name == '2026-12-19T05-30-29.755Z':
            continue  # other-game session, not part of this run
        # read messages
        msgs_p = os.path.join(d, 'chat-messages.json')
        hits = {'diamond': 0, 'pearl': 0, 'diamond_port': 0, 'pearl_port': 0}
        from collections import Counter
        variants = Counter()
        n_msgs = 0
        first_ts = last_ts = None
        try:
            for i, m in enumerate(stream_list(msgs_p)):
                if not isinstance(m, dict):
                    continue
                txt = text_of(m.get('content'))
                lo = txt.lower()
                hits['diamond'] += lo.count('diamond') + lo.count('dimond')
                hits['pearl'] += lo.count('pearl')
                hits['diamond_port'] += lo.count('6060')
                hits['pearl_port'] += lo.count('4040')
                variants[m.get('variant')] += 1
                if first_ts is None:
                    first_ts = m.get('timestamp')
                last_ts = m.get('timestamp')
                n_msgs += 1
                if i >= 2000:
                    break
        except Exception as e:  # noqa: BLE001
            print('  stream error', name, repr(e)[:120])
        if not n_msgs:
            continue
        relevant = (any(k in fp.upper() for k in KEYWORDS)
                    or hits['diamond'] + hits['pearl'] > 20
                    or hits['diamond_port'] + hits['pearl_port'] > 0
                    or 'JVM' in fp.upper())
        if not relevant:
            continue
        od = os.path.join(OUT, name)
        os.makedirs(od, exist_ok=True)
        safe_meta = dict(meta)
        safe_meta['firstPrompt'] = sanitize(fp)
        json.dump(safe_meta, open(os.path.join(od, 'chat-meta.json'), 'w'), ensure_ascii=False, indent=1)
        info = {
            'chat_id': name,
            'messageCount': meta.get('messageCount'),
            'firstPrompt': sanitize(fp)[:300],
            'variants': dict(variants),
            'keywordHits': hits,
            'excerptMessages': n_msgs,
            'firstTimestamp': first_ts,
            'lastTimestamp': last_ts,
        }
        json.dump(info, open(os.path.join(od, 'summary.json'), 'w'), ensure_ascii=False, indent=1)
        index.append(info)
        print('wrote', name, info['variants'], 'hits', hits)
    json.dump(index, open(os.path.join(OUT, 'index.json'), 'w'), ensure_ascii=False, indent=1)
    print('chats included:', len(index))


if __name__ == '__main__':
    main()
