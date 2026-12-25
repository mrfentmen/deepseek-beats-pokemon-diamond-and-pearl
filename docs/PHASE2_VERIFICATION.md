# B13 — Phase 2 offline ladder verification (Diamond + Pearl)

Author: subagent B13. Date: 2026-12-20. **Offline only.** No emulator run, no port
bound, no MCP call, no `[LIVE]` claim. Agent A's phase-2 gate report does not
exist in this checkout; no MCP server is listening. Every game step below stays
**UNVERIFIED-LIVE** until A's gate is green and a live transcript proves it.

Source of truth for tier order: `docs/DUAL_PLAY_PLAN.md` §5. Data-derived checks
live in `tools/plan/check_plan.py`; key items and several story steps are
`WEB`/`UNVERIFIED` in their source docs and are checked for honest presence only,
never promoted to decomp fact.

## 1. Per-tier “must-see state” (exit evidence)

Legend: **MACHINE-CHECKABLE** = a field/value a checkpoint tool can compare from
`get_state` (and, offline, a presence check against extracted data/DUAL §5);
**MANUAL/VISUAL** = no parseable source or no decoded screen — screenshot and
`state.actions`, never a fake check. Badge counts are per game (8 per game, 16
total, no post-game). Tier 7 earns no badge; the count stays 7 until Volkner.

| Tier | Exit badge / boss | `state.badges` | `state.bag` | `state.team` | `screen.kind` | Manual/visual |
|---|---|---|---|---|---|---|
| 0 | Coal / Roark | MACHINE-CHECKABLE — count 0 at starter save; count 1 with `Coal` after Roark | MACHINE-CHECKABLE — Poké Balls, Potions, `HM06 Rock Smash`; `state.options` fast/off/set = now | MACHINE-CHECKABLE — Chimchar line + Starly/Bidoof/Shinx; ≥3 caught | MANUAL/VISUAL — intro/naming `Keyboard` and transient `Unknown 0x0204B0A0` undecoded; literal `overworld` at save point only | intro/title/naming, briefcase starter, field-load Unknown, Roark mine talk |
| 1 | Forest / Gardenia | MACHINE-CHECKABLE — count 2 with `Coal`, `Forest` | MACHINE-CHECKABLE — `Works Key`, `Bicycle`, `HM01 Cut` (acquisition WEB; bag presence checkable) | MACHINE-CHECKABLE — Cut carrier (Bibarel `hms[1]`), Lv22+ | MACHINE-CHECKABLE — `overworld` at Eterna PC checkpoint | Cheryl partner doubles, 4 hidden Eterna trainers, Mars trigger tile |
| 2 | Cobble / Maylene | MACHINE-CHECKABLE — count 3 with `Cobble` | MACHINE-CHECKABLE — `Bicycle`, `Vs. Seeker` (item id `null` in decomp — name match only), `HM02 Fly`, `HM04 Strength` held | MACHINE-CHECKABLE — Fly on Staraptor (`hms[2]=2,5`); Lv30+ | MACHINE-CHECKABLE — `overworld` at Veilstone PC | Maylene sliding panels, Contest Hall first-visit scene, Barry 2 tile |
| 3 | Fen / Wake | MACHINE-CHECKABLE — count 4 with `Fen` | MACHINE-CHECKABLE — `HM05 Defog`; safari skipped | MACHINE-CHECKABLE — Defog on Staraptor (`hms` contains 5); Bibarel `hms[]=[1,3,4,6,7,8]` lacks 5 | MACHINE-CHECKABLE — `overworld` at Pastoria PC | Great Marsh Defog NPC, water-switch order, Barry 3 tile |
| 4 | Relic / Fantina | MACHINE-CHECKABLE — count 5 with `Relic` | MACHINE-CHECKABLE — `Old Charm` at acquisition (then handed over), `HM03 Surf` | MACHINE-CHECKABLE — Surf on Gastrodon (`hms` contains 3); Lv36+ | MACHINE-CHECKABLE — `overworld` at Hearthome PC; “Surf genuinely usable” is a live action result → MANUAL/VISUAL | Psyduck/Old Charm acquisition (WEB), math-door floor wiring |
| 5 | Mine / Byron | MACHINE-CHECKABLE — count 6 with `Mine` | MACHINE-CHECKABLE — `HM04 Strength` now usable | MACHINE-CHECKABLE — Strength on Bronzong/Gastrodon/Bibarel (`hms` contains 4); Lv39+ | MACHINE-CHECKABLE — `overworld` at Canalave PC; Library event text → MANUAL/VISUAL | Byron lifts/platforms, Barry 4 drawbridge, Library event |
| 6 | Icicle / Candice | MACHINE-CHECKABLE — count 7 with `Icicle` | MACHINE-CHECKABLE — `HM08 Rock Climb`, `TM13 Ice Beam` (Game Corner 10,000 coins DECOMP; R216 tile WEB) | MACHINE-CHECKABLE — `TM13` on Gastrodon from `team.json planned_moves`; Rock Climb carrier (`hms` contains 8); Lv42+ | MACHINE-CHECKABLE — `overworld` at Snowpoint PC | ice-slide momentum, R216 field tile |
| 7 | story climax / no badge | MACHINE-CHECKABLE — count stays 7 (do **not** expect an 8th badge here) | MACHINE-CHECKABLE — `Storage Key` → `Galactic Key`, `Master Ball` verify `bag[]` never assume, 20+ Ultra Balls + Revives | MACHINE-CHECKABLE — party ~44–47, Ice Beam still on Gastrodon | MACHINE-CHECKABLE — `overworld` save tile before pillar; battle screens MANUAL/VISUAL until A13/A14 | Galactic event↔trainer-index mapping (INFERRED), legendary Lv47 (WEB), pillar event order (WEB) |
| 8 | Beacon / Volkner → HoF | MACHINE-CHECKABLE — count 8, all eight names incl `Beacon` | MACHINE-CHECKABLE — `HM07 Waterfall`, League stock (Full Restore etc.), final saves copied to each `evidence/` | MACHINE-CHECKABLE — Waterfall on Gastrodon (`hms` contains 7), E4 entry 61–63, Garchomp answer TM13 | MACHINE-CHECKABLE — `overworld` at League PC; HoF/credits screens MANUAL/VISUAL | Volkner gears, Barry final trigger tile, Victory Road BDHC floor heights |

