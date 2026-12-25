# DP Dual-Play Runbook (operations)

Scope: how to run the two Diamond/Pearl instances, verify them, drive a tier, save/evidence, recover, and shut down. Every command below is copy-paste from `pokemon-diamond/`. Source labels: **[DECOMP/WEB]** for game facts (see `DUAL_PLAY_PLAN.md`), **[file]** for tool behavior (cited).

Status legend (A10 phase-1 evidence, phase-1 harness report):
- **PROVEN-INTRO-SMOKE** — real MCP at the intro: launch, `stop`, `tools/list`, `get_state`, bounded `settle` (A10 §1.6/§4). Not a gameplay pass.
- **PROVEN-LIBRARY** — A10 `TypedBootProbe --new-game` on real ROMs (§1.4, addendum): intro→naming→overworld, `enter_text`, `advance_dialogue`, intro `choose`.
- **FAIL-CLOSED** — typed refusal / `Unknown` / `Animation` by design (A10 §2–§3).
- **UNVERIFIED-LIVE** — not observed through MCP. Default for gameplay. No live-pass label is used.

**Phase gate (2026-12-20):** Agent A's phase-2 gate report (A11–A16) does not exist; ports 3030/4040 free. This runbook documents phase-1 truth only. Gameplay stays UNVERIFIED-LIVE / FAIL-CLOSED until that gate is green.

Reuse base: `tools/agent/README.md` (read it in full before the run). Tools are stdlib-only, no network at import; a down server is a hard nonzero exit and no state is invented (`tools/agent/README.md:1-5`).

## 0. Offline verification first (no emulator, no ports)

Run exactly these from `pokemon-diamond/`:
```bash
python3 tools/plan/extract_data.py
python3 tools/plan/check_plan.py --json
python3 tools/plan/check_sources.py
```
Offline doc/data checks; no MCP server required. `tools/plan/` is present and green: `extract_data.py` 0, `check_plan.py --json` **218/218** = 0 (136 baseline + 82 tier checks), `check_sources.py` 0. Re-run them before each play session; resolve every `check_plan.py --json` finding before playing the affected tier.

Also runnable now, no server:
```bash
python3 -m unittest discover -s tools/agent/tests -v
```
(35 tests, static shape fixtures clearly labeled; no network.)

