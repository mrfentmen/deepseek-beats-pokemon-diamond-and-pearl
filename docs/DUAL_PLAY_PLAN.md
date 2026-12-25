# Pokémon Diamond + Pearl — Dual-Game Master Playbook

Goal: finish **both** retail Rev 5 ROMs in lockstep — new game → 8 badges each → Galactic/Lakes → Spear Pillar → Sunyshore → Victory Road → Barry final → Elite Four → Cynthia → Hall of Fame + credits.
**16 badges total. STOP after both Halls of Fame.** No post-game (Battle Tower, Pal Park, Stark Mountain, rematches, optional legendaries, contests, Underground, honey trees, Drifloon Friday, Route 224).

Companions: `GAME_INFO.md` (facts; lead-owned — see correction list at end), `BEAT_PLAN.md` (single-game checklist; lead-owned), `ROUTE.md`, `BOSSES.md`, `TEAM.md`, `ITEMS.md`, `PUZZLES.md`, `RUNBOOK.md` (run ops), `PROGRESS_TEMPLATE.md` (evidence log).

## Source legend and honesty banner

- **[DECOMP]** — exact file:line/field in `tools/pokediamond/`. Highest confidence.
- **[WEB]** — named web URL. Not decomp-verified.
- **[UNVERIFIED]** — not provable from a parseable source. Never treat as fact live without checking.
- **[LIVE]** — confirmed against the running typed harness on the real ROMs. **None of the game steps below are [LIVE] yet.** Everything is desk-verified only; the entire ladder is **UNVERIFIED-LIVE** until `RUNBOOK.md` preflight passes and the first in-game save/checkpoint is observed.

Every game fact below cites the Phase-1 doc that carries it; that doc in turn cites decomp field or WEB URL. No emulator was run, no port bound, no ROM bytes inspected by this author.

ROMs on disk (names verified: `README.md:3`, `ITEMS.md §11`): Diamond `ADAE` `rom/Pokemon - Diamond Version (USA) (Rev 5).nds`; Pearl `APAE` `rom/Pokemon - Pearl Version (USA) (Rev 5).nds`. SHA-256 prefixes from prior pass: `e29bc6eb…c738454` / `2dcc4710…02c3a84c` (re-hash at first live save if needed).

---

## 1. Two instances — identity and isolation

| | Diamond | Pearl |
|---|---|---|
| ROM code | `ADAE` | `APAE` |
| MCP URL | `http://127.0.0.1:3030/mcp` | `http://127.0.0.1:4040/mcp` |
| Data dir (`AI_PLAYS_ONLINE_DATA_DIR`) | `.harness/diamond-data` | `.harness/pearl-data` |
| Session file (`MCP_SESSION_FILE`) | `tools/.mcp_session.diamond` | `tools/.mcp_session.pearl` |
| Log | `.harness/logs/diamond.log` | `.harness/logs/pearl.log` |
| Save (verified on disk) | `.harness/diamond-data/saves/Pokemon - Diamond Version (USA) (Rev 5).dsv` | `.harness/pearl-data/saves/Pokemon - Pearl Version (USA) (Rev 5).dsv` |
| Evidence dir | `evidence/diamond/` | `evidence/pearl/` |

Source: `tools/agent/README.md:16-38`, `tools/launch_dp.sh:14-25`, `TEAM.md` n/a. Save filenames **re-check at first live save** — current `.dsv` files may be test artifacts.

Both instances: `DECISION_BACKEND=mcp`, `START_MUTED=true`, `EMULATOR_CORE=desmume`, Java 21 (`tools/launch_dp.sh:121-124`). Cores copied/symlinked per data dir from `~/.ai-plays-online/cores/` as runtime-only source (`tools/launch_dp.sh:95-113`).

Isolation hard rules (`tools/agent/dp_dual_preflight.py:63-78`, `tools/launch_dp.sh:71-82`):
- One MCP client per instance, parameterised by `MCP_URL` / `MCP_SESSION_FILE`. Never cross streams.
- Never share a data dir, session file, URL, or saves dir between games.
- Never point a data dir at `~/.ai-plays-online/` or touch `~/.ai-plays-online/saves/`.
- Never copy a save from one game's dir into the other. A lagging game replays its **own** last checkpoint.

## 2. Driver contract (all UNVERIFIED-LIVE)

From `tools/agent/README.md:91-106`:

- Typed loop: `get_state` → `settle()` (dialogue / yes_no / move_select / move_learn / evolution) → if `battle_command` → `auto_battle` → if `overworld` → `go_to`/`interact` → on `INTERRUPTED` read `screen.kind`, settle/fight, retry same target. Never blind-mash. Never blind-retry mid-battle/menu. Targets only from `get_state.actions`.
- **type-scored `auto_battle` needs battler move strings** in `move:<id> Name (Type, category, power N, ...) pp/max` form (id + `(Type,` + `power N` + `pp/max`); lighter team-form `Name pp/max` is not enough. Missing type/power prints `BATTLE_DATA_MISSING` and **fails closed** — no attack (`tools/agent/README.md:96`, `tools/dp_bot.py:261-296,444-447`).
- `set_options{text_speed:fast,battle_scene:off,battle_style:set}` at new game/after soft reset. Verify in `state.options` **and** the `set_options` entry in `state.actions` ending with ` = now` (`fast = now`, `off = now`, `set = now`) (`tools/dp_bot.py:602-640`).
- Healing threshold: `auto_battle` heals at **≤42% HP** (`pct <= 0.42`, `tools/dp_bot.py:379,453-459`).
- `go_to` refuses blind coordinates / ids not in `state.actions`; 3 identical no-progress signatures → `STUCK`, screenshot, stop (`tools/dp_bot.py:538-590`).
- `save_game` **overworld only** (`tools/dp_bot.py:652-656`).
- EXP: route trainers once; **Vs. Seeker loops beside a PC/outdoor route** only when under level target. Skip wild grass, honey, Underground, contests, Drifloon Friday. Vs. Seeker automation currently **fail-closed** — harness exposes no `vs_seeker` action (`tools/dp_bot.py:708-739`). Manual/screenshot until Agent A adds it.
- DP-specific reader needs **Defog (HM05)** and **Rock Climb (HM08)** field routes gated by badges; TMs single-use; HMs reusable, forget only at Canalave Move Deleter (`GAME_INFO.md §2`).