The offline checker maps badge → boss (`bosses.json gym_order`), badge → gated HM
(`items.json hm_badge_gates` / `hm_items`) and badge → prize TM
(`items.json badge_tm_prizes`), then asserts each tier's DUAL §5 text carries
those values, its exit-criteria clauses, its key items and its boss. `TIER7_*`
checks the lake order, Cyrus/Dialga/Palkia and the four Mt. Coronet HMs; there
is no badge/TM check for tier 7 because none exists. All such checks are text
and data presence checks — they do not claim any in-game state.

### 1.1 A10 fail-closed list cross-check (why several fields are MANUAL/VISUAL)

Quoted from `.harness/agent-reports/A10.md` §5 rows and
the phase-1 harness report §2/§3 (read-only):

| A10 marker (exact wording) | Impact on tier evidence |
|---|---|
| `partyRead=false` → field moves `FieldMoveAccess.NotSupported`; `use_field_move` / `fly` refuse typed | HM usability (tiers 0–8) cannot be checked live yet; bag/team HM presence still MACHINE-CHECKABLE |
| `field start-menu/bag/party/OPTIONS screens undecoded` → `set_options` + `save_game` execution blocked | tier-0 options and save/reload are MANUAL/VISUAL until A11/A12 |
| `battle cursors Cursor.Hidden` → `attack` / battle `choose` fail closed; `BATTLE_DATA_MISSING` is a hard stop | boss defeat / badge acquisition via battle is MANUAL/VISUAL until A13/A14 |
| `choose_starter` → no `Screen.StarterChoice`, refused typed | tier-0 starter step is MANUAL/VISUAL until A14 |
| `transient Unknown 0x0204B0A0 ×1 per new game` | first field load must be waited out, not pressed through (A12) |
| `battle yes/no, move-learn, evolution, post-battle → Battle(ANIMATION)`; `safari/Pal Park battle → Unknown`; `signpost → Animation(CUTSCENE)` | settle-driven steps stay MANUAL/VISUAL |
| `vs_seeker` not exposed → `dp_bot` fails closed; `tune_radio → NotInThisGame` | tier-2 XP grind is manual; no reader action exists |
| `fnMapTransitionTasks empty`, `hiddenItemFlagBase=-1`, BDHC heights unknown (guarded) | warp/floor/hidden-item steps stay MANUAL/VISUAL |

## 2. DUAL_PLAY_PLAN §5 reconciliation (read-only; no edits to ROUTE/PUZZLES/BOSSES)

