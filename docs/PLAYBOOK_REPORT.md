# B10 — Pokémon Diamond/Pearl Dual-Play Playbook: Consistency & Readiness Review

Author: subagent B10 (final consistency reviewer). Date: 2026-12-20.
Scope: read-only reconciliation of all `docs/*.md`, `tools/plan/README.md`, `tools/agent/README.md`, the four `tools/plan/data/*.json` extracts, and (read-only) relevant `tools/` sources. No emulator run, no port bound, no ROM/save inspection beyond file listings. No existing doc or tool file was edited. Only this file and `docs/CHECKLIST.md` were written.

**Verdict:** plan is internally usable, but it carries **15 live discrepancies** (1 high, 8 medium, 6 low) plus **11 historical correction blocks** that quote stale doc lines. No finding makes a gate fail (lead's offline gates are green), but one tool defect and several stale instructions must be resolved or respected before the live run. All game steps remain **UNVERIFIED-LIVE**.

---

## 1. Final gate results (lead-reported; B10 did not re-run, per instruction)

| Gate | Result |
|---|---|
| `python3 tools/plan/extract_data.py` | exit 0 |
| `python3 tools/plan/check_plan.py` | 136/136 checks pass, exit 0 |
| `python3 tools/plan/check_sources.py` | exit 0 |
| `python3 -m unittest discover -s tools/agent/tests -v` | 18 tests, exit 0 |
| `py_compile` over tools | exit 0 |

Caveat: the unit tests' overworld fixture contains a nonexistent move (`tools/agent/tests/fixtures/state_overworld.json:11` → `"Flare Wheel 15/15"`), so the green test result does not prove the move-learn path is correct. See C14.

---

## 2. Verified claims (source-backed)

| Claim | Source |
|---|---|
| ROMs: `ADAE` Diamond / `APAE` Pearl, USA Rev 5, 64 MiB, SHA-256 `e29bc6eb…c738454` / `2dcc4710…02c3a84c` | `tools/plan/data/rom_identity.json:13-32`; `docs/GAME_INFO.md:8-11`; `docs/DUAL_PLAY_PLAN.md:17` |
| Scope: 8 badges per game, 16 total, no post-game | `rom_identity.json:84-89`; `DUAL_PLAY_PLAN.md:4,249`; `PROGRESS_TEMPLATE.md:137` |
| Badge order Coal→Forest→Cobble→Fen→Relic→Mine→Icicle→Beacon | `rom_identity.json:2-11`; `GAME_INFO.md:50-59`; `bosses.json:787-796` |
| All 8 HM→badge gates (Rock Smash/Coal, Cut/Forest, Fly/Cobble, Defog/Fen, Surf/Relic, Strength/Mine, Rock Climb/Icicle, Waterfall/Beacon) | `rom_identity.json:34-83`; `items.json:15-64`; `ROUTE.md:52-63`; `ITEMS.md:40-51`; `PUZZLES.md:166-177` |
| Boss rosters & levels for all 13 gym/E4/champion fights match decomp | `bosses.json:2-779`; `BOSSES.md §1-2`; `ROUTE.md:78-89`; `GAME_INFO.md:95-110` |
| Gym order Roark→Gardenia→Maylene→Wake→Fantina→Byron→Candice→Volkner; E4 Aaron→Bertha→Flint→Lucian→Cynthia | `bosses.json:780-796`; `GAME_INFO.md:106-109` |
| E4 members hold 2 Full Restores each; Cynthia holds 4; Garchomp holds Sitrus Berry; Byron's Bastiodon holds Chesto Berry | `bosses.json:68-71,139-142,188-191,330-335,316-319,175-177`; `BOSSES.md:126,197`; `PROGRESS_TEMPLATE.md:110`; `GAME_INFO.md:100,110` |
| Barry's five story fights are idx 249 (R203), 472 (Hearthome), 475 (Pastoria), 478 (Canalave), 481 (League), with listed levels | `bosses.json:797-913`; `BOSSES.md §3.1-3.5`; `GAME_INFO.md:112`; `DUAL_PLAY_PLAN.md:218` |
| Team species, evolution levels, HM sets, TM compatibility for all 6 mons + Bibarel | `team.json:1-1884`; `TEAM.md §1,§3,§4`; `GAME_INFO.md:74-85` |
| Earth Power absent from Gastrodon's D/P learnset and TM roster; use TM26 Earthquake or Muddy Water Lv41 | `team.json:1876-1882` + `learn_levels` (no `EARTH_POWER`); `TEAM.md:87,123-127`; `ITEMS.md:94`; `items.json:135-504` (no Earth Power TM) |
| Bibarel `hms[]=[1,3,4,6,7,8]` — no Defog; Staraptor `hms[]=[2,5]` is the only Fly+Defog carrier | `team.json:1649-1682,366-379`; `TEAM.md:137,143`; `ITEMS.md:85,90-92` |
| TM13 Ice Beam: not sold at Veilstone Dept Store; 10,000 coins at Game Corner; Route 216 tile is WEB-only | `items.json:12-14,132-134`; `ITEMS.md:24-30`; `BEAT_PLAN.md:53`; `DUAL_PLAY_PLAN.md:171` |
| Gym TM prizes (TM76/86/60/55/65/91/72/57) | `items.json:2-11`; `ITEMS.md:61-70`; `GAME_INFO.md:52-59` |
| Key-item acquisition tags (Works Key, Old Charm, Galactic Key, Bicycle, Vs. Seeker) are WEB, not decomp | `items.json:99-130`; `ITEMS.md:138-145`; `GAME_INFO.md:119-125` |
| Save paths and per-instance isolation (3030/4040, separate data dirs, session files, `.dsv` paths) | `tools/agent/README.md:26-38`; `tools/launch_dp.sh:17-25,71-82,115-125`; `tools/agent/dp_dual_preflight.py:63-78`; `DUAL_PLAY_PLAN.md:23-41`; files exist on disk (listing 2026-12-20) |
| Switch only at saved overworld checkpoint; orchestrator acts only on `overworld` and refuses battle screens | `DUAL_PLAY_PLAN.md:73-80`; `RUNBOOK.md:107,129`; `dp_dual_orchestrator.py:30-43,90-102,129-136` |
| Battler move strings are a hard gate; `auto_battle` fails closed without id/type/power/pp | `GAME_INFO.md:24`; `RUNBOOK.md:67`; `tools/agent/README.md:95-99`; `tools/dp_bot.py:261-281,444-447` |
| `save_game` overworld-only; 3-strike `STUCK` rule; `set_options` `fast/off/set = now` verification | `dp_bot.py:652-656,582-589,602-640`; `BEAT_PLAN.md:9,12,15` |
| Vs. Seeker automation fail-closed (no reader action) | `dp_bot.py:708-739`; `DUAL_PLAY_PLAN.md:53` |

---

## 3. Discrepancy inventory

### 3.1 LIVE discrepancies (a reader would follow false text today) — 15 total

| ID | Severity | Owner | Exact quote (file:line) | Why it is a problem / correct value |
|---|---|---|---|---|
| C1 | medium | lead | `RUNBOOK.md:15`: "`tools/plan/` is Agent B8's deliverable (`docs/BOSSES.md §5`) and is **not present in this checkout yet** (checked 2026-12-20). If they error 'No such file or directory', that means B8 has not landed — not a plan failure." Same claim `DUAL_PLAY_PLAN.md:232`: "`tools/plan/` is Agent B8's deliverable ... and does **not exist yet** in this checkout". | False. `tools/plan/{extract_data.py,check_plan.py,check_sources.py,data/*.json}` all exist and gates pass. Operator may distrust valid gate output. Fix: delete/neutralize the "not present" sentences. |
| C2 | low | lead | `GAME_INFO.md:87`: "Level targets at each boss (do not arrive under): Roark 13, Gardenia 21, Maylene 29, ..." vs `DUAL_PLAY_PLAN.md:71`: "Roark 14, Gardenia 22, Maylene 30, ..." | Under-level by 1 vs aces 14/22/30; `TEAM.md:179-181` says prefer 14/22/30. Already flagged by `DUAL_PLAY_PLAN.md:287` but not fixed. |
| C3 | medium | lead | `BEAT_PLAN.md:3`: "8 badges → lakes/Galactic HQ → Spear Pillar legendary → Cyrus → Volkner → ..." | Reversed. Correct (`DUAL_PLAY_PLAN.md:184`, `GAME_INFO.md:126`): Mars & Jupiter → Cyrus → then Dialga/Palkia. |
| C4 | low | lead | `BEAT_PLAN.md:89`: "## Stage 7 — Lake Acuity → Galactic HQ Veilstone → Spear Pillar (story climax)" | Header contradicts its own line 91 ("Lake Valor first ... then Lake Verity ... then Lake Acuity"). |
| C5 | medium | lead | `BEAT_PLAN.md:91`: "Lake Valor first (bombed by Galactic, **Mars**), then Lake Verity (**Uxie** sighting), then Lake Acuity (Route 217 east, Rock Climb wall; **Cyrus** scene)"; `BEAT_PLAN.md:93`: "Lake Valor revisited: **Mars** battle (Purugly) — interact story." `GAME_INFO.md:125`: "**Valor (bombed by Galactic, Mars) → Verity (Uxie sighting) → Acuity (Cyrus)**". | Correct per `DUAL_PLAY_PLAN.md:184,290` and `ROUTE.md:153-156`: Saturn→Valor, Mars→Verity, Jupiter→Acuity; guardians Azelf(Valor)/Mesprit(Verity)/Uxie(Acuity). `DUAL_PLAY_PLAN.md:290` flagged BEAT_PLAN only; **GAME_INFO.md:125 was missed**. |
| C6 | medium | lead | `BEAT_PLAN.md:92`: "Galactic Warehouse → HQ entrance ...: **Jupiter battle (skunktank), free scientists, Saturn battle, Galactic Key** items." | Correct HQ order (`DUAL_PLAY_PLAN.md:184`, `ROUTE.md:157`): Storage Key → Warehouse B2F grunts → Galactic Key → HQ warp panels → **Cyrus (4F office) → Saturn (4F lab)**. Jupiter is at Lake Acuity. |
| C7 | low | lead | `GAME_INFO.md:102`: "and **never leave Gastrodon in vs Octillery**." | Overly cautious: `BOSSES.md:119` shows Charge Beam 0× and Bullet Seed ~1× on Gastrodon; `DUAL_PLAY_PLAN.md:292` already flags it. Keep Gastrodon as Electric answer; switch only if low. |
| C8 | medium | lead (Phase-1 B2 doc) | `BOSSES.md:57`: "Gastrodon **Earth Power** (Ground 2×)"; `:93`: "Gastrodon **Earth Power** 4×"; `:139`: "Gastrodon **Earth Power** 2× on Drapion"; `:183`: "Gastrodon **Earth Power** 2×"; `:198`: "Lucario → Gastrodon **Earth Power** 2×"; `:270`: "Gastrodon **Earth Power** 2× on Empoleon"; `:309`: "Gastrodon **Earth Power** 2× on Toxicroak". | Earth Power does not exist in D/P (`team.json:1876-1882`, `TEAM.md:87,123-127`, `ITEMS.md:94`). Use TM26 Earthquake. Note `BOSSES.md:93` even contradicts its own §6.1 fix (`BOSSES.md:468-469`). |
| C9 | medium | lead | `ROUTE.md:142`: "mine-cart puzzle → Byron → **Mine Badge**"; `ROUTE.md:255`: "Byron/Canalave Gym **mine-cart puzzle** internal mechanism: screenshot fallback per existing plan." | Correct (`DUAL_PLAY_PLAN.md:157`, `BEAT_PLAN.md:79`, `PUZZLES.md:27`): lifts + moving platforms, 13-ride route, **not minecarts**. Navigation fallback would be wrong. |
| C10 | medium | lead | `PUZZLES.md:183`: "Route 223 = Surf north then Waterfall up; **Route 224 → League**; **Barry final battle at entrance**." | Correct (`DUAL_PLAY_PLAN.md:197`, `GAME_INFO.md:127`, `ROUTE.md:169-170`): Route 224 is post-game; Victory Road required; Barry final is at League castle after Victory Road. |
| C11 | low | lead | `PUZZLES.md:42` class-summary table maps "**Tier 7 (Volkner)**". | Off by one: Tier 7 = Lakes/HQ/Spear Pillar; Volkner = Tier 8 (`DUAL_PLAY_PLAN.md §5`). |
| C12 | medium | lead | `PUZZLES.md:61`: "Tier 4: **Route 210 north** — use SecretPotion on Psyduck, take Old Charm from Cynthia, reach Celestic Town ..." | Contradicts `DUAL_PLAY_PLAN.md:144`, `ROUTE.md:133`, `BEAT_PLAN.md:67`: do **not** route R210 north pre-lake; use Eterna → R211 east → Celestic. Also unresolved: Old Charm is acquired on R210 (`items.json:106-111`) while R210 north is declared gated by post-Canalave Secret Medicine — acquisition sequence is **UNVERIFIED**. |
| C13 | low | lead | `TEAM.md:202`: "web conflict on Game Corner price: 10,000 coins ... vs 6,000 (Smogon) — **treat price as UNVERIFIED**." | Decomp now resolves it: `items.json:13` (`ITEM_TM13: 10000`) and `ITEMS.md:24` (`scrcmd_prizes.c:23 { ITEM_TM13, 10000 }`). Stale UNVERIFIED tag. |
| C14 | **high** | **Agent A** (read-only here) | `tools/dp_bot.py:30`: "WANT_MOVES = (... 'Flare Blitz', **'Flare Wheel'**, ...)" and `tools/agent/tests/fixtures/state_overworld.json:11`: `"moves": ["Close Combat 8/8", "**Flare Wheel 15/15**", "Mach Punch 10/10"]`. `BOSSES.md:485`: "**`MOVE_FLARE_WHEEL` does not exist** in the 471-move table." `dp_bot.py:156` matches `want in nm`. | Chimchar learns **Flame Wheel** at Lv17 (`team.json:69-73,256-262`). `"Flare Wheel"` is not a substring of `"Flame Wheel"`, so `settle()` will not choose to learn it — it falls through to give-up/skip (`dp_bot.py:170-174`). Plan relies on Flame Wheel as early Fire STAB for Gardenia. Must fix Agent A's WANT_MOVES to `Flame Wheel` (and fixture) before the run, or handle the learn prompt manually. |
| C15 | low | lead | `ITEMS.md:196`: "\| 2 \| TM76 Stealth Rock (Roark prize) \|"; `:198`: "\| 2 \| TM86 Grass Knot (Gardenia prize) \|" | Stage-number drift: Roark is Tier/Stage 0, Gardenia Tier/Stage 1 (`DUAL_PLAY_PLAN.md §5`, `BEAT_PLAN.md:33,43`). Items are correct; stage column is stale. |

### 3.2 Historical correction blocks — 11 groups (NOT live instructions; label before handing to any reader)

Each block below quotes OLD doc lines and old line numbers. The corrected values are already in the current lead-owned docs and in `docs/CHECKLIST.md`. A reader following the quoted left-hand text will reintroduce fixed bugs.

| ID | Block | Evidence that it is stale |
|---|---|---|
| H1 | `ROUTE.md:42-44` "Valley Windworks verdict — the contradiction is real. `BEAT_PLAN.md` Stage 2 line 43 ... puts Windworks **after** Gardenia ... `DUAL_PLAY_PLAN.md` Tier 1 line 95 puts ... **before** ... Second contradiction: `DUAL_PLAY_PLAN.md` Tier 1 places the Galactic Eterna Building inside Tier 1 (before Gardenia). Wrong." | Current `BEAT_PLAN.md:35,37` and `DUAL_PLAY_PLAN.md:100,102` have Windworks before Gardenia and Galactic Building after Gardenia. Resolved. |
| H2 | `ROUTE.md:149` "Corrects `DUAL_PLAY_PLAN.md` Tier 6: Ice Beam is *not* obtainable before Candice ..." | Current `DUAL_PLAY_PLAN.md:169-170` already says "Ice Beam after Candice, not before". Resolved. |
| H3 | `ROUTE.md:153` "`BEAT_PLAN.md` Stage 7 line 88 and `DUAL_PLAY_PLAN.md` Tier 7 line 101 both have it wrong." | Order now correct in both (but see C5: commander/guardian assignment in BEAT_PLAN is still wrong). Partly resolved. |
| H4 | `ROUTE.md:159` "**BEAT_PLAN.md line 92 has the legendary and Cyrus reversed** — see §7." | `BEAT_PLAN.md:95` is correct now; only line 3 goal summary remains reversed (C3). Mostly resolved. |
| H5 | `ROUTE.md:221-244` §7 "Exact shared-doc corrections for the lead ... Quotes are the current lines." (items 1-20) | All 20 quotes target superseded line numbers/text; current docs applied the fixes. The phrase "Quotes are the current lines" is now false. |
| H6 | `TEAM.md:207-246` §7 "Exact corrections for shared docs (lead to apply)" with old `GAME_INFO.md §5` / `DUAL_PLAY_PLAN.md §3` quotes | Current `GAME_INFO.md:44-85` and `DUAL_PLAY_PLAN.md:58-71` carry all corrected values (Flame Wheel, Close Combat 36/41, no Earth Power, Bibarel no Defog, Bronzor routes, Shellos forms, E4 61-63). |
| H7 | `ITEMS.md:218-273` §10 "Corrections list (current → corrected)" (1-13) | Same: all quoted left-hand text is fixed in current docs (e.g. `GAME_INFO.md:78,79,81,84,117,122`). |
| H8 | `PUZZLES.md:187-229` §5 "Exact corrections proposed for shared docs ... Quoted current text → proposed replacement." | Applied: `BEAT_PLAN.md:70,79,87,100,101`, `DUAL_PLAY_PLAN.md:116,144,170,184`. |
| H9 | Corrections to shared docs (1-6) | Applied: `GAME_INFO.md:24,40`, `BEAT_PLAN.md:9,12`, `DUAL_PLAY_PLAN.md` save-path lines. |
| H10 | `BOSSES.md:451-492` §6 "Differences vs shared docs (for lead)" | Mostly applied (e.g. Cynthia 4 Full Restores, Aurora Beam, Flare Wheel→Flame Wheel, 5 Barry fights). Note the section's own Earth Power text at `:468-469` is correct but §1 counters are not (C8). |
| H11 | `DUAL_PLAY_PLAN.md:286` "**Still wrong**: `GAME_INFO.md:110` ... Lucario → Gastrodon ground/**Earth Power**" and `:291` "`BEAT_PLAN.md:102` 'Roserade vs Octillery' — wrong" | Both targets are already fixed (`GAME_INFO.md:110` says "TM26 Earthquake (Earth Power unavailable in D/P)"; `BEAT_PLAN.md:102` says Aurora Beam Ice, use Luxray/Infernape). These two flags are stale; the other flags at `:287-290,292` remain open (C2,C3,C5,C6,C7). |

---

## 4. Reconciliation against extracted decomp data (task 2)

| Check | Result |
|---|---|
| 16 badges / 8 per game / no post-game | PASS — `rom_identity.json:84-89` vs `DUAL_PLAY_PLAN.md:4,249` |
| 8 HM→badge gates | PASS — `rom_identity.json:34-83`, `items.json:15-64` vs `GAME_INFO.md:50-70`, `ROUTE.md:52-63`, `ITEMS.md:40-51`, `PUZZLES.md:166-177`. Notation differs: `ROUTE.md` uses 0-based badge indices (`Coal (0)`), `PUZZLES.md`/`rom_identity.json` use 1-based (`badge_order_index`). Not a factual mismatch. |
| Gym order, E4 order, champion | PASS — `bosses.json:780-796` vs all docs |
| Boss species/levels (13 fights) | PASS — `bosses.json:2-779` vs `BOSSES.md`, `ROUTE.md:78-89`, `GAME_INFO.md:95-110`, `BEAT_PLAN.md`, `DUAL_PLAY_PLAN.md:210-222` |
| Boss held/trainer items | PASS — `bosses.json` vs `GAME_INFO.md:100,104,110`, `BOSSES.md:126,197`, `PROGRESS_TEMPLATE.md:110` |
| Barry 5 fights / indices / levels | PASS — `bosses.json:797-913` vs `BOSSES.md §3`, `DUAL_PLAY_PLAN.md:218`; locations remain WEB/UNVERIFIED |
| TM prizes per badge | PASS — `items.json:2-11` vs `GAME_INFO.md:52-59`, `ITEMS.md:61-70` |
| TM13 facts | PASS — `items.json:12-14,132-134` vs `BEAT_PLAN.md:53`, `DUAL_PLAY_PLAN.md:171`, `ITEMS.md:24-30`; only stale `TEAM.md:202` (C13) |
| Key-item locations | PASS as WEB-tagged — `items.json:99-130` vs `ITEMS.md:138-145`, `GAME_INFO.md:119-125` |
| Team mons / evolution / HM+TM compatibility | PASS — `team.json` vs `TEAM.md`, `GAME_INFO.md:74-85`, `DUAL_PLAY_PLAN.md:56-69` |
| Level targets | MISMATCH — C2 (`GAME_INFO.md:87` 13/21/29 vs `DUAL_PLAY_PLAN.md:71` 14/22/30) |
| Move counters | MISMATCH — C8 (Earth Power in `BOSSES.md` despite decomp `notes.earth_power_in_gastrodon_learnset: false`, `team.json:1877`) |

---

## 5. Switch schedule, save isolation, guardrails (task 3)

**Switch schedule: PASS.** `DUAL_PLAY_PLAN.md:76` requires `screen.kind == "overworld"`, all screens settled, `save_game` ok, evidence copied, tracker row updated, and forbids mid-battle/puzzle/menu/script/in-flight switches. `:77` lockstep one-tier cadence; `:78` lagging game replays its own save; `:79` mid-tier pause at PC. `RUNBOOK.md:129` and `tools/agent/README.md:70-73` confirm the orchestrator refuses non-overworld screens and skips save on refusal, exiting 1. `dp_dual_orchestrator.py:30-43,90-102,129-136` verifies in code: `is_overworld`, refusal on `battle*`/`battlers`, exit on any refusal/error. Gate to preserve live: never hand the orchestrator a battle turn; battles stay in the per-game loop.

**Save isolation: PASS (config).** Ports 3030/4040 (`tools/launch_dp.sh:17-18`), distinct data dirs (`:19-20`), distinct session files (`tools/agent/README.md:32-33`), distinct `.dsv` paths (`GAME_INFO.md:40`, `DUAL_PLAY_PLAN.md:30`, `RUNBOOK.md:32-34`). `launch_dp.sh:71-82` refuses equal/bound ports, equal data dirs, and any data dir equal to or inside `~/.ai-plays-online`. `dp_dual_preflight.py:63-78` checks URL/session/data/saves separation and forbids `~/.ai-plays-online`. `DUAL_PLAY_PLAN.md:37-41` forbids cross-game save copies. Files exist on disk (listing 2026-12-20); both `.dsv` are 524,410 bytes dated 2026-12-19 and are explicitly marked as possible test artifacts — re-check after first live save.

**Save-isolation guardrails: PASS.** `RUNBOOK.md:122,147-150`, `DUAL_PLAY_PLAN.md:40,148`, `tools/launch_dp.sh:24-25` (`FORBIDDEN_DATA=$HOME/.ai-plays-online`), `dp_dual_preflight.py:24`. This reviewer did not read, write, or copy any file under `~/.ai-plays-online/` or Agent A's files (read-only inspection of `tools/dp_bot.py` only).

---

## 6. Files written by agents (as documented; this reviewer wrote only the last two)

| Owner | Files |
|---|---|
| lead | `docs/GAME_INFO.md`, `docs/BEAT_PLAN.md`, `docs/DUAL_PLAY_PLAN.md`, `docs/RUNBOOK.md`, `docs/PROGRESS_TEMPLATE.md` |
| Agent A | `tools/mcp_client.py`, `tools/dp_play.py`, `tools/dp_bot.py`, `tools/launch_dp.sh`, `tools/stop_dp.sh` (per `RUNBOOK.md:148`) |
| B2 | `docs/BOSSES.md` |
| B3 | `docs/TEAM.md` |
| B4 | `docs/ITEMS.md` |
| B5 | `docs/ROUTE.md` |
| B6 | `docs/PUZZLES.md` |
| B8 | `tools/plan/extract_data.py`, `check_plan.py`, `check_sources.py`, `tools/plan/data/{bosses,team,items,rom_identity}.json` (`DUAL_PLAY_PLAN.md:232`, `BOSSES.md §5`) |
| integrated ops tools (owner not stated in docs) | `tools/agent/{mcp_client.py,dp_dual_preflight.py,dp_dual_orchestrator.py,README.md,tests/}` |
| **B10 (this review)** | **`docs/CHECKLIST.md`, `docs/PLAYBOOK_REPORT.md`** |

---

## 7. Key corrections integrated by the lead (do not undo)

- **TM13 Ice Beam**: not sold at Veilstone Dept Store (DECOMP `scrcmd_mart.c:131-139,196-205`); 10,000 Game Corner coins (DECOMP `scrcmd_prizes.c:23`); Route 216 tile east of Skier Andrea is WEB-only and requires Rock Climb. Teach to Gastrodon before League (`items.json:12-14,132-134`; `ITEMS.md:24-30`).
- **Valley Windworks before Gardenia**; Galactic Eterna Building + Bicycle **after** Gardenia (`BEAT_PLAN.md:35-44`; `DUAL_PLAY_PLAN.md:100-112`).
- **Route order / gates**: R211 into Celestic instead of R210 north; Surf gated by Relic, not Celestic acquisition; Route 224 removed from League path; lake order Valor→Verity→Acuity; Spear Pillar Mars&Jupiter→Cyrus→legendary; Canalave Library triggers lakes; Byron lifts not minecarts; Volkner lighthouse pre-step; Fantina hall-entry step (`DUAL_PLAY_PLAN.md:144,157,170,184,197`).
- **Level/team changes**: E4 entry 61-63; Chimchar→Infernape moves (Flame Wheel Lv21, Close Combat Lv36 Monferno / Lv41 Infernape, Flare Blitz Lv57); Staraptor Close Combat Lv34; no Earth Power → TM26 Earthquake/Muddy Water Lv41; Bibarel no Defog (Staraptor carries it); Bronzor R206 not R209/210; Shellos West Sea on R205 both games; 5 Barry fights; Cynthia 4 Full Restores + Garchomp Sitrus; Volkner Octillery Aurora Beam is Ice (`TEAM.md §3,§7`, `ITEMS.md §1,§10`, `GAME_INFO.md:44-85,104-110`).

---

## 8. What the run must re-check live via `get_state` before trusting

1. `profile`/`version` present — preflight prints `<no profile/version key>` if absent; that is a reader gap, not a pass (`RUNBOOK.md:40`).
2. Battler move strings exactly `move:<id> Name (Type, category, power N, ...) pp/max` — hard gate; no attack without it (`RUNBOOK.md:67`).
3. `screen.kind` values enumerated in `GAME_INFO.md:23` and orchestrator's exact `overworld` check.
4. `team[]` actually contains taught moves — especially **Flame Wheel** (C14), TM13 Ice Beam on Gastrodon, Defog on Staraptor, Fly, Rock Climb.
5. `bag[]` contains each key item at the claimed stage (Works Key, Bicycle, Galactic Key, Old Charm, Vs. Seeker); **never assume Master Ball** — verify before any catch (`DUAL_PLAY_PLAN.md:188`).
6. Field-move availability reflects badge gates: Surf refused pre-Relic, Strength pre-Mine, Rock Climb pre-Icicle, Waterfall pre-Beacon (`ROUTE.md:52-63`).
7. `actions[]` exposes named targets for hidden Gardenia trainers, Maylene panels, Wake switches, Byron lifts, Candice slides, Volkner gears, and Cheryl partner routing — these are the documented screenshot-fallback points (`PUZZLES.md:44,238`).
8. `state.battle` species/levels for Galactic and Barry fights — event↔trainer-index mapping is INFERRED/UNVERIFIED (`BOSSES.md:277-279`, `DUAL_PLAY_PLAN.md:185`); trust on-screen state, not plan labels.
9. Save path after the first live save, then copy to the correct per-game `evidence/` dir (`GAME_INFO.md:40`, `RUNBOOK.md:32-34,119-123`).
10. Legendary level 47 is WEB-sourced (`ROM/script binary`), not decomp-verified (`GAME_INFO.md:126`, `ROUTE.md:215`).

---

## 9. Remaining UNVERIFIED / open risks

- **All game steps are UNVERIFIED-LIVE** (`DUAL_PLAY_PLAN.md:13`, `RUNBOOK.md:3`). No emulator or MCP server was run by any documentation reviewer.
- **C14 (Agent A)**: `Flare Wheel` typo in `WANT_MOVES` + fixture. Blocks automatic learning of Flame Wheel at Lv17; fix in Agent A's file or handle manually. This is the only high-severity finding.
- Web-only facts not decomp-verifiable: exact warp coords/script indices/event flags (`ROUTE.md:248-256`), gym layouts and puzzle coordinates (`PUZZLES.md:233-240`), item tile locations (`ITEMS.md:276-284`), Barry/Galactic event locations (`BOSSES.md:496-500`), Vs. Seeker XP yield (`TEAM.md:205`), Old Charm timing (C12), legendary level.
- Vs. Seeker automation fail-closed (`dp_bot.py:708-739`): level grinding must be manual/screenshot-driven; no `vs_seeker` action in reader.
- `evidence/` directory does not exist yet (2026-12-20); create before first checkpoint.
- Live save files may be test artifacts; re-check after first save.
- Any unknown reader field/behavior not in `GAME_INFO.md §2` → driver fails closed; do not invent state.
- This reviewer did not re-run gates, bind ports, run the emulator, or edit any existing doc/tool file (per hard rules).

---

## 10. Bottom line for the lead

- Contradictions found: **26 total** — 15 live (1 high / 8 medium / 6 low) + 11 historical correction blocks that must be labeled as stale.
- Blocking risk: **one** — C14, Agent A's `Flare Wheel` typo. Not a doc blocker; fix in Agent A's file or handle the Flame Wheel learn prompt manually. Nothing else blocks the offline gates.
- Next actions: (1) ask Agent A to change `WANT_MOVES` to `Flame Wheel` and fix the fixture; (2) lead fixes C1–C13/C15 stale lines when convenient (none are run-blocking if `docs/CHECKLIST.md` is used as the execution source of truth); (3) operator runs `tools/launch_dp.sh` + `dp_dual_preflight.py`, verifies the Section 8 live list on both games, then executes `docs/CHECKLIST.md` tier by tier, switching only at named checkpoints; (4) stop at 16 badges / both Halls of Fame.

---

## 11. Phase 2 offline status (B13, 2026-12-20)

Offline only; no emulator, port, MCP call or `[LIVE]` claim. B13 deliverables:
`tools/plan/check_plan.py` extended with 82 machine checks (tier 0–8 badge/HM/TM
prize/key-item/exit-clause checks derived from `bosses.json`, `items.json`,
`rom_identity.json`, plus the verification-table check); new
`docs/PHASE2_VERIFICATION.md` (tier must-see state table, A10 fail-closed
cross-check, read-only reconciliation, tier-0 critical path, gate status); this
section. Full evidence and command output: `docs/PHASE2_VERIFICATION.md §5`.

**Gates after B13 edits (all exit 0):** `check_plan.py --json` 218/218
(136 baseline checks retained + 82 new); `check_plan.py` text 218/218 with nine
`MANUAL/VISUAL` tier lines (unscored); `check_sources.py` OK (both ROMs);
`py_compile check_plan.py` OK.

### 11.1 Lead-owned residual lines — current state verified (report only, no edits)

Already corrected in phase 1 — **no action**, quotes from the current files:

- `GAME_INFO.md:110` now reads “Lucario → Gastrodon ground / TM26 Earthquake (Earth Power unavailable in D/P)” — the stale `Earth Power` counter flagged by B10 C8/DUAL §11:286 is gone; `:81` and `:100` likewise say Earth Power does not exist.
- `GAME_INFO.md:87` now reads “Roark 14, Gardenia 22, Maylene 30, Wake 30, Fantina 36, Byron 39, Candice 42, Volkner 49, E4 entry 61-63” — the 13/21/29 under-level targets (C2) are gone.
- `BEAT_PLAN.md:89` header now reads “## Stage 7 — Lakes Valor → Verity → Acuity → Galactic HQ Veilstone → Spear Pillar (story climax)”.
- `BEAT_PLAN.md:3` summary now reads “lakes/Galactic HQ → Spear Pillar (Mars/Jupiter → Cyrus → Dialga/Palkia)” — the reversed Cyrus/legendary order (C3) is gone.

Residual lines flagged by B13 were fixed by the lead after B13:
`BEAT_PLAN.md:91` now names Saturn/Azelf, Mars/Mesprit, Jupiter/Uxie; `:92` includes the
Storage Key → Warehouse B2F → Galactic Key chain; `:100` uses the Vista Lighthouse pre-step;
`:102` switches Octillery to Luxray/Infernape (Aurora Beam is Ice 2× vs Roserade);
`GAME_INFO.md:125` carries the corrected lake order; `PUZZLES.md:61` distinguishes the Route 210
Old Charm chain from the Route 211 alternate approach. `check_plan.py` stayed 218/218 after the
edits. Historical quote blocks in `ROUTE.md` remain labeled as superseded.

### 11.2 Phase gate — A16 FINAL with two RED rows (2026-12-20 re-check)

the phase-2 harness report is now **FINAL (A16 Phase B)**. Green:
launch/preflight, intro → overworld both ROMs, `set_options`, `save_game` + reload evidence,
clean stop. **RED row 11 (live starter)** and **RED row 12 (live battle)** remain: the Twinleaf
`(110,867)` scene trigger refires and no party is reached, so no battle transcript exists.
`python3 tools/agent/dp_acceptance_readiness.py` exits 1 on those two rows; B14–B16 stay blocked
and no tier is marked `[LIVE]`. Later lead edits: interface docs updated to the A16 contract,
`docs/A_PHASE2_FINDINGS.md` carries the cited blockers, readiness checker added.
