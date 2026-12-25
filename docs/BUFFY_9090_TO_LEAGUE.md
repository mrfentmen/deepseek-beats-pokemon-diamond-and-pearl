# Port 9090 → Pokémon League — how it was done, and how Buffy repeats it

Proven live 2026-12-24 19:47–19:48 EST on Diamond `:9090`
(`.harness/scratch-diamond-9090`, PID 27412). Final verified state:
`Pokémon League (851,598)`, overworld, 8 badges, team Lv59–73 all full HP.
Evidence: `.harness/logs/drive-9090-to-league.log`,
`.harness/logs/league-9090-final-state.json`,
`.harness/logs/league-9090.png`, driver `.harness/tools/drive_9090_to_league.py`.
In-game `save_game` returned ok at the League (`.dsv` mtime 19:48:14;
note: the `.sav` mtime did **not** move — verify by fresh `get_state`, never by `.sav` mtime).

## The route (from where 9090 was: VR2F (5,33))

Typed MCP acts only (`tools/agent/mcp_client.py`: `get_state` / `act`), all synchronous:

1. `step east` → VR2F (6,33).  ← *step, not go_to: the planner must not improvise north from here.*
2. `step north` → VR2F (6,32). This is the gap tile. Boulder `person:18` was already at
   (6,31) (pushed north once earlier from (6,32)), so this step is a plain walk —
   **assert boulder 18 is still at (6,31) afterwards; if it moved, stop, do not step north again.**
3. `go_to {9,26}`, then `go_to {13,20}` (VR2F, north-east).
4. `go_to {target:"warp:0"}` — warp:0 at VR2F (20,16) → VR1F **(4,37)**.
5. VR1F south waypoints, each `go_to{x,y}`: (10,40) → (13,49) → (16,57) → (16,67) →
   (16,73) → (16,77) → (15,78). At (15,78) the act itself reports
   `took warp:7 … → Pokémon League (851,598)`. Done — `save_game`, re-read state.

Battles: every `go_to` that returns `INTERRUPTED` (wild or trainer) → settle, then
**retry the same target**. Settle = `hunt.other_decide(state,'')` from
`.harness/a24-reader/hunt.py`: wild → `run`, trainer → typed `attack`, dialogue →
`advance_dialogue`, animation → press A. Never advance the waypoint on an interrupt.

## Boulder rules for VR2F (the part that bites)

Fresh tiles: `person:15@(16,28)`, `16@(17,28)`, `17@(16,29)`, `18@(6,32)`, `19@(5,32)`.

- Human-proven main cluster (`.harness/logs/vr-dense-trace.jsonl`): from (17,27)
  step **S** (push 16: 17,28→17,29), step **W** (push 15: 16,28→15,28),
  step **S** (push 17: 16,29→16,30), step **S** (push 17: →16,31), walk west to (5,31),
  step **S** (push 19: 5,32→5,33), pass west, loop (3,35)→(5,34), step **N**
  (push 19 back: 5,33→5,32) landing at **(5,33)** — exactly where this run started
  (by then 15@(15,28), 16@(17,29), 17@(16,30), 18@(6,31), 19@(5,32)).
- Buffy shortcut from (5,34)/(5,33): step E to (6,33), step N through the gap.
  From a *fresh* boulder layout that N step **is** the push (18: 6,32→6,31, player
  lands (6,32)) — also proven (08:01→08:06 in `.harness/logs/buffy-diamond-e4.jsonl`).
  From the layout above, blocker 18 already sits at (6,31) and the N step must not
  push it again. Decide by the boulder's actual tile in `get_state`, not by assumption:
  push **north once only**, never sideways into the (5,32)/(6,32) gap, never a second north.
- A step into a boulder opens the Strength dialogue — settle it (`advance_dialogue`)
  before any further step, and re-check both tiles after.

Ignore the older long way as the primary plan: human east route → warp:1 (23,26) →
VR1F (7,47) → B1F → … → (34,4) warp (`vr_drive.py` WP list) also reaches the League,
but it is ~80 waypoints through Rock-Climb walls and is what kept stalling.

## Why Buffy couldn't repeat it (live bugs; her instances are :6060 Diamond + :4040 Pearl)