Consistent (spot-checked against the extracted data and A10 corrections): lake
order Valor→Verity→Acuity (`DUAL_PLAY_PLAN.md:184` vs `ROUTE.md:153`); Spear
Pillar Cyrus→legendary (`:184` vs `ROUTE.md:159`); R211 into Celestic and R210
north as post-Canalave gate (`:144` vs `ROUTE.md:133,67`); Byron lifts, not
minecarts (`:157` vs `PUZZLES.md:27`); Volkner lighthouse pre-step
(`:197` vs `PUZZLES.md:151`); Fantina doors right/middle/left/right
(`:144` vs `PUZZLES.md §2.1`). Badge gates Surf=Relic / Defog=Fen match
`items.json hm_badge_gates` and A10's catalogue correction (A10 row 9).

Mismatches found — all in lead-owned docs; **reported, not edited**:

- **M1** `BEAT_PLAN.md:91` — “Lake Valor first (bombed by Galactic, **Mars**), then Lake **Verity** (**Uxie** sighting), then Lake **Acuity** (Route 217 east, Rock Climb wall; **Cyrus** scene).” Contradicts `DUAL_PLAY_PLAN.md:184` “**Lake Valor (Saturn) → Lake Verity (Mars/Dawn) → Lake Acuity (Jupiter)**” and `:290` “Rowan assigns **Saturn→Lake Valor**, **Mars→Lake Verity**, **Jupiter→Lake Acuity**; guardians are **Azelf (Valor) / Mesprit (Verity) / Uxie (Acuity)**”. BEAT_PLAN line 93 has the correct mapping.
- **M2** `BEAT_PLAN.md:92` — “Jupiter was fought in the Eterna Galactic Building, not HQ.” Wrong: `ROUTE.md:157` “4F office **VS Cyrus** → 4F lab **VS Saturn**” and `DUAL_PLAY_PLAN.md:184` puts Jupiter at Lake Acuity; same line also omits “Storage Key → Warehouse B2F grunts → Galactic Key”.
- **M3** `GAME_INFO.md:125` — “**Valor (bombed by Galactic, Mars) → Verity (Uxie sighting) → Acuity (Cyrus)**”. Same commander/guardian error as M1 vs `DUAL_PLAY_PLAN.md:184,290` and `ROUTE.md:153-156`.
- **M4** `BEAT_PLAN.md:102` — “Gastrodon ground lead vs Electric (switch out vs Octillery water), Roserade vs Octillery.” Contradicts `DUAL_PLAY_PLAN.md:202` “**Volkner's Octillery has Ice-type Aurora Beam (2× vs Roserade) — do NOT switch Roserade in; use Luxray/Infernape, heal first**” (DECOMP `waza_tbl`).
- **M5** `PUZZLES.md:61` — “Tier 4: Route 210 north — use SecretPotion on Psyduck, take Old Charm from Cynthia, reach Celestic Town ...”. Contradicts `ROUTE.md:133` “Do NOT route Stage 4 through Route 210 north ... Use Eterna → Route 211 east → Celestic” and `DUAL_PLAY_PLAN.md:144`. The acquisition of Old Charm on R210 remains WEB/UNVERIFIED, but the route to Celestic must be R211.
- **M6** `BEAT_PLAN.md:100` — “Elevator to gym top is story path” is stale vs `:101` “Talk to Volkner at Vista Lighthouse first” and `PUZZLES.md:151`; low severity (same doc corrects it on the next line).
- **H (stale historical quotes, do not follow as live instructions)** `ROUTE.md:44` “Second contradiction: `DUAL_PLAY_PLAN.md` Tier 1 places the Galactic Eterna Building inside Tier 1 (before Gardenia). Wrong.” — current `DUAL_PLAY_PLAN.md:102` has the building **after** Gardenia. `ROUTE.md:225-244` §7 says “Quotes are the current lines” but quotes superseded text (B10 H1/H5 already flagged this).

## 3. Tier-0 critical path — exact call sequence, per game (all UNVERIFIED-LIVE)

Run the same sequence twice, never cross streams: Diamond `MCP_URL=http://127.0.0.1:3030/mcp`, `MCP_SESSION_FILE=$PWD/tools/.mcp_session.diamond`, data dir `.harness/diamond-data`; Pearl `:4040`, `tools/.mcp_session.pearl`, `.harness/pearl-data`. One MCP client per instance; never copy saves between dirs.

The brief lists starter before overworld (DUAL tier-0 checklist order). A10's
probe reached Twinleaf overworld at field load *before* the Lake Verity
briefcase; both orderings are recorded honestly below and neither is proven via MCP.

