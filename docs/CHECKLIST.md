# DP Dual-Play — Flat Execution Checklist (tiers 0–8, both games)

Scope: Diamond `ADAE` on `127.0.0.1:3030` and Pearl `APAE` on `127.0.0.1:4040`, played in lockstep. Tier ladder and corrected values: `docs/DUAL_PLAY_PLAN.md §3–5`. Game facts: `docs/GAME_INFO.md` + `tools/plan/data/*.json`. Run ops: `docs/RUNBOOK.md`. Honesty: `docs/PLAYBOOK_REPORT.md`.

**Read this first.** The "corrections" sections inside Phase-1 docs (`ROUTE.md §7`, `TEAM.md §7`, `ITEMS.md §10`, `PUZZLES.md §5`, `BOSSES.md §6`) quote OLD doc lines and old line numbers. They are historical records, **not live instructions**. Do not follow the quoted left-hand text. Follow the corrected values below. Mark a `[ ]` only after observing the value in that game's `get_state`; never record a plan target as an observation.

**Status: everything below is UNVERIFIED-LIVE.** Phase gate: Agent A's phase-2 gate report (A11–A16) does not exist; ports 3030/4040 free. A10 phase-1 proved launch/stop/preflight/`tools`/`get_state` at intro (PROVEN-INTRO-SMOKE) and intro→naming→overworld at library level only. `set_options`/`save_game`/`go_to`/`interact`/battle/`choose_starter`/`vs_seeker` remain FAIL-CLOSED (A10 §2–§3). No live-pass tick anywhere.

Proof tags name the exact command/field that turns a tick green: `state` = `mcp_client.py state` (`get_state` JSON). `press`/`choose`/`go_to`/`act` are typed actions requiring the decoded screen. A tick is green only on observed output, with a screenshot slot in `docs/progress/{diamond,pearl}.md`.

Source legend: **D** = decomp-extracted (`tools/plan/data/*.json` or cited `tools/pokediamond/` file); **W** = web guide, not decomp; **U** = unverified, confirm live.

---

## Pre-run gates (both games, no emulator started by this checklist)

