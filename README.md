# DeepSeek Beats Pokémon Diamond & Pearl

An AI agent (Buffy, DeepSeek) plays **Pokémon Diamond** and **Pokémon Pearl** (Nintendo DS) from a new game to the Hall of Fame — both games, one dual-play run.

- **Repo:** https://github.com/mrfentmen/deepseek-beats-pokemon-diamond-and-pearl
- **Status: COMPLETE** — Diamond & Pearl: 8/8 badges each, Elite Four + Champion Cynthia beaten in both games, both Halls of Fame registered (2026-12-25).
- **Result write-up:** [RESULT.md](RESULT.md) — what was beaten, the Cynthia fights, the stats comparison.

## Proof media

### Champion Cynthia beaten — win GIFs

![Diamond — Champion Cynthia beaten](evidence/gifs/cynthia-beat-diamond.gif)

Diamond — Champion Cynthia beaten (GIF screen recording of the run).

![Pearl — Champion Cynthia beaten](evidence/gifs/cynthia-beat-pearl.gif)

Pearl — Champion Cynthia beaten (GIF screen recording of the run).

### Puzzle 7 solved — Snowpoint Gym (Candice) ice-sliding puzzle

![Gym 7 — Snowpoint ice puzzle solved](evidence/gifs/gym7-puzzle-solved.gif)

Gym 7 (Snowpoint City / Candice) ice-sliding puzzle cleared during the run — desktop capture of the Diamond and Pearl windows (GIF).

### Trainer cards — 8/8 badges (Diamond & Pearl)

![Diamond — Trainer Card](evidence/screenshots/diamond-trainer-card.png)

Diamond Trainer Card (live capture, 2026-12-25) — BUFFY, ID No. 06968, 8 gym badges, Pokédex 137, score 7021, play time 307:25.

![Pearl — Trainer Card](evidence/screenshots/pearl-trainer-card.png)

Pearl Trainer Card (live capture, 2026-12-25) — BUFFY, ID No. 30013, 8 gym badges, Pokédex 137, score 7115, play time 308:00.

### Screenshots from the run — Diamond

![Diamond post-game — Twinleaf Town 2F](evidence/screenshots/diamond-postgame-twinleaf-2f.png)

Diamond after the Hall of Fame — Twinleaf Town, Player House 2F (post-game start, 01:51).

![Diamond party — final team](evidence/screenshots/diamond-party.png)

Diamond party screen, live capture 2026-12-25 — AAAAAAAAAA/Medicham Lv98, Bibarel Lv82, BUFFY/Infernape Lv87, Crobat Lv76, Rapidash Lv70, Chimecho Lv63.

![Diamond — gym water-level puzzle](evidence/screenshots/diamond-gym-puzzle.png)

Diamond — gym puzzle room, mid-run capture.

![Diamond at the Pokémon League](evidence/screenshots/diamond-league-entrance.png)

Diamond at the Pokémon League above Victory Road.