## 3. Team (both games; no version-exclusive required)

| Slot | Mon | Get | Corrected moves — with source |
|---|---|---|---|
| 1 | **Infernape** Fire/Fighting | Chimchar starter, Lv14→Lv36 | **Flame Wheel (Lv21 as Infernape; 17 Chimchar/19 Monferno)** → **Flare Blitz Lv57**, **Close Combat Lv41 as Infernape / Lv36 as Monferno**, Mach Punch Lv14. `[TEAM §3a: wotbl[390/391/392]]`. "Flare Wheel" is not a move — `waza_tbl.json` has `MOVE_FLAME_WHEEL` only `[BOSSES §6.2]`. |
| 2 | **Staraptor** Normal/Flying | Starly R201/202, Lv14→Lv34 | Fly (HM02) + Defog (HM05) + Brave Bird Lv49 + **Close Combat Lv34** — fills all 4 slots; Aerial Ace/Roost only via Canalave Move Deleter `[TEAM §3a/§4: wotbl[398], personal.json hms=[2,5]]`. |
| 3 | **Luxray** Electric | Shinx R203, Lv15→Lv30 | Bite Lv13, Spark Lv18, Crunch Lv35, Discharge Lv56; TM24/25/57. **Cannot learn TM65 Shadow Claw** `[TEAM §3a/§3b, ITEMS §3]`. |
| 4 | **Gastrodon** Water/Ground | Shellos R205, Lv30 | Surf HM03, Waterfall HM07, **TM26 Earthquake** or **Muddy Water Lv41**, **TM13 Ice Beam** for Garchomp 4×. **Earth Power does not exist in D/P learnset** (absent from `wotbl[423]`; no DP tutor) `[TEAM §3a/§3b: wotbl[423], tms[423]=26; ITEMS §1/§4]`. |
| 5 | **Roserade** Grass/Poison | Budew R204 day (friendship→Roselia→Shiny Stone) or Roselia R212 | Grass Knot TM86, Sludge Bomb TM36, Energy Ball TM53 / Giga Drain TM19 `[TEAM §3a/§3b]`. |
| 6 | **Bronzong** Steel/Psychic | **Bronzor R206 / Wayward Cave / Mt. Coronet 2F-3F / Turnback Cave** (NOT R209/210), Lv33 | Extrasensory Lv19, Gyro Ball Lv38, Hypnosis; backup Strength/Rock Smash `[TEAM §1/§3a/§4; WEB Serebii #436]`. |
| HM | **Bibarel** early helper | Bidoof R201, Lv15 | Rock Smash + Cut + Strength early; **NO Defog** — `hms[]=[1,3,4,6,7,8]` (Bidoof `[1,6]`). Deposit when six assembled `[TEAM §4: personal.json idx399/400; ITEMS §4]`. |
| Shellos form | **West Sea R205 in BOTH games**; East Sea R213/224 (D), 212S/213 (P). Cosmetic — same stats/learnset `[TEAM §2; WEB]` | | |

HM carriers forced by compatibility `[TEAM §4: personal.json hms[]]`: Fly+Defog → **Staraptor only**; Surf+Waterfall → Gastrodon or Bibarel; Rock Climb → Bibarel or Infernape; Cut → Bibarel/Infernape/Roserade; Strength/Rock Smash → many. 4-slot conflicts are real: Staraptor (Fly/Defog/Brave Bird/Close Combat) and Gastrodon (Surf/Waterfall/Ice Beam + Earthquake or Muddy Water) are full.

Level targets at bosses (do not arrive under): Roark 14, Gardenia 22, Maylene 30, Wake 30, Fantina 36, Byron 39, Candice 42, Volkner 49, **E4 entry 61-63**, Cynthia 60+ with Full Restore before Garchomp. `[TEAM §5: trdata ace levels + growtbl; BOSSES §2]`

## 4. Explicit switch schedule (Diamond 3030 ↔ Pearl 4040)

- **Both app processes stay up all session.** Never kill one to "switch".
- **Switch only at a saved overworld checkpoint**: `get_state.screen.kind == "overworld"`, all dialogue/menus settled, `save_game` returned ok, save copied to that game's `evidence/` dir, and `PROGRESS_TEMPLATE.md` row updated. Never mid-battle, mid-puzzle, mid-menu, mid-script, or while an action is in flight.
- **Cadence = one tier at a time, in lockstep**: play Diamond from its tier-start checkpoint through to the tier's "save/evidence checkpoint" (below) → save + evidence → switch to Pearl → play the **same tier** from Pearl's last saved checkpoint to the same checkpoint → save + evidence → both at tier N → advance to tier N+1. Tier 7 (story climax) may be split at its two named save points if a game must pause.
- **Bringing a lagging game up**: replay that game's **own** last good save forward through the missed tier(s). Do **not** copy saves across data dirs and do **not** "catch up" by editing a save/RAM. If Pearl is at tier N-1 while Diamond is at N, replay Pearl's tier N-1 to its checkpoint, then tier N, then resume lockstep.
- **Pause mid-tier**: if a game must be left, walk to nearest PC, heal, save, record "tier N / step <name>" in the tracker, then switch. Resume from that exact step — re-read `get_state` first; never assume state carried over.
- `dp_dual_orchestrator.py` saves before each switch and refuses any non-overworld screen (`tools/agent/README.md:61-73`, `dp_dual_orchestrator.py:34-43,90-102`); use it for checkpoint turns, not as a battle driver.

## 5. Lockstep stage ladder — tiers 0–8