- [ ] Offline gates green (lead-reported exit 0): `extract_data.py`, `check_plan.py` (136/136), `check_sources.py`, agent unit tests (18), `py_compile`. Re-run by operator if desired. (proof: exit 0 of `python3 tools/plan/check_plan.py --json` + `python3 -m unittest discover -s tools/agent/tests -v`)
- [ ] Ports free before launch: `lsof -nP -iTCP:3030 -sTCP:LISTEN` and `:4040` return nothing. (proof: `lsof` exit 1 both)
- [ ] Launch: `tools/launch_dp.sh` → `launch_dp: OK`; then `python3 tools/agent/dp_dual_preflight.py`. (proof: PROVEN-INTRO-SMOKE A10 §1.6 — launch exit 0, `PREFLIGHT OK: diamond, pearl live and isolated`)
- [ ] Preflight shows both games UP, distinct URLs / session files / data dirs / saves dirs; no `SEPARATION_FAIL`. (proof: preflight stdout, both `intro:intro_movie`)
- [ ] Per game: `get_state` exposes `screen.kind`, `team[]`, `battle.battlers[]`, `bag[]`, `money`, `badges`, `position`, `actions[]`, field-move availability. (proof: `state` × 2; note `team` absent before starter, `position` absent before field, `bag` absent only in COMPACT — coordinator §2)
- [ ] **Hard gate:** battler moves carry `move:<id> Name (Type, category, power N, ...) pp/max`. Missing → `BATTLE_DATA_MISSING`, no attack; fix reader before play. (proof: `state.battle.battlers[].moves`; treat as hard stop, A10 §5.3)
- [ ] Per game: `set_options{text_speed:fast,battle_scene:off,battle_style:set}` verified as `fast = now`, `off = now`, `set = now` in `state.options` **and** `state.actions`. (proof: `state.options` + `set_options` action entry; execution FAIL-CLOSED until A's gate green — A10 §2.2)
- [ ] Save paths on disk exist (verify live, may be test artifacts): `.harness/diamond-data/saves/Pokemon - Diamond Version (USA) (Rev 5).dsv`, `.harness/pearl-data/saves/Pokemon - Pearl Version (USA) (Rev 5).dsv`. (proof: `ls -l` own saves dirs; presence ≠ `save_game` round-trip, A10 §5.2)
- [ ] `evidence/diamond/`, `evidence/pearl/`, `evidence/<game>/shots/` created — READMEs present, no captures yet. (proof: `ls evidence/{diamond,pearl}/README.md`)
- [ ] Never point a data dir at `~/.ai-plays-online/`; never read/write `~/.ai-plays-online/saves/` or other projects' source. (proof: preflight `SEPARATION_FAIL` absent + path audit)

## Driver rules (every step, both games)

- [ ] Targets only from `get_state.actions`; named-map `go_to` preferred; never blind coordinates. (proof: `state.actions[]` contains the target before `go_to`)
- [ ] Loop: settle dialogue/yes-no/move-learn → `auto_battle` on battle screens (heal ≤42% HP, switch faints) → `go_to`/`interact` on exact `overworld` → on `INTERRUPTED`, settle/fight, retry same target. (proof: `state.screen.kind` before each act; `INTERRUPTED` re-read, A10 §5)
- [ ] 3 identical no-progress `go_to` → `STUCK`: stop, screenshot, re-read state, re-plan. Never loop forever. (proof: `state.position` unchanged across 3 attempts + screenshot slot)
- [ ] `save_game` only on `overworld`. Switch only after save + evidence copy + tracker row updated. Never mid-battle, mid-puzzle, mid-menu, mid-script, or with an action in flight. (proof: `state.screen.kind=="overworld"` + save file in own dir + `docs/progress/*.md` row, A10 §5.2/§5.8)
- [ ] Teach HMs/TMs only when the next boss counter survives the move-slot cost; TMs single-use, HMs reusable; Move Deleter is Canalave house south of PC. (proof: `state.team[].moves` before/after teach; `state.bag[]` TM/HM count)

---

## Tier 0 — Twinleaf → Lake Verity → Sandgem → Jubilife → R203 → Oreburgh / Coal (both games)

- [ ] New game; name player + rival; intro; Chimchar starter from briefcase; auto Starly battle. (proof: `state.screen.kind` Intro→Dialogue→ListMenu→YesNo→Keyboard→Overworld; `enter_text("Ash")`/`enter_text("Barry")` PROVEN-LIBRARY A10 §1.4; `choose_starter` FAIL-CLOSED — starter via probe ListMenu/YesNo)
- [ ] Sandgem Rowan → Pokédex. Catch Starly (R201/202), Bidoof (R201/202), Shinx (R203). (proof: `state.bag[]` Pokédex; `state.team[]` species + caught log)
- [ ] Jubilife: 3 clowns → 3 Coupons → Pokétch Co. President → Pokétch (W). TV = Fashion Case/mask only; **Vs. Seeker is R207 from Dawn/Lucas, not TV** (W). (proof: `state.bag[]` Coupons ×3 + Pokétch; screenshot if clown flow stalls, `state.actions[]` for clown/President targets)
- [ ] R203 Barry 1 (idx249; Starly 7 / Piplup 9) [D]. Heal at Jubilife PC. (proof: `state.battle.battlers[]` species/levels + move strings; heal via screenshot/manual until Bag screen decoded)
- [ ] Oreburgh Gate: Hiker → HM06 Rock Smash (teach Bidoof); usable after Coal [D]. (proof: `state.bag[]` HM06 + `state.team[].moves` Rock Smash; field-move availability gated by Coal badge, `partyRead=false` → NotSupported until party screen lands)
- [ ] Oreburgh Mine B2F: talk Roark before gym. Gym: Geodude 12 / Onix 12 / Cranidos 14 [D] → Fighting/Water/Grass, heal before Cranidos. (proof: `state.screen.kind` + `state.battle.battlers[]`; cursors Hidden → attack fail-closed, screenshot before forcing)
- [ ] Coal badge + TM76 Stealth Rock. Verify `state.badges` count = 1 and Rock Smash works. (proof: `state.badges` count=1, `state.bag[]` TM76, Rock Smash `go_to` leg succeeds)
- [ ] **CHECKPOINT T0:** PC heal, `save_game` on overworld, copy newest `.dsv` to `evidence/<game>/<UTC>/`, update `docs/progress/<game>.md` row. Only then switch game. (proof: `state.screen.kind=overworld`, save file in own dir + get_state.txt + manifest.md, tracker row `saved`)

## Tier 1 — Floaroma + Valley Windworks → Eterna Forest → Gardenia / Forest → Galactic Eterna Building + Bicycle (both games)

- [ ] R204 south/Ravaged Path (Rock Smash) → Floaroma. **Windworks before Gardenia.** Grunt at plant door locks in → Floaroma Meadow Honey Man → Works Key (W) → 2 grunts → Windworks interior → Commander Mars idx295 (Zubat 14 / Purugly 16) [D, location W]. Levels UNVERIFIED — trust `state.battle`. (proof: `state.bag[]` Works Key; `state.battle.battlers[]` for Mars)
- [ ] R205 SW revisit → Eterna Forest with Cheryl (forced doubles, she heals). If reader cannot route partner, screenshot/manual. (proof: `state.screen.kind` battle/overworld + screenshot fallback)
- [ ] Eterna: Cynthia gives HM01 Cut (before gym); usable after Forest [D]. (proof: `state.bag[]` HM01 + `state.team[].moves` Cut + Forest badge gate)
- [ ] Gardenia gym: 4 hidden trainers in order (Lass Caroline → Aroma Lady Jenna → Aroma Lady Angela → Beauty Lindsay) (W; hints D) → Cherubi 19 / Turtwig 19 / Roserade 22 [D]. Infernape Fire, Staraptor Flying; Full Heal for Stun Spore; Roserade holds Sitrus. (proof: `state.battle.battlers[]` order + `state.bag[]` Full Heal count)
- [ ] Forest badge + TM86 Grass Knot. Cut usable. (proof: `state.badges` count=2, `state.bag[]` TM86, Cut leg works)
- [ ] **After** badge: Galactic Eterna Building → cut plants → grunts → Jupiter idx406 (Zubat 18 / Skuntank 20) [D] → rescue Rad → **Bicycle** (mandatory for R206). (proof: `state.bag[]` Bicycle; `state.battle.battlers[]` Jupiter)
- [ ] Catch Budew (R204 day) for Roserade line; Shellos (R205, West Sea both versions) [W]. (proof: `state.team[]` species + caught log)
- [ ] **CHECKPOINT T1:** heal/save, `evidence/<game>/<UTC>/`, tracker row (Forest badge + Bicycle in bag). Switch. (proof: `state.screen.kind=overworld` + own save file + manifest + tracker row)

## Tier 2 — R206 → R207 Vs. Seeker → Hearthome 1st visit → R209 → Solaceon → Veilstone / Cobble → Warehouse Fly (both games)

- [ ] R206 Cycling Road: ride-only, Bicycle required. Catch Bronzor on R206 (NOT R209/210) [W]. (proof: `state.bag[]` Bicycle; `state.team[]` Bronzor; `partyRead=false` field-move caveat)
- [ ] R207: Vs. Seeker from Dawn/Lucas at Cycling Road junction (W; automation fail-closed — manual until reader adds action). (proof: `state.actions[]` lacks `vs_seeker` → `dp_bot` typed RuntimeError; screenshot/manual)
- [ ] Hearthome **1st visit**: talk Fantina outside Super Contest Hall **and enter the hall** (unblocks R209) (W + D text); talk Barry (idx472 fight comes Tier 4); leave — gym not open yet. (proof: `state.screen.kind` transitions + screenshot of hall entry)
- [ ] R209 Lost Tower 5F → HM04 Strength (hold, unusable until Mine) [D]. (proof: `state.bag[]` HM04; Strength refused until Mine badge)
- [ ] Solaceon: skip Day Care/Ruins. R210S/R215 → Veilstone. Dept Store: **TM13 not sold here** (D); Ultra Balls/Max Repel available early (D). (proof: `state.bag[]` Ultra Balls/Max Repel; no TM13)
- [ ] Maylene gym: sliding wall panels (W, screenshot fallback) → Meditite 27 / Machoke 27 / Lucario 30 [D]. Staraptor Flying, Infernape Fire/Fight; heal before Lucario (Bone Rush Ground 2× Infernape). (proof: `state.battle.battlers[]` + move strings; `PUZZLES §3.3` screenshot per panel)
- [ ] Cobble badge + TM60 Drain Punch. Fly usable. (proof: `state.badges` count=3, `state.bag[]` TM60, Fly leg works)
- [ ] Galactic Warehouse: 2 grunts → HM02 Fly (teach Staraptor). (proof: `state.bag[]` HM02 + Staraptor `team[].moves` Fly; `partyRead=false` until party screen)
- [ ] **CHECKPOINT T2:** heal/save, `evidence/<game>/<UTC>/`, tracker row (Cobble, Fly, Bicycle, Vs. Seeker, hall entered). Switch. (proof: `state.screen.kind=overworld` + own save + manifest + tracker)

## Tier 3 — R214 → Valor Lakefront → R213 → Pastoria / Fen → Barry 3 (both games)

- [ ] R214 (skip Ruin Maniac Cave) → Valor Lakefront hotel rest. R222 still blocked pre-Spear-Pillar (W). (proof: `state.position` map/id at Lakefront; R222 `go_to` refused)
- [ ] R213 → Pastoria PC. Great Marsh man → HM05 Defog; leave immediately, no safari loop. **Teach Defog to Staraptor only** — Bibarel `hms[]=[1,3,4,6,7,8]`, no HM05 [D]. (proof: `state.bag[]` HM05 + Staraptor `team[].moves` Defog; safari menu `Unknown` → leave, A10 §2.5)
- [ ] Barry 3 idx475 (Starly 26 / Roselia 25 / Ponyta 25 / Prinplup 28) [D]; heal first (location W). (proof: `state.battle.battlers[]` species/levels + move strings)
- [ ] Pastoria gym water switches **yellow → green → blue → green → yellow → blue** (W, screenshot fallback) → Gyarados 27 / Quagsire 27 / Floatzel 30 [D]. Luxray Electric vs Gyarados/Floatzel, Roserade Grass vs Quagsire; **never Roserade into Floatzel** (Ice Fang 2×). (proof: `state.battle.battlers[]` + screenshot per switch, `PUZZLES §3.4`)
- [ ] Fen badge + TM55 Brine. Defog usable. (proof: `state.badges` count=4, `state.bag[]` TM55, Defog leg works)
- [ ] **CHECKPOINT T3:** heal/save, `evidence/<game>/<UTC>/`, tracker row. Switch. (proof: `state.screen.kind=overworld` + own save + manifest + tracker)

## Tier 4 — Eterna → R211 → Celestic (Old Charm/Surf) → Hearthome / Relic → Barry 2 (both games)

- [ ] **Route:** Eterna → Route 211 east → Celestic. Do **not** take R210 north pre-lake: hard gate is Psyduck + Cynthia's Secret Medicine + Old Charm, not Defog (W; fog cosmetic). Confirm live; the exact pre-lake Old Charm timing is U. (proof: `state.position` route 211; R210 north `go_to` blocked + screenshot)
- [ ] Celestic ruins: grunt → mural; Old Charm from Cynthia after curing Psyduck on R210 (W) → hand to grandmother → HM03 Surf (teach Gastrodon). Surf usable only after Relic [D `field_move.c:265`]. (proof: `state.bag[]` Old Charm + HM03 + Gastrodon `team[].moves` Surf; Surf refused pre-Relic)
- [ ] Return Hearthome: gym now open (hall step done Tier 2). Heal full. Barry 2 idx472 (Starly 19 / Roselia 20 / Ponyta 20 / Prinplup 21) [D]; Endeavor → heal first. (proof: `state.battle.battlers[]` + move strings; heal via screenshot/manual)
- [ ] Fantina math doors **right / middle / left / right = 15 / 40 / 39 / 15** [D msgdata]; Drifblim 32 / Gengar 34 / Mismagius 36 [D]. Luxray Bite/Crunch Dark 2× on all; **no Normal/Fighting**; Full Heals for Confuse Ray; heal before Mismagius (Sitrus). (proof: on-screen "Correct!" + `state.battle.battlers[]`, `PUZZLES §2.1`)
- [ ] Relic badge + TM65 Shadow Claw. **Surf usable now** — verify `go_to` surf route succeeds. Do not teach TM65 to Luxray (incompatible [D]). (proof: `state.badges` count=5, `state.bag[]` TM65, surf `go_to` succeeds; Luxray moves unchanged)
- [ ] **CHECKPOINT T4:** heal/save, `evidence/<game>/<UTC>/`, tracker row (Relic + Surf). Switch. (proof: `state.screen.kind=overworld` + own save + manifest + tracker)

## Tier 5 — R218 → Canalave / Mine → Barry 4 → Canalave Library event (both games)

- [ ] Fly Jubilife → R218 surf segment (Relic gate passes) → Canalave PC. (proof: `state.position` Canalave + Fly leg; Fly needs Cobble badge + decoded party screen)
- [ ] Barry 4 idx478 on drawbridge before gym (Staravia 31 / Roselia 32 / Heracross 30 / Ponyta 32 / Prinplup 35) [D]; Staraptor Flying 4× Heracross; Antidote/Full Heal (Toxic Spikes/Grass Whistle); heal full. (proof: `state.battle.battlers[]` + `state.bag[]` Antidote/Full Heal)
- [ ] Iron Island with Riley optional; skip Riolu egg unless egg/party handling proven. (proof: `state.team[]` unchanged / egg absent)
- [ ] Byron gym: **lifts + moving platforms, 13-ride shortest route, NOT minecarts** (W, screenshot fallback) → Bronzor 36 / Steelix 36 / Bastiodon 39 [D]. Infernape Fire vs Bronzor/Steelix; vs Bastiodon **Infernape Fighting 4× or Gastrodon TM26 Earthquake 4×**; Earth Power does not exist in D/P [D]. Bastiodon Chesto Berry + Rest — do not stall. (proof: `state.battle.battlers[]` + `PUZZLES §3.6` screenshot per lift)
- [ ] Mine badge + TM91 Flash Cannon. Strength usable now (teach Bronzong/Bibarel). Move Deleter only if an HM blocks a boss move. (proof: `state.badges` count=6, `state.bag[]` TM91, Strength leg works)
- [ ] **Canalave Library top floor** after Byron: Rowan/Barry/Dawn, Lake Valor bomb assignment (W). This is the trigger for all lake events. (proof: `state.screen.kind` + on-screen state + screenshot)
- [ ] **CHECKPOINT T5:** heal/save, `evidence/<game>/<UTC>/`, tracker row (Mine + Library event). Switch. (proof: `state.screen.kind=overworld` + own save + manifest + tracker)

## Tier 6 — R216 → R217 (HM08) → Snowpoint / Icicle → TM13 backtrack (both games)

- [ ] R211/Coronet north (Strength) → R216 → R217: pick up **HM08 Rock Climb** field item (no badge needed to pick up) [W]. (proof: `state.bag[]` HM08 + `state.position` R217)
- [ ] Snowpoint PC. Candice ice-slide puzzle (slide stops at wall/snow patch/snowball/trainer; downhill momentum breaks snowballs) (W, screenshot fallback) → Snover 38 / Sneasel 38 / Medicham 40 / Abomasnow 42 [D]. Infernape Fire 4× Snover/Abomasnow; Staraptor Flying 2× Medicham; Full Heal for Grass Whistle. (proof: `state.battle.battlers[]` + `PUZZLES §3.7` screenshot per slide; BDHC heights unknown → confirm floor visually, A10 §5.5)
- [ ] Icicle badge + TM72 Avalanche. **Rock Climb usable now.** (proof: `state.badges` count=7, `state.bag[]` TM72, Rock Climb leg works)
- [ ] Backtrack R216 with Rock Climb for **TM13 Ice Beam** east of Skier Andrea (tile = W, requires Rock Climb). If tile missing, use Veilstone Game Corner **10,000 coins** (D `scrcmd_prizes.c:23`). **TM13 is NOT in Veilstone Dept Store** (D `scrcmd_mart.c:131-139,196-205`). Teach to Gastrodon; confirm in `team[]`. (proof: Gastrodon `state.team[].moves` contains Ice Beam + `state.bag[]` TM13 absent if taught)
- [ ] **CHECKPOINT T6:** heal/save, `evidence/<game>/<UTC>/`, tracker row (Icicle + Rock Climb + TM13 taught). Switch. (proof: `state.screen.kind=overworld` + own save + manifest + tracker)

## Tier 7 — Lakes Valor→Verity→Acuity → Galactic HQ → Spear Pillar (both games)

- [ ] Lakes in order **Valor (Saturn) → Verity (Mars/Dawn) → Acuity (Jupiter)** (W; guardians Azelf/Mesprit/Uxie respectively). Story interact, no catches. Verify on-screen state — event↔trainer-index mapping is U. (proof: `state.screen.kind` + `state.battle.battlers[]`, screenshot per event; signposts read `Animation(CUTSCENE)`, A10 §2.6)
- [ ] Fly Veilstone: grunt outside HQ drops **Storage Key** → HQ 1F door refuses → Galactic Warehouse B2F grunts → **Galactic Key** → back to HQ → warp panels → 4F office **Cyrus** → 4F lab **Saturn** → free guardians. Cyrus may give Master Ball (W) — verify `bag[]`, never assume. (proof: `state.bag[]` Storage Key + Galactic Key + Master Ball (if given); `state.position` map/floor confirmed visually)
- [ ] Heal full; buy Ultra Balls ×20 + Revives; save before Mt. Coronet south. (proof: `state.bag[]` Ultra Balls ≥20 + Revives; overworld save)
- [ ] Mt. Coronet south → Spear Pillar (Surf/Strength/Rock Smash/Rock Climb, Defog helpful). Order: grunt double → **Mars & Jupiter multi with Barry** → **Cyrus** → **Dialga Lv47 (Diamond) / Palkia Lv47 (Pearl)** (W; level U). Save on overworld tile before pillar. Defeating or catching both advance story. (proof: `state.battle.battlers[]` species/levels; `state.actions[]` no `choose_starter`/safari; screenshot before pillar)
- [ ] **CHECKPOINT T7a:** saved before pillar, `evidence/<game>/<UTC>/` tag `tier7a_pre_pillar`. **CHECKPOINT T7b:** after legendary resolves, tag `tier7b_post_pillar`, tracker row. Switch only at a checkpoint. (proof: `state.screen.kind=overworld` + own save + manifest + tracker for both)
- [ ] **D/P split:** Dialga in Diamond / Palkia in Pearl, Lv47. (proof: `state.battle.battlers[].species` in the respective game)

## Tier 8 — Sunyshore / Beacon → Victory Road → Barry 5 → E4 → Cynthia → Hall of Fame (both games)

- [ ] R222 opens → Sunyshore. Talk Flint outside gym → Vista Lighthouse elevator → observation deck → talk Volkner → return to gym (W). (proof: `state.position` Sunyshore + `state.screen.kind` transitions + screenshot)
- [ ] Gym gear puzzle: blue 90° CW / green 90° CCW / red 180° (W, screenshot fallback) → Raichu 46 / Ambipom 47 / Octillery 47 / Luxray 49 [D]. Gastrodon Ground vs Electric; **do NOT switch Roserade into Octillery** (Aurora Beam is Ice 2× [D `waza_tbl`]); Luxray/Infernape instead. Ambipom Nasty Plot+Baton Pass → Gastrodon in on pass. (proof: `state.battle.battlers[]` + `PUZZLES §3.8` screenshot per gear)
- [ ] Beacon badge + TM57 Charge Beam. Jasmine on north beach → HM07 Waterfall; teach Gastrodon. (proof: `state.badges` count=8, `state.bag[]` TM57 + HM07, Gastrodon `team[].moves` Waterfall)
- [ ] R223 Surf + Waterfall → League South → **Victory Road required** (Surf, Strength, Rock Smash, Waterfall, Rock Climb + Bicycle for one jump). **No Route 224** — post-game, not League path. (proof: `state.position` League South + field-move legs succeed; `partyRead=false` caveat)
- [ ] Barry 5 idx481 at League castle **after** Victory Road (Staraptor 48 / Roserade 49 / Heracross 50 / Rapidash 49 / Snorlax 51 / Empoleon 53) [D]. Heal full before trigger; Staraptor immune to Snorlax Earthquake; Gastrodon Ground vs Empoleon. (proof: `state.battle.battlers[]` species/levels + move strings)
- [ ] League PC: heal; 15+ Hyper/Full Restore, 10 Revive, Full Heal, Antidote, Max Repel. Full Restore sold only at 8 badges [D]. Confirm TM13 Ice Beam on Gastrodon. Save + evidence before E4. (proof: `state.bag[]` item counts + Gastrodon `team[].moves` Ice Beam + overworld save)
- [ ] E4, no heal between: Aaron 261 → Staraptor Flying / Infernape Fire (Heracross resists Fighting); Bertha 262 → Roserade Grass / Gastrodon Surf (Fissure: don't stall); Flint 263 → Gastrodon, Luxray for Drifblim (Will-O-Wisp); Lucian 264 → Luxray Bite, Bronzong walls Psychic. All aces 57–63 [D]. (proof: `state.battle.battlers[]` per member + move strings; reload League PC save on wipe, no rewind)
- [ ] Cynthia 267: Spiritomb 61 (no weakness) → Roserade 60 → Gastrodon 60 → Lucario 63 → Milotic 63 → **Garchomp 66**. Counters: neutral STAB + items / Infernape Fire / Roserade Grass / **TM26 Earthquake** (not Earth Power) / Luxray Electric (beware Mirror Coat) / **Gastrodon Ice Beam 4×, heal to full first, finish through Sitrus Berry, allow no setup**. Cynthia has **4 Full Restores** [D]. (proof: `state.battle.battlers[]` order/levels + `state.bag[]` Full Restores consumed)
- [ ] Hall of Fame + credits. In-game save. Copy final save + screenshot to `evidence/<game>/<UTC>/`. (proof: HoF screen screenshot + final save file in own dir + manifest + tracker row)
- [ ] **CHECKPOINT T8:** both games 8/8 badges, HoF, final saves copied, tracker complete. (proof: `state.badges` count=8 both + `evidence/{diamond,pearl}/` final folders + both tracker `done`)

## STOP CONDITION

- [ ] **16 badges total (8 Diamond + 8 Pearl). STOP immediately after both Halls of Fame. No post-game of any kind** (Battle Tower, Pal Park, Stark Mountain, rematches, Route 224, contests, Underground, honey trees, Drifloon Friday). (proof: both `state.badges` count=8 + both HoF screenshots; do not act further)
- [ ] Both final `.sav`/`.dsv` files in `evidence/diamond/` and `evidence/pearl/` UTC folders; tracker complete; no other-project/ai-plays-online data touched. (proof: `ls -l evidence/{diamond,pearl}/*/<ROM basename>.{sav,dsv}` + preflight path audit)