1. **Instance/port confusion is only for the operator, not Buffy:** her games ARE
   :6060/:4040 via `mirror.client(...)`. A driver hardcoded to :9090 (or env-left
   at :6060) will silently drive the wrong game — always pass url+session explicitly
   per instance (the generalized driver takes `MCP_URL`/`MCP_SESSION_FILE`/`DRIVE_LABEL`).
2. **Threaded fire-and-forget.** `buffy_league2.py` fires acts in daemon threads and polls;
   a wild battle interrupts a `go_to`/step, the loop fires the *next* act into the battle
   (logs: repeated `press a` / `attack` ERRs), and a boulder step can be lost or doubled.
   Synchronous acts + settle-and-retry-same-target removes this class entirely.
3. **Crash on the replay path.** `.harness/tools/replay_steps.py` line 63 `stall += 1` —
   `stall` is never defined (`NameError`, see `replay-runfights2.log`); it also blindly
   `go_to warp:0` on every map change.
4. **Truncated state.** `mcp_client.py state` CLI prints only the first 12000 chars
   (invalid JSON). Parse `Client.state()` in-process instead.

## How Buffy does it (copy-paste)

```python
import sys; sys.path.insert(0,'tools/agent'); sys.path.insert(0,'.harness/a24-reader')
from mcp_client import Client
c = Client(url='http://127.0.0.1:9090/mcp', session_file='.harness/session-9090', timeout=240)
```

Then either run the proven driver — `python3 .harness/tools/drive_9090_to_league.py 1800`
(it is resume-aware: it picks its start waypoint from the live position — VR2F west side,
VR1F, or already-League) — or replicate its loop: `settle()` with `hunt.other_decide`,
`step east`/`step north` at the gap with the person:18 assertion, the `go_to` chain above,
`warp:0`, VR1F south chain to (15,78)/warp:7, `save_game`, and verify with a fresh
`get_state` (`map == "Pokémon League"`, x/y 851,598) plus a `screenshot`.
Each failed `go_to` gets 4 attempts with settling between; on STUCK it prints position,
people and exits — inspect that before trying anything else.

## UPDATE 2026-12-24 20:03 — all the way to the Elite Four (Aaron's room)

The south-plateau arrival above is a dead end for the E4 (sealed ledge;
`go_to warp:1`/`exit:east` both refuse `requires_intermediate_warp`; Surf to
Route 223 also refuses east). The working chain, proven live on :9090 with
`.harness/tools/drive_9090_to_e4.py` (same settle/retry discipline):

1. From south plateau: `go_to exit:south` (Surf) → Route 223, `go_to exit:north`
   back, `go_to warp:2` → VR1F (15,78). (Or just take warp:7 back in.)
2. VR1F west section north: (16,77)→(16,73)→(16,67)→(16,57)→(13,49), then
   `go_to warp:0` (4,37) → VR2F (20,16). The middle band is a different height
   level from here — unreachable directly; it needs the 2F intermediate warp.
3. **Boulders reset on map re-entry** (this is a repeat-run killer). Fresh VR2F
   tiles again: 15@(16,28) 16@(17,28) 17@(16,29) 18@(6,32) 19@(5,32).
   `step` into a boulder is refused — use typed `push` (checks behind-tile +
   other-side reachability, else nothing moves):
   `push person:16 south` →17,29; `push person:15 west` →15,28;
   `push person:17 south` ×2 →16,31 (16,32 also fine/human-final).
   Push success is judged by the **boulder's tile**, not the player's
   (the push act can time out mid-animation leaving the player in place).
4. West chain to (5,31); `push person:19 south` →5,33; walk (3,32)→(3,35)→(5,35);
   **smash** the Rock Smash rock `person:29` at (5,34) (`interact person:29`,
   answer yes — `hunt.other_decide` settle does this); `push person:19 north`
   →5,32; east side **north of boulder 21** via (23,35) (never target (23,37),
   it sits there): (6,33)→(9,33)→(9,35)→(12,37)→(17,36)→(21,37)→(23,35)
   →(23,34)→(23,31)→(23,27).