**Every tier below applies to BOTH games.** "Diamond (3030)" and "Pearl (4040)" each execute the identical shared checklist unless a **D/P split** line says otherwise. Each tier ends with one save/evidence checkpoint in **each** data dir, which is also the switch point to the other game. All tiers are **UNVERIFIED-LIVE**.

### Tier 0 — Twinleaf → Lake Verity → Sandgem → Jubilife → R203 → Oreburgh (Coal)
- **Objective / both games**: new game, name player+rival, set options, pick Chimchar, Pokédex, Pokétch, Barry 1, HM06, Roark → Coal.
- **Route**: rival-at-home → Lake Verity briefcase **Chimchar** → auto Starly battle → Sandgem Rowan **Pokédex** → Jubilife: 3 clowns' trivia (all "yes") → 3 Coupons → Pokétch Co. President → **Pokétch**; Jubilife TV gives Fashion Case/starter mask only (skip) → R203 **Barry 1** → Oreburgh Gate Hiker **HM06 Rock Smash** → Oreburgh Mine **B2F south of coal slab, talk Roark** → Oreburgh Gym Roark. `[ROUTE §4 Stage 0; PUZZLES §1/§3.1; ITEMS §6: coupons/Pokétch WEB]`
- **Catches**: Starly (R201/202), Bidoof (R201/202), Shinx (R203). `[TEAM §1 WEB]`
- **Trainers worth fighting**: all R201–203 route trainers once; Barry 1 (idx249: Starly 7, Piplup 9) `[BOSSES §3.1: trdata[249]]`.
- **Level target**: Lv14 (Roark ace Cranidos 14) `[TEAM §5]`.
- **HM/TM**: HM06 Rock Smash (Coal gate `field_move.c:367`, DECOMP); TM76 Stealth Rock prize (WEB `ITEMS §3`).
- **Items/shopping**: Poké Balls 200, Potions 300 (DECOMP `item_data.json` / `scrcmd_mart.c:286,290`); 5 balls from R202 tutorial (WEB).
- **Boss counter**: Roark Geodude 12 / Onix 12 / Cranidos 14 → Fighting 4× Cranidos (Infernape Mach Punch Lv14 / Close Combat), Water/Grass 4× Rock/Ground for the first two; heal before Cranidos (Headbutt flinch) `[BOSSES §1.1]`.
- **Save/evidence checkpoint**: after starter; after Coal at Oreburgh PC → `evidence/diamond/`, `evidence/pearl/`.
- **Exit criteria**: Coal badge; Rock Smash usable; 3 team mons caught; options verified `fast/off/set = now`.
- **Fallback**: gym locked → talk Roark at mine B2F south side (WEB `PUZZLES §3.1`). Pokétch: if clown coupon flow stalls, screenshot and check `state.actions` for the clown/President targets.
- **D/P split**: none.

### Tier 1 — R204/Ravaged Path → Floaroma + Valley Windworks → Eterna Forest → Gardenia (Forest) → Galactic Eterna Building/Bicycle
- **Objective / both games**: **Windworks/Floaroma BEFORE Gardenia** (fixes old Tier 1/2 ordering); Forest badge; **then** Galactic Eterna Building → Bicycle.
- **Route**: R204 south → Ravaged Path (Rock Smash, Coal) → Floaroma → R205 SW → Windworks exterior, door grunt locks himself in → **Floaroma Meadow Honey Man → Works Key** after 2 grunts → Windworks interior unlock → **Commander Mars** (idx295, location INFERRED/WEB) → R205 SW revisit → Eterna Forest (Cheryl forced double battles; she heals) → Eterna City → **Cynthia HM01 Cut** → Eterna Gym: 4 hidden trainers in order (Lass Caroline → Aroma Lady Jenna → Aroma Lady Angela → Beauty Lindsay) → **Gardenia** → **Forest badge, Cut usable** → **Galactic Eterna Building** (cut plants, grunts, **Jupiter** idx406, rescue Rad) → **Bicycle**. `[ROUTE §1/§4 Stage 1, §7 corrections 1-4; PUZZLES §2 step 1, §3.2; ITEMS §6 Works Key/Bicycle WEB]`
- **Catches**: Budew R204 daytime (friendship→Roselia→Shiny Stone), Shellos R205 (**West Sea in both**), Buizel optional skip `[TEAM §1/§2]`.
- **Trainers worth fighting**: Mars idx295 (Zubat 14/Purugly 16, levels UNVERIFIED web — trust `state.battle`), 4 hidden Eterna trainers, route trainers to Lv22 `[BOSSES §4.1; PUZZLES §3.2]`.
- **Level target**: Lv22 (Gardenia ace Roserade 22) `[TEAM §5]`.
- **HM/TM**: HM01 Cut (Forest gate `field_move.c:200` DECOMP); Works Key; Bicycle **mandatory for R206** (WEB); TM86 Grass Knot prize (WEB).
- **Items/shopping**: heal at Floaroma/Eterna PC; Full Heal for Gardenia Stun Spore.
- **Boss counter**: Gardenia Cherubi 19 / Turtwig 19 / Roserade 22 — Infernape Fire 2× all, Staraptor Flying 2× all (resists Grass Knot); Roserade holds Sitrus (heals at 25%), Stun Spore → Full Heal. `[BOSSES §1.2]`
- **Save/evidence checkpoint**: Eterna PC **after Forest badge and after Bicycle** → both evidence dirs. Switch point.
- **Exit criteria**: Forest badge + Bicycle in bag; Cut usable; Windworks event done.
- **Fallback**: Cheryl partner routing fails → screenshot/manual steps (UNVERIFIED reader support). Hidden-trainer order per `PUZZLES.md §3.2`.
- **D/P split**: none.