One-command NO-GO check before B14–B16 (runs the three real gates above and rejects A's draft report):
```bash
python3 tools/agent/dp_acceptance_readiness.py
```
Exit 0 means READY-CANDIDATE only — still read A's final report and confirm its live-drive section. Exit 1 blocks the live run. Current A16 final report is FINAL but has RED gates **11 (live starter)** and **12 (live battle)**, so the checker exits 1 with `A report has RED gates: ...`. Known typed blockers: `docs/A_PHASE2_FINDINGS.md`.

## 1. Preflight

### 1.1 Ports and process state
- Diamond MCP `http://127.0.0.1:3030/mcp`, Pearl `http://127.0.0.1:4040/mcp`; the launcher refuses equal ports and already-bound ports (`tools/launch_dp.sh:17-18,71-73`).
- Check before launch (no bind): `lsof -nP -iTCP:3030 -sTCP:LISTEN`, `lsof -nP -iTCP:4040 -sTCP:LISTEN` (launcher uses the same test, `tools/launch_dp.sh:54-63`).
- PID files `.harness/diamond.pid`, `.harness/pearl.pid`; launcher refuses to start a game whose PID is still alive (`tools/launch_dp.sh:84-93`).

### 1.2 Data dirs, saves, session files (isolation)
- `AI_PLAYS_ONLINE_DATA_DIR`: `.harness/diamond-data` / `.harness/pearl-data`; session: `tools/.mcp_session.diamond` / `.mcp_session.pearl` (`tools/agent/README.md:16-38`).
- Saves on disk (verified 2026-12-19, **re-check at first live save**):
  - `.harness/diamond-data/saves/Pokemon - Diamond Version (USA) (Rev 5).dsv`
  - `.harness/pearl-data/saves/Pokemon - Pearl Version (USA) (Rev 5).dsv`
- If either save already exists and a new run is intended, copy it to `.harness/backups/` first (`docs/DUAL_PLAY_PLAN.md §1`; backups dir exists).
- `dp_dual_preflight.py` checks URL/session/data/saves separation and refuses any path inside `~/.ai-plays-online` (`tools/agent/dp_dual_preflight.py:63-78`). Treat any `SEPARATION_FAIL` as a stop condition.

### 1.3 Profiles / health endpoints
- **There is no separate `/health` endpoint.** Health = real `tools/list` + `get_state` on each MCP URL; `dp_dual_preflight.py` does exactly that and prints `profile`, `screen.kind`, `position`, badges, team size, tools (`tools/agent/dp_dual_preflight.py:81-118`). A down server prints `<game> DOWN` and exits 1 — correct fail-closed behavior (`tools/agent/README.md:81-89`).
- Profile ids: `pokemon-diamond` / `pokemon-pearl` . Preflight prints `<no profile/version key>` if the reader does not expose one — nothing is synthesized (`tools/agent/README.md:108-109`); flag that as a reader gap, not a pass.

### 1.4 One-instance probes — A16-LIVE intro/options/save; starter and battle remain RED
Each command needs `MCP_URL` and `MCP_SESSION_FILE`; no default URL (`tools/agent/README.md:18-25`).
`init`/`tools`/`state` exit 0 and return intro state on both ports (A10 §1.6). Do not read an
empty `bag {}` / `money 0` at intro as a reader defect: `bag` is omitted only in COMPACT detail
and `team` only before the starter (coordinator §2).
```bash
# proven at intro (A10 §1.6) — Diamond
MCP_URL=http://127.0.0.1:3030/mcp MCP_SESSION_FILE=tools/.mcp_session.diamond \
  python3 tools/agent/mcp_client.py init
MCP_URL=http://127.0.0.1:3030/mcp MCP_SESSION_FILE=tools/.mcp_session.diamond \
  python3 tools/agent/mcp_client.py tools
MCP_URL=http://127.0.0.1:3030/mcp MCP_SESSION_FILE=tools/.mcp_session.diamond \
  python3 tools/agent/mcp_client.py state

# proven at intro (A10 §1.6) — Pearl (same three, swap URL/session)
MCP_URL=http://127.0.0.1:4040/mcp MCP_SESSION_FILE=tools/.mcp_session.pearl \
  python3 tools/agent/mcp_client.py state
```
Both instances — PROVEN-INTRO-SMOKE (A10 §1.6; coordinator §5: `PREFLIGHT OK: diamond, pearl live and isolated`, both `intro:intro_movie`):
```bash
python3 tools/agent/dp_dual_preflight.py
python3 tools/agent/dp_dual_preflight.py --games pearl,diamond
```

### 1.5 Reader contract gate (UNVERIFIED-LIVE for gameplay)
Confirm on a real `get_state` payload (`docs/GAME_INFO.md §2`, `tools/agent/README.md:91-106`):
- `screen.kind` present and exact (`overworld`, `dialogue:*`, `battle_command`, `move_select`, `party:*`, `move_learn`, intro/title/naming). Orchestrator acts **only** on exact `overworld`.
- `team[]`, `battle.battlers[]`, `bag[]`, `money`, `badges`, `position`, `actions[]`, field-move availability (Defog/Rock Climb DP-specific).
- **Battler moves must be `move:<id> Name (Type, category, power N, ...) pp/max`.** Missing `(Type,` / `power N` / `pp/max` → `BATTLE_DATA_MISSING`, auto_battle fails closed (`tools/dp_bot.py:261-296,444-447`). This is a **hard gate**: do not start a tier until the reader emits it.
- `act` types supported: `go_to`, `interact`, `attack`, `choose`, `advance_dialogue`, `use_item`, `set_options`, `save_game` (overworld only). **Listed ≠ executable**: A10 §3 confirms only intro `continue_game`/`press`/`wait`/`touch`/`drag` live, and library-level `enter_text`/`advance_dialogue`/intro `choose`. Execution of `set_options`, `save_game`, `go_to`, `interact`, `attack` is FAIL-CLOSED / UNVERIFIED-LIVE (A10 §2–§3, §5). Battle screens also carry `Cursor.Hidden` (§2.3) and battle prompts degrade to `Battle(ANIMATION)` (§2.4). Full action→screen→status table: `tools/agent/README.md §Phase-2 interface contract`.

## 2. Launch — PROVEN-INTRO-SMOKE (A10 §1.6/§4)

```bash
# from pokemon-diamond/
tools/launch_dp.sh
```
Defaults: jar `ai-plays-online-screen-mcp.jar`, Java 21 at `/opt/homebrew/opt/openjdk@21`, ROMs under `rom/`, ports 3030/4040, data dirs under `.harness/` (`tools/launch_dp.sh:14-25`). Overrides: `--jar=`, `--diamond=`, `--pearl=`, or env `AI_PLAYS_JAR`, `JAVA_HOME`, `DIAMOND_PORT`, `PEARL_PORT`, `DIAMOND_DATA_DIR`, `PEARL_DATA_DIR`, `CORES_SOURCE` (`tools/launch_dp.sh:1-6`).
Launcher copies/symlinks `~/.ai-plays-online/cores/` into each data dir as runtime-only cores; if source missing it warns and the app may download (`tools/launch_dp.sh:95-113`).
On success prints `launch_dp: OK` with both MCP URLs, data dirs, PIDs, logs. On failure it prints FAILED, leaves pidfiles/logs for `stop_dp.sh`, and exits 1 (`tools/launch_dp.sh:133-155`). Then re-run preflight §1.4.

## 3. Options setup — A16-LIVE (both ROMs), still re-verify in B14

A16 final report row 9 proves `set_options` over MCP on both ROMs: `dp_bot.py options` exit 0,
`detail "text speed fast, battle scene off, battle style set"`, `OPTIONS_VERIFIED` all true;
persisted save u16 `0x00C2` at `0x40060`. Apply once per new game / after soft reset:

```bash
MCP_URL=http://127.0.0.1:3030/mcp MCP_SESSION_FILE=$PWD/tools/.mcp_session.diamond \
  python3 tools/dp_bot.py options
MCP_URL=http://127.0.0.1:4040/mcp MCP_SESSION_FILE=$PWD/tools/.mcp_session.pearl \
  python3 tools/dp_bot.py options
```

Verify from state, never from the action listing alone:
- `state.options` → `text_speed=fast`, `battle_scene=off`, `battle_style=set`;
- the `set_options` entry in `state.actions` ending ` = now` (`fast = now`, `off = now`, `set = now`).

DP specifics (A12/A16): Options is `ListMenu[OTHER]` with `setting:*` ids, and the DP exit row
confirms with A (no LEFT→CONFIRM). If the readback fails, screenshot and log in
`docs/A_PHASE2_FINDINGS.md`; do not press past a typed refusal.

## 4. Driver loops — A16-LIVE intro/options/save; gameplay legs still UNVERIFIED-BY-B

A16 proves intro→overworld, `set_options`, `save_game` on both ROMs; starter and battle are RED
(rows 11–12). The loop below is the contract to execute once those are green. `settle()` at intro
is A16-LIVE (A10 originally: exit 0, no-op, no acts sent). Per-game typed loop
(`docs/BEAT_PLAN.md:7-15`, `docs/DUAL_PLAY_PLAN.md §2`):
1. `settle()` — advance `dialogue:*` / `press_to_continue` / `yes_no` / `move_select` / `move_learn` / evolution; default yes-no to yes; keep unknown menus.
2. If `battle_command`/`move_select`/party battle screens → `auto_battle()` — type-scored, heal at **≤42% HP**, switch fainted, named `switch_to` only. Battler moves need id/type/power/pp or it fails closed.
3. If `overworld` → `go_to(target, avoid_tall_grass=true)` / `interact(target)` / `save_game`. Targets **only** from `get_state.actions`; named-map `go_to` preferred; never blind coordinates.
4. `INTERRUPTED` (`ok:false`, `error.code=="INTERRUPTED"`) is normal — read `screen.kind`, settle/fight, retry the **same** target. Never blind-retry inside a battle or menu.

Dual checkpoint turns (bounded, overworld-only, saves before switch):
```bash
# dry run first (READ only, sends nothing)
python3 tools/agent/dp_dual_orchestrator.py --stage "tier0 Roark saved" --dry-run

# real checkpoint turns (UNVERIFIED-LIVE for gameplay; fail-closed on menus)
python3 tools/agent/dp_dual_orchestrator.py --games diamond,pearl --stage "tier0 Roark saved"
python3 tools/agent/dp_dual_orchestrator.py --turns 3 --stage "tier1 Gardenia" \
  --action '{"type":"go_to","target":"Eterna Gym"}'
```
`--action` takes exactly one typed action JSON object; default `save_game`. A non-save action that leaves a non-overworld screen skips the checkpoint save and reports a refusal; orchestrator exits 1 on any refusal/error (`tools/agent/README.md:61-73`, `dp_dual_orchestrator.py:34-43,90-102,129-137`). **The orchestrator is not a battle driver** — battles stay in the per-game loop.

## 5. Stage execution (tiers 0–8) — UNVERIFIED-LIVE

No tier has been played through MCP. A10 §1.6 reached only `intro:intro_movie`; the boot
probe reached the first Twinleaf overworld at **library level**. Start-menu/Bag/Party/Options
screens, `partyRead=false`, battle cursors `Hidden`, battle prompts, `choose_starter` and
`vs_seeker` remain fail-closed (A10 §2–§3). Do not begin a tier until A's phase-2 gate is green.

- Read `docs/DUAL_PLAY_PLAN.md §5` for the current tier and execute the **shared checklist for both games** in lockstep; switch only at that tier's named save/evidence checkpoint (`DUAL_PLAY_PLAN.md §4`).
- Before each gym/boss: heal at PC, stock Potions/status items, confirm level target from `DUAL_PLAY_PLAN.md §3/§6`, confirm one counter per boss mon; teach TMs/HMs only if no planned boss move is erased (TMs single-use).
- HM discipline: Staraptor = Fly + Defog; Gastrodon = Surf + Waterfall + Ice Beam + (Earthquake or Muddy Water); Bibarel = early Rock Smash/Cut/Strength only, **no Defog** (`docs/TEAM.md §4`, `docs/ITEMS.md §4` — DECOMP `hms[]`).
- Apply every correction in `DUAL_PLAY_PLAN.md §3-5`: move names/levels, Bronzor route, Shellos form, TM13 tags, badge gates, Windworks/Gardenia order, Route 211 to Celestic, Canalave Library event, lake order, Spear Pillar order, Route 224 removal, Volkner lighthouse pre-step + Aurora Beam, Barry's 5 fights, Cynthia's 4 Full Restores + Garchomp Sitrus.
- After boss: verify badge count in `state.badges`, verify field move now works, heal/save, copy evidence, update tracker.

## 6. Save / backup / evidence — UNVERIFIED-LIVE (A10 §2.2, §5.2)

- `save_game` **overworld only** (`tools/dp_bot.py:652-656`) and **execution blocked** on the undecoded start menu (A10 §2.2): it is listed in the field but refuses at the Navigator screen check. The recipe accepts both end screens in tests (A6); no live write+reload round-trip is claimed. The `.sav`/`.dsv` files on disk are libretro battery/savestate artefacts, **not** proof of a `save_game` action.
- `dp_bot.save_game(tag, backup_dir, save_dir)` copies newest `.dsv`/`.sav` by mtime from `$DP_SAVE_DIR`, `.harness/{diamond,pearl}-data/saves` etc. into `$DP_EVIDENCE_DIR` or `<DP>/evidence` with path confinement and timestamp.
- **Verify a save by file**, not by act listing (A10 §5.2): confirm the game's own saves dir contains its `<ROM basename>.sav` (524288 B flash save) / `<ROM basename>.dsv` (524410 B observed, libretro battery/savestate), then copy per `evidence/<game>/README.md` (own data dir only, UTC timestamped folder, get_state JSON manifest, no symlink, no cross-copy, never edit saves).
- Use per-game subdirs `evidence/diamond/`, `evidence/pearl/`. Create if absent (both now carry a `README.md` with the copy convention; no evidence captured yet).
- Save points: after starter, each badge, each HM taught, each new party member, before/after Spear Pillar, League entrance, after Hall of Fame (`docs/BEAT_PLAN.md:12`, `DUAL_PLAY_PLAN.md` tier checkpoints).
- Never touch `~/.ai-plays-online/saves/`. Never copy saves between diamond-data and pearl-data.
- Record save path + tag + screenshot slot in `docs/PROGRESS_TEMPLATE.md` at every checkpoint.

## 7. Stuck recovery

- Same `go_to` fails 3× with no position/dialogue change → `STUCK` → stop, `screenshot()`, re-read `screen.kind`/`actions`, LLM re-plan from screenshot+state, then retry. Never loop forever (`docs/BEAT_PLAN.md:15`, `tools/dp_bot.py:582-589`).
- `INTERRUPTED` → settle/fight, retry same target (§4).
- Non-overworld at a switch → orchestrator refuses; do not force. Finish the screen, save, then switch.
- Battle move string missing type/power → reader defect; fix reader before attacking; no attack otherwise.
- Gym locked → re-check prerequisite (`DUAL_PLAY_PLAN.md` tier + `docs/ROUTE.md §2`): Roark mine talk, Forest badge for Galactic Eterna Building, Relic badge before Surf, Mine before Strength, Canalave Library before lakes. Fog on R210 north is cosmetic; the hard gate is Cynthia's SecretPotion + Old Charm → use R211 (`docs/ROUTE.md §2` WEB, `docs/PUZZLES.md §4`).
- Blackout → back to last PC, money loss only; heal, reload tier target, retry. **No save-state rewind, no RAM/save edits, no cheats** (`docs/BEAT_PLAN.md:115`).
- Puzzle stalls → screenshot fallbacks in `docs/PUZZLES.md §3` (Gardenia hidden trainers, Maylene panels, Wake switches, Byron lifts, Candice slides, Volkner gears). Do not hand `go_to{x,y}` from web pixel coords.

A10 §5 fallbacks (apply until A's phase-2 gate is green):
- **Start-menu dead end** (§5.2): `set_options`/`save_game` are listed but refuse at execution. Screenshot + manual `press`/`touch`; verify options via `state.options` and the `set_options` action `= now`; verify a save by the `.sav`/`.dsv` file in that game's own saves dir. Never infer success from the action listing.
- **Battle cliff** (§5.3): battle screens decode but cursors are `Hidden`, and move-learn/evolution degrade to `Battle(ANIMATION)`. Screenshot before forcing anything; treat `BATTLE_DATA_MISSING` from `dp_bot` as a **hard stop** (fix battler move strings — no attack otherwise).
- **Transient Unknown `0x0204B0A0`** (§5.1, §2.10): one per new game at TV → field load (~frame 46009), resolves to overworld/dialogue in ~2k frames. Do not press blindly; poll and wait it out, then re-read `screen.kind`.
- **Touch choices** (§5.7): port-0 POINTER fix is library-verified (addendum `--touch-action` probe) but not re-driven over shipped MCP. Prefer button paths where both exist; screenshot-verify before assuming a touch `choose`/`touch` landed.
- **Vertical maps** (§5.5): BDHC heights unknown; confirm floor visually before trusting `go_to` height routing in gyms/towers/Victory Road. Collision walking is unaffected.
- **Signs / hidden items** (§5.6): signs read `Animation(CUTSCENE)` — read text from screenshot/`Dialogue` that appears; hidden-item flag ids are untrusted (`-1`).
- **Instance hygiene is load-bearing** (§5.8): one data dir, one port, one session file per game; stop only via `tools/stop_dp.sh`; if launch is refused because a pidfile PID is alive, stop that instance first — never delete pidfiles by hand while java may own the port.

## 8. App restart / shutdown — launch/stop PROVEN-INTRO-SMOKE (A10 §1.6/§4)

- One app dies → relaunch **only that instance** with its own data dir/port; do not restart both unless both are down. Easiest safe path is `tools/stop_dp.sh <name>` then re-run `tools/launch_dp.sh` (check its usage; launcher refuses a still-alive PID, `tools/launch_dp.sh:84-93`). Verify with `dp_dual_preflight.py --games <name>` before resuming that game's own last checkpoint.
- Never copy a save from the healthy game into the restarted one. Resume from the restarted game's own save.
- Full shutdown:
```bash
tools/stop_dp.sh            # stops both; cleans pidfiles (launcher recommends per-game form too)
```
Then confirm ports free (`lsof -nP -iTCP:3030 -sTCP:LISTEN`, same for 4040) and that both games' final saves are copied to `evidence/{diamond,pearl}/` and logged in the tracker.

## 9. Guardrails — ~/.ai-plays-online

- `~/.ai-plays-online/cores/` is a **runtime-only source** for cores (copy/symlink into each data dir). `~/.ai-plays-online/saves/` is **off-limits** — never read/write/copy from it as a run target (`tools/launch_dp.sh:23-25,80-82`; `docs/DUAL_PLAY_PLAN.md §1`).
- Never touch other projects' sources; use only the built jar referenced by the launcher. `pokemon-diamond/tools/**` (`launch_dp.sh`, `mcp_client.py` at tools root, `dp_play.py`) is owned elsewhere; this workstream does not edit it.
- Do not import mechanics or map data from other Pokémon games.
- Do not bind ports 3030/4040 from this documentation workstream; only the launcher/run operator does.
- This author wrote only `docs/DUAL_PLAY_PLAN.md`, `docs/RUNBOOK.md`, `docs/PROGRESS_TEMPLATE.md`.

## 10. Quick reference — command order

```bash
# 0. offline, now
python3 tools/plan/extract_data.py
python3 tools/plan/check_plan.py --json
python3 tools/plan/check_sources.py
python3 -m unittest discover -s tools/agent/tests -v
python3 tools/agent/dp_acceptance_readiness.py   # must be 0 before B14-B16

# 1–2. proven at intro (A10 §1.6) — gameplay actions still fail-closed
tools/launch_dp.sh
python3 tools/agent/dp_dual_preflight.py

# 3. set_options per game (verify fast/off/set = now)

# 4. tier loop: settle -> auto_battle -> go_to -> INTERRUPTED settle/fight/retry
python3 tools/agent/dp_dual_orchestrator.py --stage "tierN <boss> saved" --dry-run
python3 tools/agent/dp_dual_orchestrator.py --games diamond,pearl --stage "tierN <boss> saved"

# 5. save + evidence copy + tracker update, then switch game

# 8. shutdown
tools/stop_dp.sh
```
