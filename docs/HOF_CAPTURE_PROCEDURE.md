# HOF / League endgame capture procedure (for Buffy → R-9)

Why: R-9 (Hall-of-Fame / credits decode) is **not shipped**. The addresses are verified; the
missing evidence is **stage→screen semantics**. A live League win must map each HOF stage to
`get_state.screen.kind` / `HallOfFameStage`, the animation kinds, and the timing of
`press_to_continue:the_end`. Capture below is mandatory before R-9 can be implemented/shipped.

## Hard rules
- Typed `get_state` / `act` **only**. No screenshots, OCR, RAM writes, save edits, rewind, cheats,
  fabricated state. Evidence = JSON/`.dsv` on disk.
- **Never press blind**: read state first, choose the next typed action from `get_state` (`screen.kind`,
  `screen.awaiting`, available actions), then act, then read again.
- Do NOT drag Pearl (:4040) through the ceremony — use Diamond-only actions (`mirror.py actd`,
  `play.py diamond raw`, or `mcp_client.py call act`). Everything below is Diamond :6060.
- Foreground commands ≤30 s; no gradle, no JVM edits, no touching the shipped jar.

## Command reference (run from `/Users/<user>/Desktop/pokemon-diamond`)
```sh
# quick before/after sanity (brief, both sides — read only)
python3 .harness/a24-reader/mirror.py read

# full state dump to evidence file (the canonical capture)
MCP_URL=http://127.0.0.1:6060/mcp MCP_SESSION_FILE=.harness/a24-verify-diamond/session \
  python3 tools/mcp_client.py call get_state '{}' > .harness/logs/hof-<NN>-<label>.json

# typed action, Diamond only, logged by mirror
python3 .harness/a24-reader/mirror.py actd '{"type":"advance_dialogue"}' 'hof: advance'

# or typed action / brief state via play.py
python3 .harness/a24-reader/play.py diamond raw '{"type":"advance_dialogue"}'
python3 .harness/a24-reader/play.py diamond state

# save + backup copy (overworld only — see caveat)
python3 .harness/a24-reader/play.py diamond save hof-<NN>-<label>
cp ".harness/a24-verify-diamond/saves/Pokemon - Diamond Version (USA) (Rev 5).dsv" \
   .harness/logs/hof-<NN>-<label>.dsv
```

## Per-transition capture loop (repeat for EVERY screen change)
1. **BEFORE**: `get_state` → dump to `.harness/logs/hof-<NN>-<label>-before.json`; note `screen.kind`,
   `screen.awaiting`, candidate actions.
2. **ACT**: one typed action (`mirror.py actd` / `play.py diamond raw`), with a `why` naming the label.
3. **AFTER**: `get_state` → dump to `.harness/logs/hof-<NN>-<label>-after.json`; confirm the screen
   actually changed (do not assume the action landed).
4. **SAVE COPY** at every overworld checkpoint (save_game only works on overworld) →
   `.harness/logs/hof-<NN>-<label>.dsv` plus whatever `play.py diamond save <tag>` writes under `evidence/`.

Number sequentially (`01`, `02`, …). Use the observed `screen.kind`/`awaiting` as `<label>`, e.g.
`hof-04-battle`, `hof-09-saving`, `hof-12-presenting`, `hof-15-credits`, `hof-16-the_end`,
`hof-17-overworld`. If a kind repeats (each presented mon), still dump every step with a suffix
(`presenting-1`, `presenting-2`, …) — timing/sequence is part of the evidence.

## Transitions to cover (in order)
| # | Transition | Typed action (examples — pick from state) | Save copy? |
|---|---|---|---|
| 01 | Pre-League overworld / heal | none (checkpoint) | **yes** (baseline) |
| 02 | Enter Elite Four room → first battle | `go_to person:N` / `step` | yes (overworld) |
| 03 | Each E4 `battle` → `battle_command` → victory dialogue | `attack move:N`, `advance_dialogue` | after each heal (overworld) |
| 04 | Enter Champion room → Champion battle | `go_to person:N` | yes (before fight) |
| 05 | Champion victory → final dialogue(s) | `advance_dialogue` (every step) | no |
| 06 | Dialogues → HOF recording **SAVING** overlay | `advance_dialogue` / `watch_hall_of_fame` | no |
| 07 | **HOF ceremony stages** (each mon presented → whole team → leaving/exit) | `advance_dialogue` / whatever state offers — one action per captured step | no |
| 08 | HOF exit → credits **init** then credits **main** | `advance_dialogue` / `continue_game` | no |
| 09 | Credits → `press_to_continue:the_end` → overworld | `press_to_continue` / `advance_dialogue` | **yes** (game-clear checkpoint) |

At 06–08 the key unknowns are: does `screen.kind` become `hall_of_fame`, what
`hall_of_fame.stage`/`HallOfFameStage` value appears per step, and whether `animation.kind` reads
`SAVING` vs `CREDITS`. Capture every distinct value.

## Fields to record from each dump
- `screen.kind`, `screen.awaiting`, `screen.text`/`question` (verbatim)
- `animation.kind` (expect `SAVING` during recording, `CREDITS` during credits)
- `hall_of_fame.stage` / `hall_of_fame stage index` if present (Presenting / WholeTeam / Leaving)
- team (`team[].species`, `level`, `hp`), `badges` (count), `money`
- `position` (`map`, `x`, `y`, `facing`)
- `version` and `frame` (emulator frame counter if exposed) + wall-clock timestamp — record exactly
  as returned; label if absent
- the typed action issued and the response `ok`/`performed`/`detail`/`error`

## Verified addresses (ledger: `a24-R9.md`, `reader-progress.md` R-9 — reference only)
- catch task `0x020484F8` (ROM `0x4C4F8` + literal `0x02048760`; countdown `0x12` @ `0x02048604`)
- HOF main `0x0222D7F4` (ROM `0xF6D64` template `{0x0222D5C1, 0x0222D7F5, 0x0222D751, 69}`)
- credits **init** `0x021D74E0` vs **main** `0x021D7748` (ROM `0xF6C04`, overlay id 84) — do not confuse
- HOF stage table `ov69_0222F7D4` at ROM `0x2C2A64`; Presenting loop index @ `0x0222F960`

**Caveat:** these addresses are sound; they are NOT the missing evidence. What is unverified is the
**stage→screen semantics** (which stage index maps to which `HallOfFameStage`/`Screen`), the timing
of `press_to_continue:the_end`, and `SAVING` vs `CREDITS` animation labeling. Also: the game-clear
save flag is a **false positive** (`PlayerProfile_SetGameClearFlag` is set at task creation) — do not
use it as proof; use the captured screens + `.dsv` copies. The reverted fixture decoder is NOT shipped.

## Endgame checklist (tick before handoff)
- [ ] `save_game` + `.dsv` copy at pre-League overworld (baseline)
- [ ] `get_state` before/after every screen transition 01–09, dumped to `hof-*.json`
- [ ] every E4 + Champion battle: victory dialogue captured; save copy after each heal
- [ ] SAVING overlay captured with `animation.kind`
- [ ] every HOF stage (each presented mon → whole team → leaving) captured with stage index + screen.kind
- [ ] credits init AND main both captured; `the_end` prompt captured before pressing
- [ ] final overworld checkpoint: `save_game` + `hof-17-overworld.dsv`
- [ ] every JSON has `version`/`frame`/timestamp; every label files on disk under `.harness/logs/`
- [ ] Pearl :4040 untouched; no jar/gradle/save edits; report any step that could not be captured honestly