### Tier 2 — Cycling Road → Hearthome 1st visit → R209 → Solaceon → Veilstone (Cobble) → Warehouse Fly
- **Objective / both games**: Hearthome first-visit Contest Hall step; HM04; **Vs. Seeker**; Maylene; HM02 Fly. **Galactic Eterna Building already done in Tier 1.**
- **Route**: R206 Cycling Road (**ride-only, Bicycle required**) → R207 (**Vs. Seeker from Dawn/Lucas at Cycling Road junction**, WEB, not Jubilife TV) → R208 → **Hearthome 1st visit: talk Fantina outside Super Contest Hall AND ENTER the hall** (required to unblock R209), talk Barry, leave — do NOT expect gym open → R209 Lost Tower 5F **HM04 Strength** (held unusable until Mine) → Solaceon (skip Day Care/Ruins) → R210S/R215 → Veilstone → **Maylene** (sliding wall panels) → Cobble badge, Fly usable → professor's assistant outside gym → **Galactic Warehouse** grunt tag battle → **HM02 Fly** (teach Staraptor). `[ROUTE §4 Stage 2; PUZZLES §2 step 1, §3.3; ITEMS §6 Vs. Seeker/Bicycle WEB]`
- **Catches**: **Bronzor on R206 (Lv15) or Wayward Cave 1F/B1F (Lv14-17)** — Route 209/210 is WRONG `[TEAM §1; WEB Serebii #436]`.
- **Trainers worth fighting**: Maylene idx317 + gym Black Belts, Warehouse grunts; Barry 2 at Hearthome idx472 is **placed in Tier 4** (exact visit UNVERIFIED, `ROUTE §4 Stage 2`).
- **Level target**: Lv30 (Maylene ace Lucario 30) `[TEAM §5]`.
- **HM/TM**: HM04 Strength (hold until Mine), HM02 Fly (Cobble gate `field_move.c:232` DECOMP); TM60 Drain Punch prize (WEB).
- **Items/shopping**: Vs. Seeker (R207); Veilstone Dept Store sells Ultra Balls/Max Repel early (DECOMP `scrcmd_mart.c:268-282`) — but **TM13 is NOT sold there** (`scrcmd_mart.c:131-139,196-205`, DECOMP).
- **Boss counter**: Maylene Meditite 27 / Machoke 27 / Lucario 30 — Staraptor Flying 2× first two, Infernape Fire/Fight 2× Lucario; Lucario Bone Rush is Ground 2× on Infernape → heal before Lucario if <70% `[BOSSES §1.3]`.
- **Save/evidence checkpoint**: Veilstone PC after Cobble + Fly → both evidence dirs. Switch point.
- **Exit criteria**: Cobble badge; Fly usable; Bicycle; Vs. Seeker; Contest Hall entered.
- **Fallback**: Maylene panel step list `PUZZLES.md §3.3`; heal before entering (gym resets on exit).
- **D/P split**: none.

### Tier 3 — R214 → Valor Lakefront → R213 → Pastoria (Fen) → Barry 3
- **Objective / both games**: HM05 Defog from Great Marsh; Fen badge; Barry 3.
- **Route**: R214 (skip Ruin Maniac Cave) → Valor Lakefront hotel rest (R222 to Sunyshore still blocked pre-Spear-Pillar) → R213 → Pastoria PC → **Great Marsh man → HM05 Defog**, leave immediately (no safari loop) — **teach Defog to Staraptor only** (Bibarel cannot, `hms[]` no 5) → (Barry 3 on Pastoria approach, tile UNVERIFIED WEB) → **Pastoria Gym** water switches **yellow→green→blue→green→yellow→blue** → Wake → **Fen badge, Defog usable**. `[ROUTE §4 Stage 3; PUZZLES §3.4; TEAM §4; ITEMS §4]`
- **Catches**: none required (team slots filled by Tiers 0-2).
- **Trainers worth fighting**: Wake idx316; Barry 3 idx475 (Starly 26/Roselia 25/Ponyta 25/Prinplup 28) `[BOSSES §3.3]`.
- **Level target**: Lv30 (Wake ace Floatzel 30) `[TEAM §5]`.
- **HM/TM**: HM05 Defog (Fen gate `field_move.c:335` DECOMP); TM55 Brine prize (WEB).
- **Items/shopping**: heal at Pastoria PC; Full Heal for Bite/Swagger confusion.
- **Boss counter**: Wake Gyarados 27 / Quagsire 27 / Floatzel 30 — Luxray Electric **4× Gyarados / 2× Floatzel / 0× Quagsire**; Roserade Grass Knot 4× Quagsire but **do NOT send Roserade into Floatzel (Ice Fang 2×)**; Luxray answers Floatzel. `[BOSSES §1.4]`
- **Save/evidence checkpoint**: Pastoria PC after Fen → both evidence dirs. Switch point.
- **Exit criteria**: Fen badge; Defog on Staraptor; safari skipped.
- **Fallback**: water-switch order `PUZZLES.md §3.4` screenshot-verified per step.
- **D/P split**: none.