5. `go_to{target:"warp:1"}` (23,26) → VR1F middle (7,47). Stepping onto a warp
   tile alone does not warp; `go_to` on the warp tile does, and lands you on the
   *next* waypoint's map — drivers must advance on arrival map, not fail.
   Middle band: (12,47)→(15,48)→(19,48)→(22,48)→(22,53)→(19,53)→(16,49)
   →(17,42)→(25,42)→(33,42)→(41,42)→ `go_to` (42,41) warp:2 → B1F (4,39).
6. B1F proven chain (see `vr_drive.py` WP): …→(4,20)→ `go_to` (3,22) warp
   → VR1F (41,24) → (29,24)→(29,36)→(35,37)→(38,37 Rock Climb)→(38,6)→(37,3)
   → `go_to` (34,4) warp:8 → **League upper plateau (853,582)**.
7. North past Barry (`person:1`@(849,580); walking the (851,580)→(849,575)
   line bypasses his trigger — no battle fought): (848,565)→(847,560)
   → `go_to` (847,559) warp:1 → **Lobby 1F (11,11)**.
8. Heal: `go_to person:3` (nurse) then `{"type":"heal"}` → party full; `save_game`.
9. `go_to warp:0` (11,2) → Entrance (4,15). Corridor `go_to` refuses
   (`requires_intermediate_warp`, height flag) — walk it with repeated
   `step north` (13 tiles, (4,15)→(4,2)); the last step takes warp:0
   → **Aaron Room (8,9)**, Aaron `person:0` at (8,5). `save_game` there.
   Final verified: Aaron Room (8,9), overworld, team Lv59–73 full HP,
   screenshot `.harness/logs/aaron-room-9090.png`. Aaron battle not started.

Evidence: `.harness/logs/drive-9090-to-e4.log`, `aaron-room-arrival.json`,
`lobby-healed.json`, `league-entrance-state.json`.

## UPDATE 2026-12-24 20:15 — both Buffy games (:6060 Diamond, :4040 Pearl) at the Elite Four

Fresh `get_state` at 20:16 shows BOTH games in
`Pokémon League (Pokemon League Aaron Room)` at (8,9), overworld, 8 badges,
team full HP, `save_game` ok. Aaron `person:0` is at (8,5); his battle was NOT
started.

How (the same driver, env-generalized — one command per game, run in parallel):

```sh
cd /Users/<user>/Desktop/pokemon-diamond
MCP_URL=http://127.0.0.1:6060/mcp MCP_SESSION_FILE=$PWD/.harness/a24-verify-diamond/session \
  DRIVE_LABEL=6060-diamond python3 .harness/tools/drive_9090_to_e4.py 2400
MCP_URL=http://127.0.0.1:4040/mcp MCP_SESSION_FILE=$PWD/.harness/a22-data-pearl/session-reader \
  DRIVE_LABEL=4040-pearl python3 .harness/tools/drive_9090_to_e4.py 2400
```

Resume-aware: 6060 started at VR2F (3,32) after the first pushes, 4040 at the
fresh VR2F (17,27); both finished with the lobby heal → `warp:0` → 13× `step north`
→ Aaron Room.

One driver fix found live: the old LG waypoint list targeted (849,580), which
is Barry's tile (`person:1`) — `go_to` refuses it with NOT_AVAILABLE and the
driver STUCK at (851,580) on both games. The proven bypass is
(851,580) → (849,575) → (848,565) → (847,560) → `go_to` (847,559) warp:1
(line 95 of the driver now uses that). Barry battle NOT triggered.

Evidence per game: `.harness/logs/<label>-aaron-arrival.json`,
`.harness/logs/<label>-aaron-room.png` (MCP screenshot copy),
`.harness/logs/drive-<label>-stdout.log`, plus the saves
(`.harness/a24-verify-diamond/saves/…dsv`, `.harness/a22-data-pearl/saves/…dsv`,
mtime 20:15). Pre-drive backups: `.harness/backups/*-pre-e4-20261224-200708.*`.

Operator rule for the Elite Four: do NOT start Aaron yet; use NO potions or
power-ups in E4 battles — farm first (100+ rounds), then challenge from this
saved spot.
