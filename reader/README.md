# Reader notes

The run was played through the `ai-plays-online` typed RAM reader over MCP, with two
instances in parallel: `:6060` = Diamond, `:4040` = Pearl. The implementation is the
`ai-plays-online` fork with the Diamond/Pearl typed reader work (private repo
`mrfentmen/ai-plays-online-dp-reader`).

This folder holds the reader design specs used while building the typed reader, plus a
note on the client: `tools/mcp_client.py` is the Python (stdlib-only) MCP client the play
scripts use.