### Tier 4 — R211 → Celestic (HM03/Old Charm) → Hearthome (Relic) → Barry 2
- **Objective / both games**: Surf acquisition without the R210 north trap; Fantina; Barry 2.
- **Route**: **Fly/walk Eterna → Route 211 east → Celestic** (do NOT use R210 north: hard gate is Psyduck + Cynthia's Secret Medicine then Old Charm; Defog only clears optional fog) → Celestic Ruins grunt + mural → **Old Charm from Cynthia** (after curing Psyduck on R210) → hand charm to grandmother → **HM03 Surf** (teach Gastrodon; DECOMP `tms`/`hms` compatible) → Fly/walk Hearthome → gym now open (Contest Hall step done in Tier 2) → heal, **Barry 2 idx472** → **Fantina** math doors **right / middle / left / right = 15 / 40 / 39 / 15** (DECOMP-VERIFIED `msgdata narc_0100.h:9, narc_0101.h:9, narc_0102.h:9, narc_0103.h:9`) → **Relic badge → Surf usable now**. `[ROUTE §4 Stage 4, §2 timing; PUZZLES §2, §2.1; ITEMS §6 Old Charm WEB]`
- **Trainers worth fighting**: Barry 2 idx472 (Starly 19/Roselia 20/Ponyta 20/Prinplup 21); Fantina idx318.
- **Level target**: Lv36 (Fantina ace Mismagius 36) `[TEAM §5]`.
- **HM/TM**: HM03 Surf — **usable only after Relic despite being held earlier** (DECOMP `field_move.c:265` + WEB gym unlock); Relic TM65 Shadow Claw prize (WEB) — **do NOT teach to Luxray** (compat `ITEMS §3`).
- **Items/shopping**: Full Heals (Double Team/Confuse Ray), Hyper Potions; heal full before Barry 2 (Endeavor can leave you at 1 HP).
- **Boss counter**: Fantina Drifblim 32 / Gengar 34 / Mismagius 36 — **Luxray Bite/Crunch Dark 2× on all three** (Drifblim also weak to Electric); **no Normal/Fighting moves vs Ghosts**; Staraptor immune to Ghost STAB; Confuse Ray ×2 → Full Heal; heal before Mismagius (Sitrus). Barry 2 → Infernape Fire vs Roselia, Luxray Electric vs Prinplup, Full Heal for Stun Spore. `[BOSSES §1.5, §3.2]`
- **Save/evidence checkpoint**: Hearthome PC after Relic → both evidence dirs. Switch point.
- **Exit criteria**: Relic badge; Surf genuinely usable (`go_to` surf route succeeds); Fantina open.
- **Fallback**: door recipe `PUZZLES.md §2.1`; if "Correct!" not shown, settle forced trainer battle and redo the same floor. Never use decomp-unverified tile coords.
- **D/P split**: none.

### Tier 5 — R218 → Canalave (Mine) → Barry 4 → Canalave Library event
- **Objective / both games**: Mine badge; **then Canalave Library event = trigger for all lake events**.
- **Route**: Fly Jubilife → R218 surf segment (Relic gate passes) → Canalave PC → **Barry 4 idx478 on drawbridge** (pre-gym, `PUZZLES §3.6`) → Iron Island with Riley optional — **skip Riolu egg** unless egg/party handling solid → **Byron Gym: lifts + moving platforms (13-ride shortest route), NOT minecarts** → **Byron → Mine badge → Strength usable** → Move Deleter house south of PC only if an HM blocks a boss move → **Canalave Library top floor: Rowan/Barry/Dawn, Lake Valor bomb assignment**. `[ROUTE §4 Stage 5, §7 correction 11; PUZZLES §1/§3.6]`
- **Trainers worth fighting**: Barry 4 idx478 (Staravia 31/Roselia 32/Heracross 30/Ponyta 32/Prinplup 35); Byron idx250.
- **Level target**: Lv39 (Byron ace Bastiodon 39) `[TEAM §5]`.
- **HM/TM**: Strength usable (Mine gate `field_move.c:303` DECOMP); TM91 Flash Cannon prize (WEB) → Bronzong (compat DECOMP).
- **Items/shopping**: heal; Full Heal for Hypnosis/Confuse Ray; expect enemy Hyper Potion + Full Restore.
- **Boss counter**: Byron Bronzor 36 / Steelix 36 / Bastiodon 39 — Infernape Fire 2× Bronzor/Steelix; **vs Bastiodon use Infernape Fighting (Close Combat) 4× or Gastrodon TM26 Earthquake 4× — Fire is only neutral** (Earth Power does not exist in D/P); Bastiodon Chesto Berry + Rest → do not stall; Full Restore. Barry 4 → Staraptor Flying 4× Heracross; Infernape Fire vs Roselia; Toxic Spikes/Grass Whistle → Antidote/Full Heal; heal full (5 mons). `[BOSSES §1.6, §3.4; TEAM §3b]`
- **Save/evidence checkpoint**: Canalave PC after Mine **and after Library event** → both evidence dirs. Switch point.
- **Exit criteria**: Mine badge + Library event complete (lake gate).
- **Fallback**: lift/platform step list `PUZZLES.md §3.6`.
- **D/P split**: none.

### Tier 6 — R216 → R217 (HM08) → Snowpoint (Icicle) → TM13 backtrack
- **Objective / both games**: Icicle badge; Rock Climb; **Ice Beam after Candice, not before**.
- **Route**: Canalave → R216 → R217 snowfield **HM08 Rock Climb pickup** (no badge needed to pick up) → Snowpoint PC → **Candice** ice-slide puzzle (slide stops at wall/snow patch/snowball/trainer; only downhill momentum breaks snowballs) → **Icicle badge → Rock Climb usable** → **backtrack R216 with Rock Climb for TM13 Ice Beam east of Skier Andrea** (field tile **WEB**, needs Rock Climb; teach Gastrodon). `[ROUTE §4 Stage 6, §7 correction 15; PUZZLES §3.7]`
- **TM13 honesty** (from `ITEMS.md §1`): **DECOMP** — not in Veilstone Dept Store (`scrcmd_mart.c:131-139,196-205` TM arrays lack `ITEM_TM13`); **10,000 coins at Veilstone Game Corner** (`scrcmd_prizes.c:23`). **WEB** — Route 216 tile east of Skier Andrea requires Rock Climb (Bulbapedia Sinnoh Route 216 / DP Walkthrough Part 16). **The Route 216 tile is NOT decomp-verified.** If the field tile cannot be found, use the Game Corner (DECOMP price) — teach before League regardless.
- **Trainers worth fighting**: Candice idx319; route trainers R216/217 to Lv42.
- **Level target**: Lv42 (Candice ace Abomasnow 42) `[TEAM §5]`.
- **HM/TM**: HM08 Rock Climb (Icicle gate `field_move.c:431` DECOMP); TM72 Avalanche prize (WEB).
- **Items/shopping**: 10,000 coins if Game Corner route; Full Heal for Grass Whistle.
- **Boss counter**: Candice Snover 38 / Sneasel 38 / Medicham 40 / Abomasnow 42 — Infernape Fire 4× Snover/Abomasnow, 2× Sneasel; Fighting 4× Sneasel but **0.5× vs Medicham** → Staraptor Flying 2× Medicham (watch Ice Punch 2×); Avalanche doubles to 120 after damage; keep Roserade/Staraptor away from Abomasnow; Grass Whistle → Full Heal. `[BOSSES §1.7]`
- **Save/evidence checkpoint**: Snowpoint PC after Icicle, and again after Ice Beam backtrack → both evidence dirs. Switch point.
- **Exit criteria**: Icicle badge; Rock Climb usable; TM13 taught to Gastrodon (confirmed in `team[]`).
- **Fallback**: slide step list `PUZZLES.md §3.7`; Game Corner 10,000-coin DECOMP route if tile missing.
- **D/P split**: none.

### Tier 7 — Lakes Valor→Verity→Acuity → Galactic HQ → Spear Pillar (story climax)
- **Objective / both games**: lake events in order; HQ key chain; Spear Pillar in corrected order.
- **Route**: **Lake Valor (Saturn) → Lake Verity (Mars/Dawn) → Lake Acuity (Jupiter)** — NOT Acuity-first (fixes `BEAT_PLAN`/old `DUAL_PLAY_PLAN`) → Fly Veilstone: grunt outside HQ drops **Storage Key** → HQ 1F door refuses → Galactic Warehouse B2F grunts → **Galactic Key** → back to HQ → warp panels → 4F office **Cyrus** → 4F lab **Saturn** → free guardians → Cyrus gives **Master Ball** (WEB; verify `bag[]`, never assume) → Mt. Coronet (Surf + Strength + Rock Smash + Rock Climb, Defog useful) → **Spear Pillar: grunt double → Mars & Jupiter multi battle WITH Barry → Cyrus → THEN Dialga/Palkia Lv47** (WEB; old docs reversed this). Save on the overworld tile before the pillar; no Escape Rope mid-event. `[ROUTE §1/§4 Stage 7, §7 corrections 5-8; PUZZLES §4; ITEMS §6; BOSSES §4]`
- **Trainers worth fighting**: Saturn idx408/409, Mars idx405/528, Jupiter idx407, Cyrus idx403/404, Barry multi (story), legendary. **Galactic event↔trainer-index mapping is INFERRED/UNVERIFIED** (`BOSSES §4`, `ROUTE §8`) — use `state.battle` types, not labels from the plan.
- **Level target**: party ~44-47 before pillar (Cyrus ace Weavile 48; legendary Lv47 WEB).
- **HM/TM**: all of Surf/Strength/Rock Smash/Rock Climb; Ice Beam already on Gastrodon.
- **Items/shopping**: Ultra Balls ×20 (Dept Store or mart, DECOMP prices), Revives; check `bag[]` for Master Ball before any catch attempt; catching the legendary is optional — defeating it advances story.
- **Boss counter**: Saturn idx408 Kadabra 35/Bronzor 35/Toxicroak 37 → Luxray Bite, Infernape Fire, Gastrodon Ground; Jupiter idx407 Bronzor 41/Golbat 41/Skuntank 46 → Gastrodon Ground on Skuntank, Luxray Electric on Golbat, Infernape Fire on Bronzor — **Golbat Mean Look → kill it first**; Cyrus idx404 Honchkrow 45/Crobat 46/Gyarados 45/Weavile 48 → **Ground does 0 to Honchkrow/Crobat — use Luxray Electric**, Electric 4× Gyarados, Infernape Fighting 4× Weavile; expect 1 Full Restore + 1 Super Potion. `[BOSSES §4.2-4.5]`
- **Save/evidence checkpoint**: before Mars/Jupiter; after Cyrus + legendary resolves → both evidence dirs. Switch point.
- **Exit criteria**: story climax done; R222 blockade cleared.
- **Fallback**: if an event step stalls, screenshot + `state.actions`; locations of Galactic battles are INFERRED, so follow on-screen state rather than forcing a named target.
- **D/P split — the ONLY hard version split**: **Dialga in Diamond / Palkia in Pearl, Lv47** (WEB `ROUTE §6`). Everything else identical.

### Tier 8 — Sunyshore (Beacon) → Victory Road → Barry final → E4 → Cynthia → Hall of Fame
- **Objective / both games**: final badge, Victory Road, Barry final, E4, Cynthia, credits. **STOP.**
- **Route**: R222 (opens after Spear Pillar) → Sunyshore → **talk Flint outside gym → Vista Lighthouse elevator → observation deck → talk Volkner → return** (he then goes to gym) → gym **gear puzzle: blue 90° CW / green 90° CCW / red 180°** → **Volkner → Beacon badge** → Jasmine north beach **HM07 Waterfall** → R223 Surf + Waterfall → League South → **Victory Road (Surf + Strength + Rock Smash + Waterfall + Rock Climb; + Bicycle for one jump; NO Route 224 — postgame)** → **Barry final idx481 at League castle after Victory Road** → League PC heal/stock → Aaron → Bertha → Flint → Lucian → Cynthia → **Hall of Fame + credits**. `[ROUTE §4 Stage 8-9, §7 corrections 9-10; PUZZLES §1/§3.8]`
- **Trainers worth fighting**: Volkner idx320; Barry 5 idx481; Aaron 261, Bertha 262, Flint 263, Lucian 264, Cynthia 267.
- **Level target**: Lv49 for Volkner; **E4 entry 61-63**; Cynthia 60+ `[TEAM §5]`.
- **HM/TM**: HM07 Waterfall (Beacon gate `field_move.c:399` DECOMP); TM57 Charge Beam prize (WEB); TM13 Ice Beam must already be on Gastrodon.
- **Items/shopping**: League PC — 15+ Hyper/Full Restore, 10 Revive, Full Heal, Antidote, Max Repel. Full Restore sold **only at 8 badges** (DECOMP `scrcmd_mart.c:294`); stock earlier with Hyper Potions (5 badges) where needed.
- **Boss counter**: Volkner Raichu 46/Ambipom 47/Octillery 47/Luxray 49 — Gastrodon Ground immune to Electric, **but Volkner's Octillery has Ice-type Aurora Beam (2× vs Roserade) — do NOT switch Roserade in; use Luxray/Infernape, heal first** (DECOMP `waza_tbl` Aurora Beam = TYPE_ICE; `BOSSES §1.8/§6.1`). Ambipom Nasty Plot+Baton Pass → switch Gastrodon in on the pass. Barry 5 → Staraptor Flying 4× Heracross, Infernape Fire vs Roserade/Rapidash, Gastrodon Ground vs Empoleon, Staraptor/Bronzong immune to Snorlax Earthquake; heal full. E4: Aaron → Staraptor Flying / Infernape Fire (**Heracross resists Fighting — use Fire/Flying**); Bertha → Roserade Grass Knot / Gastrodon Surf (Staraptor & Bronzong immune to Earthquake; Whiscash Fissure = don't stall); Flint → Gastrodon vs Rapidash/enemy Infernape, **Luxray for Drifblim (not Roserade — 0.5× on both types)**, beware Will-O-Wisp; Lucian → Luxray Bite, Bronzong walls Psychic, Infernape/Gastrodon vs enemy Bronzong. Cynthia — **4 Full Restores** (`trdata[267].items[]`), no type weakness on Spiritomb (neutral STAB + items), Roserade → Infernape Fire, Gastrodon → Roserade Grass, Lucario → Gastrodon Ground, Milotic → Luxray Electric/Roserade Grass (**Mirror Coat — don't discharge low-HP Luxray**), **Garchomp 66 → Gastrodon Ice Beam 4×, heal to full first, Garchomp holds Sitrus Berry so finish it, allow no setup**. `[BOSSES §1.8, §2, §3.5]`
- **Save/evidence checkpoint**: after Beacon; before Victory Road; **League PC before E4**; final save + evidence copy after HoF → `evidence/diamond/`, `evidence/pearl/`.
- **Exit criteria**: both games 8/8 badges, Hall of Fame + credits, final saves copied, tracker complete. **Then stop. No post-game.**
- **Fallback**: gear step list `PUZZLES.md §3.8`. E4 has no heal between members — if wiped, reload the League PC save, re-stock, retry; no save-state rewinds, no RAM/save edits, no cheats.
- **D/P split**: none after the legendary.

## 6. Boss counter sheet (consolidated; all species/levels DECOMP via `BOSSES.md`)

- Roark idx246: Geodude 12, Onix 12, Cranidos 14 → Fighting / Water / Grass.
- Gardenia idx315: Cherubi 19, Turtwig 19, Roserade 22 → Fire / Flying; Full Heal (Stun Spore).
- Maylene idx317: Meditite 27, Machoke 27, Lucario 30 → Flying / Fire+Fight.
- Wake idx316: Gyarados 27, Quagsire 27, Floatzel 30 → Luxray Electric / Roserade Grass (not vs Floatzel).
- Fantina idx318: Drifblim 32, Gengar 34, Mismagius 36 → **Luxray Dark only**; never Normal/Fighting.
- Byron idx250: Bronzor 36, Steelix 36, Bastiodon 39 → Fighting / **TM26 Earthquake** (no Earth Power); Fire neutral vs Bastiodon.
- Candice idx319: Snover 38, Sneasel 38, Medicham 40, Abomasnow 42 → Infernape Fire; Staraptor Flying for Medicham.
- Volkner idx320: Raichu 46, Ambipom 47, Octillery 47, Luxray 49 → Gastrodon Ground; **not Roserade vs Octillery (Aurora Beam Ice)**.
- Barry: idx249 R203, **idx472 Hearthome**, **idx475 Pastoria**, idx478 Canalave, idx481 League — five fights, not three (`BOSSES §3`).
- Galactic / Cyrus: Mars 295/405/528, Jupiter 406/407, Saturn 408/409, Cyrus 403/404 (`BOSSES §4`; locations INFERRED/UNVERIFIED).
- Aaron 261 → Fire/Flying (Heracross resists Fighting); Bertha 262 → Grass/Water (Fissure); Flint 263 → Water/Ground, Luxray for Drifblim; Lucian 264 → Dark/Steel.
- Cynthia 267: Spiritomb 61 (no weakness), Roserade 60, Gastrodon 60, Lucario 63, Milotic 63, Garchomp 66 — **4 Full Restores**; Garchomp **Sitrus Berry**; Ice Beam 4× answer.
- Trainer items: E4 ×2 Full Restore each, **Cynthia ×4** (`BOSSES §2: trdata items[]`).

## 7. Offline verification (no emulator, no ports — run from `pokemon-diamond/`)

Commands exactly as specified:
```bash
python3 tools/plan/extract_data.py
python3 tools/plan/check_plan.py --json
python3 tools/plan/check_sources.py
```
These are **offline** doc/data checks — no MCP server needed. `tools/plan/` is present and green as of final integration (136/136 checks pass); re-run before each live session and fix any `check_plan.py --json` finding before executing the affected tier.

Agent-A-dependent commands are marked **after Agent A** in `RUNBOOK.md`; do not run them until the typed DP reader is live.

## 8. Failure / recovery

- Locked gym / blocked route → re-check the tier prerequisites above and `ROUTE.md §2` gates. Fog on R210 north is **cosmetic**; the real gate is Cynthia's SecretPotion + Old Charm, so use R211 (WEB `ROUTE §2`, `PUZZLES §4`).
- Surf refused → Relic badge missing. Waterfall refused → Beacon. Rock Climb refused → Icicle. Strength refused → Mine. Defog refused → Fen.
- One app dies → relaunch **only that instance** with its own data dir/port (`RUNBOOK.md`); never copy saves between dirs; resume from its own last save.
- Same `go_to` fails 3× with no change → stop, screenshot, re-plan from `state.actions`; never loop forever. Blackout → back to last PC (money loss only), heal, retry; no save-state rewind, no RAM/save edits.
- Battle move string missing type/power → driver fails closed; fix the reader's battler move strings before continuing (do not "just attack").

## 9. Definition of done — stop condition

- [ ] Diamond: 8/8 badges; Spear Pillar + Cyrus; Barry final; Aaron→Cynthia; Hall of Fame + credits; final save in `evidence/diamond/`.
- [ ] Pearl: same, final save in `evidence/pearl/`.
- [ ] Both trackers complete (`PROGRESS_TEMPLATE.md`): badges, levels, save paths, screenshot log slots.
- [ ] **16 badges total. STOP immediately after both credits. No post-game of any kind.**

## 10. Copy-paste session start / continue prompt

```
Continue the dual Pokémon Diamond/Pearl run from /Users/<user>/Desktop/pokemon-diamond.

READ FIRST (in this order): docs/DUAL_PLAY_PLAN.md, docs/RUNBOOK.md,
docs/PROGRESS_TEMPLATE.md (<game>/progress files), docs/ROUTE.md, docs/BOSSES.md,
docs/TEAM.md, docs/ITEMS.md, docs/PUZZLES.md, tools/agent/README.md.

CHECK: (1) offline: python3 tools/plan/extract_data.py; python3 tools/plan/check_plan.py --json;
python3 tools/plan/check_sources.py — all green before play. (2) both MCP instances live
and isolated: python3 tools/agent/dp_dual_preflight.py (after Agent A). (3) each game's
get_state: screen.kind, options (fast/off/set = now), badges, team, bag, position, actions;
battler move strings carry id/type/power/pp or auto_battle fails closed. (4) current tier
and last saved checkpoint in the tracker; save path per game verified on disk.

CURRENT TIER: <from tracker>. LAST CHECKPOINT: <per game, from tracker>.
Execute only that tier's shared checklist for BOTH games in lockstep. Switch only at the
tier's saved overworld checkpoint, after save + evidence copy + tracker update. A lagging
game replays its OWN last checkpoint; never copy saves between data dirs. Apply every
correction in DUAL_PLAY_PLAN.md §3-5 (moves, HM carriers, route order, Spear Pillar order,
Volkner Octillery Aurora Beam, Cynthia 4 Full Restores). Never edit GAME_INFO.md/BEAT_PLAN.md
(lead-owned) or tools/** (Agent A/B8-owned).

STOP RULES: 3 failed go_to with no change → stop, screenshot, re-plan; non-overworld → no act;
missing move type/power → no attack; any non-DECOMP/WEB claim → label UNVERIFIED, do not
present as fact; never bind ports myself; no RAM/save edits, no save-state rewind, no cheats.
Finish at 16 badges / both Halls of Fame, then STOP — no post-game.
```

## 11. Lead-owned docs — correction status (NOT edited here)

The lead applied the large correction set to `GAME_INFO.md` and `BEAT_PLAN.md` concurrently with this work (checked 2026-12-20): Flame Wheel / Close Combat levels, no Earth Power, Bibarel-no-Defog, Bronzor routes, Shellos forms, E4 61-63 / Cynthia 4 Full Restores + Garchomp Sitrus, Aurora Beam Ice, 3-clown Pokétch, Vs. Seeker on R207, Old Charm, Route 224 postgame, Windworks-before-Gardenia, Galactic building after Gardenia + Bicycle, Byron lifts not minecarts, Volkner lighthouse + gears, Spear Pillar order, Barry idx472/475. Good.

**Still wrong in lead-owned docs (flag for lead — do not edit here):**
- `GAME_INFO.md:110` Cynthia counter "Lucario → Gastrodon ground/**Earth Power**" — Earth Power does not exist in D/P (`TEAM §3a`, `wotbl[423]`). Use TM26 Earthquake.
- `GAME_INFO.md:87` level targets "Roark 13 / Gardenia 21 / Maylene 29" are 1 under the aces 14/22/30 (`TEAM §5` prefers ≥ ace).
- `BEAT_PLAN.md:3` goal summary still reads "Spear Pillar legendary → Cyrus" (reversed; line 95 is correct).
- `BEAT_PLAN.md:89` header still "Stage 7 — Lake Acuity → ..." while line 91 correctly starts Valor.
- `BEAT_PLAN.md:91,93` lake commanders/guardians mixed: Rowan assigns **Saturn→Lake Valor**, **Mars→Lake Verity**, **Jupiter→Lake Acuity**; guardians are **Azelf (Valor) / Mesprit (Verity) / Uxie (Acuity)** (`ROUTE §4 Stage 7`: "player beats Saturn at Lake Valor, ... Lake Verity (Mars vs Dawn), then Lake Acuity"; `BOSSES §4`). Line 93 also duplicates "Lake Valor revisited: Mars battle". Correct HQ order is Cyrus (4F office) → Saturn (4F lab), not Jupiter (line 92).
- `BEAT_PLAN.md:102` "Roserade vs Octillery" — wrong: Octillery's Aurora Beam is Ice 2× vs Roserade (`BOSSES §1.8`, DECOMP `waza_tbl`). Use Luxray/Infernape.
- `GAME_INFO.md:102` "never leave Gastrodon in vs Octillery" is overly cautious — Octillery's Charge Beam is 0× vs Gastrodon and Bullet Seed ~1× (`BOSSES §1.8`). Keep Gastrodon as the Electric answer; switch only if low.

This playbook follows the **corrected** values above regardless of those residual lines. Exact replacement text for every correction is in `TEAM §7`, `BOSSES §6`, `ITEMS §10`, `ROUTE §7`, `PUZZLES §5`.