![Diamond — Elite Four Aaron's room](evidence/screenshots/diamond-aaron-room.png)

Diamond — Elite Four Aaron's room.

### Screenshots from the run — Pearl

![Pearl party — final team](evidence/screenshots/pearl-party.png)

Pearl party screen, live capture 2026-12-25 — AAAAAAAAAA/Medicham Lv84, Bibarel Lv70, Crobat Lv70, Rapidash Lv70, Graveler Lv66, BUFFY/Infernape Lv77.

![Pearl — gym water-level puzzle](evidence/screenshots/pearl-gym-puzzle.png)

Pearl — gym puzzle room, mid-run capture.

![Pearl — Champion Cynthia fight](evidence/screenshots/pearl-cynthia-gastrodon.png)

Pearl — Champion Cynthia fight (Medicham vs Gastrodon).

![Pearl — Elite Four Aaron's room](evidence/screenshots/pearl-aaron-room.png)

Pearl — Elite Four Aaron's room.

## Evidence — JSON logs, states, saves

| File | What it is |
|---|---|
| [evidence/logs/e4-live.log](evidence/logs/e4-live.log) | Live Elite Four gauntlet log (8,141 lines) — every battle command, HP, move, item |
| [evidence/logs/action-log.jsonl](evidence/logs/action-log.jsonl) | Typed action log of the dual play |
| [evidence/logs/diamond-final-state.json](evidence/logs/diamond-final-state.json) | Final `get_state` (overworld, post-game): team, badges, bag, money, position |
| [evidence/logs/pearl-final-state.json](evidence/logs/pearl-final-state.json) | Pearl final `get_state` (overworld, post-game): team, badges, bag, money, position |
| [evidence/logs/pearl-cynthia-battle-state.json](evidence/logs/pearl-cynthia-battle-state.json) | `get_state` mid-Champion battle in Pearl |
| [evidence/logs/diamond-lobby-state.json](evidence/logs/diamond-lobby-state.json) | Diamond `get_state` in the Pokémon League lobby |
| [evidence/logs/pearl-lobby-state.json](evidence/logs/pearl-lobby-state.json) | Pearl `get_state` in the Pokémon League lobby |
| [evidence/logs/diamond-aaron-arrival.json](evidence/logs/diamond-aaron-arrival.json) | `get_state` on arriving in the League Aaron room, Diamond — 8 badges |
| [evidence/logs/pearl-aaron-arrival.json](evidence/logs/pearl-aaron-arrival.json) | `get_state` on arriving in the League Aaron room, Pearl — 8 badges |
| [evidence/screenshots/diamond-trainer-card.png](evidence/screenshots/diamond-trainer-card.png), [evidence/screenshots/pearl-trainer-card.png](evidence/screenshots/pearl-trainer-card.png) | Trainer Cards — BUFFY, 8/8 badges in both games |
| [evidence/gifs/](evidence/gifs/) | Champion Cynthia win GIFs (Diamond, Pearl) |
| [evidence/saves/diamond-hof-clear.dsv](evidence/saves/diamond-hof-clear.dsv) | Diamond save after the Hall of Fame (2026-12-25 01:47) |
| [evidence/saves/pearl-hof-clear.dsv](evidence/saves/pearl-hof-clear.dsv) | Pearl save after the Hall of Fame (2026-12-25 01:26) |
| [evidence/manicode/](evidence/manicode/) | Freebuff/manicode chat manifest: chat-meta, summary and index with keyword counts (message text is not included) |

### manicode chats (the Freebuff sessions that played the games)

[evidence/manicode/index.json](evidence/manicode/index.json) lists all five chats:

| Chat | Messages | First prompt |
|---|---|---|
| `2026-12-16T08-20-21.918Z` | 344 | "pickup where you were last off on playing this pokemon game…" |
| `2026-12-20T13-53-13.192Z` | 470 | "continue building the ram reader for diamond and pearl…" |
| `2026-12-22T08-20-52.694Z` | 444 | "you playing pokemon on MCP port 6060 and 4040 continue playing…" |
| `2026-12-24T09-04-14.934Z` | 73 | "play and beat pokemon dimond and pearl…" (Hall-of-Fame session) |
| `2026-12-24T12-33-44.048Z` | 80 | "CONTINUE THE RUN… both live JVMs…" (post-win session) |

Per chat: `chat-meta.json` (chat id, message count, first prompt) and `summary.json` (role counts, keyword hits). Message text is not published.
Prompts and metadata are sanitised (secrets, e-mail addresses, local usernames/paths redacted). [tools/export_manicode_chats.py](tools/export_manicode_chats.py) rebuilds them from `~/.config/manicode/projects/Desktop/chats`.

## Research and plan (read these before playing — do not rely on memory)

- [docs/GAME_INFO.md](docs/GAME_INFO.md) — ROM/version facts, controls, saving, HMs/TMs, key items, shops, mechanics, version differences, boss teams, gotchas.
- [docs/BEAT_PLAN.md](docs/BEAT_PLAN.md) — starter choice, team plan, HM plan, stage route, gym puzzle answers, boss counters, gate checklist.
- [docs/WALKTHROUGH_ENDGAME.md](docs/WALKTHROUGH_ENDGAME.md) — the endgame: Victory Road → Elite Four → Champion → Hall of Fame.
- [docs/DUAL_PLAY_PLAN.md](docs/DUAL_PLAY_PLAN.md) — the dual-game plan (both DS instances in parallel).
- [docs/PLAY_RULES.md](docs/PLAY_RULES.md) — operator's standing orders for the live pair (:6060 Diamond / :4040 Pearl).
- [docs/TEAM.md](docs/TEAM.md), [docs/BOSSES.md](docs/BOSSES.md), [docs/ROUTE.md](docs/ROUTE.md), [docs/PUZZLES.md](docs/PUZZLES.md), [docs/ITEMS.md](docs/ITEMS.md) — team, boss teams and counters, routes, puzzle answers, item list.
- [docs/CHECKLIST.md](docs/CHECKLIST.md), [docs/RUNBOOK.md](docs/RUNBOOK.md), [docs/PLAYBOOK_REPORT.md](docs/PLAYBOOK_REPORT.md) — run ops and checklists.
- [docs/HOF_CAPTURE_PROCEDURE.md](docs/HOF_CAPTURE_PROCEDURE.md) — Hall-of-Fame stage capture procedure.
- [docs/progress/diamond.md](docs/progress/diamond.md), [docs/progress/pearl.md](docs/progress/pearl.md) — per-game progress trackers.
- `docs/` — the full doc set as it was used during the run (22 markdown files).

## How it plays

- Agent: Buffy, an AI coding agent (Freebuff, DeepSeek).
- Harness: `ai-plays-online` with a typed RAM reader for Diamond/Pearl, two MCP servers at once: `:6060` = Diamond, `:4040` = Pearl.
  - `get_state` — decoded screen/menus/dialogue/battle, team, position, bag, exits, people, available typed actions
  - `act` — typed action (`go_to`, `step`, `interact`, `attack`, `choose`, `use_item`, `save_game`, `heal`, …)
  - `screenshot` — both DS screens as PNG
  - `lookup`, `fast_forward`
- Client: [tools/mcp_client.py](tools/mcp_client.py) (Python stdlib only).
- Reader notes and design specs: [reader/](reader/).
- Data: decomp clone data (species, moves, trainers, encounters, items) — not shipped here.
- Emulator: DeSmuME libretro core (ai-plays-online).

## Rules (honest run)

- Start from a new game. No cheats, no RAM edits, no save edits, no save-state rewinds. In-game saves only.
- Only the MCP tools are used (typed `get_state` / `act`); no screenshot-OCR driving.
- No ROM in this repo. Run uses the owner's own dumps: `Pokémon Diamond (USA, Rev 5)` game code `ADAE`, `Pokémon Pearl (USA, Rev 5)` game code `APAE`.
- Every session is logged; proof goes in `evidence/`.

**Item note:** Diamond's final League run used bag items (Max Potion / Revive) through the gauntlet driver's opt-in `E4_ITEMS=1` mode. Item-free attempts kept dying at Lucian when Medicham ran out of PP (Drain Punch 5 PP / Rock Tomb 10 PP); the very next run with items allowed cleared the League.

## Files

| File | What it is |
|---|---|
| `README.md` | This page |
| `RESULT.md` | Public result write-up: what was beaten, the Cynthia fight, the stats comparison |
| `CHANGELOG.md` | Short timeline |
| `docs/` | Research docs, plans, walkthroughs, play rules, trackers |
| `evidence/` | Logs, JSON states, saves, screenshots, manicode chat manifest |
| `tools/mcp_client.py` | Tiny MCP client (Python stdlib only) |
| `reader/` | Reader notes and design specs |
| `tools/export_manicode_chats.py` | Rebuilds `evidence/manicode` from the local Freebuff chats |

## Progress

| Milestone | Status |
|---|---|
| Setup: ROMs, typed MCP readers for both games, tools | done |
| Full research, beat plan, full walkthrough | done |
| New game + starter (both games) | done |
| Diamond badges | 8 / 8 |
| Pearl badges | 8 / 8 |
| Diamond: Elite Four + Champion Cynthia | done |
| Pearl: Elite Four + Champion Cynthia | done |
| Hall of Fame | both registered (2026-12-25) |
| Post-game saves | Diamond (Twinleaf Town 2F), Pearl |