| Step | Call / action | Expected `screen.kind` | Evidence / gate | Status |
|---|---|---|---|---|
| S1 | `get_state` on fresh boot | `intro:intro_movie` | actions `[continue_game, press, touch, wait, drag]` (A10 gate 11) | UNVERIFIED-LIVE (observed by A10 at intro only) |
| S2 | `press` / `choose` through title + help, then `enter_text` player and rival names (probe used Ash/Barry) | `Keyboard` naming screen (exact `screen.kind` string not quoted by A10) | `enter_text` proven at library level, **not** re-driven through MCP; intro YES/NO needed probe `clickAt` workaround | MANUAL/VISUAL — UNVERIFIED-LIVE |
| S3 | `choose_starter` Chimchar at Lake Verity briefcase | `Screen.StarterChoice` (expected), but screen not emitted | typed refusal until A14; do not press blindly | MANUAL/VISUAL — UNVERIFIED-LIVE |
| S4 | `settle()` dialogue/yes-no → field load; wait out transient field task `0x0204B0A0`; then `get_state` | transient `Unknown` → `Dialogue` / `overworld` (probe: field 415 Twinleaf, x=4 y=6) | literal `overworld` is machine-checkable once A's gate is green; the Unknown is not | MANUAL/VISUAL now — UNVERIFIED-LIVE |
| S5 | `set_options{text_speed:fast,battle_scene:off,battle_style:set}` via START_MENU → Options | `Screen.ListMenu[START_MENU]` / `Screen.Options` (expected; not decoded) | verify `state.options` fast/off/set = now **and** actions `fast = now`, `off = now`, `set = now`; execution blocked by A10 §2.2 | MANUAL/VISUAL — UNVERIFIED-LIVE |
| S6 | `save_game` on `overworld` only | `overworld` | verify `.sav`/`.dsv` written in that game's own saves dir + reload; act listing is not proof (A10 §2.2/§5.2) | MANUAL/VISUAL — UNVERIFIED-LIVE |
| S7 | relaunch that instance only, `get_state`, compare badges/team/position/options with S6 | `intro:intro_movie` → `overworld` after continue | own save reads back same state; never cross-copy | UNVERIFIED-LIVE |

Stop markers for every step (log exact `screen.kind` + `state.actions` excerpt to
`docs/A_PHASE2_FINDINGS.md` and do not press blindly): START_MENU/Bag/Party/Options
missing, `choose_starter` refused, `Cursor.Hidden` in battle cursors,
`BATTLE_DATA_MISSING`, transient `Unknown 0x0204B0A0`, `partyRead=false` field
moves `NotSupported`, `vs_seeker` absent, and no live save round-trip. All are
listed in §1.1 and are the declared reasons this path is UNVERIFIED-LIVE.

## 4. Gate status

Agent A's phase-2 gate report is **absent**: `.harness/agent-reports/` contains
only A1–A10 plus `COORDINATOR_REVIEW.md`; no `dp-harness-report-phase2.md` and no
A11–A16 reports were found. No MCP server listening. A10's overall gate is GREEN
only through boot-to-overworld and live intro smoke; its rows 6 and 13 are RED
(transient Unknown; live MCP gameplay unverified/blocked). Therefore **B14–B16
(live acceptance, tier-0 play, pause/resume) are BLOCKED** until A's gate report
says the typed drive works. This document makes no `[LIVE]` claim.

## 5. Offline gate output captured after B13 edits

Run from `/Users/<user>/Desktop/pokemon-diamond`, after editing `check_plan.py` and
writing this file:

| Command | Exit | Result |
|---|---|---|
| `python3 tools/plan/check_plan.py --json` | 0 | `ok=true`, `total=218`, `passed=218`, `failed=0`, `tiers=9` (baseline 136 checks retained; 82 new tier/verification checks, all PASS) |
| `python3 tools/plan/check_plan.py` (text mode) | 0 | `check_plan.py: OK (218/218 checks pass)`; prints 9 `MANUAL/VISUAL` tier lines, never scored as passes |
| `python3 tools/plan/check_sources.py` | 0 | `check_sources.py: OK - all ROM checks pass` (both ROMs: size, SHA-256, game code) |
| `python3 -m py_compile tools/plan/check_plan.py` | 0 | clean |

`check_plan.py` derives badge→boss, badge→HM and badge→TM prize from
`bosses.json` / `items.json`; the tier matrix in its JSON output lists each
tier's key items, check ids, state-evidence classes and manual/visual steps.
WEB/UNVERIFIED-tagged lines (key items, R216 tile, legendary level) are checked
for honest presence only and never upgraded to decomp fact.
