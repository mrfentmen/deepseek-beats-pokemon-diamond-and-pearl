# Pokémon Diamond / Pearl — Verified Route & Progression Order

B5 route verification. Companion to `GAME_INFO.md`, `BEAT_PLAN.md`, `DUAL_PLAY_PLAN.md`.
No emulator run, no ports bound. Diamond and Pearl share this route; the only hard version split is the Spear Pillar legendary (Dialga in Diamond, Palkia in Pearl, Lv 47).

## Source legend — read before using any line

- **[DECOMP]** — exact file, line, and field in `tools/pokediamond/`. Highest confidence.
- **[WEB]** — named web walkthrough URL. Progression order only. NOT decomp-verified.
- **[UNVERIFIED]** — could not confirm from a parseable source. What was tried is stated. Do not treat as fact live.

Attempted decomp verification of warp/NPC/story-order data: read `files/fielddata/script/scr_seq_release/` (1051 raw `narc_*.bin` files; `file` = `data`, `strings -n 6` returns nothing), `files/fielddata/eventdata/zone_event_release/`, `files/fielddata/mapmatrix/`, `files/fielddata/areadata/`, `files/fielddata/land_data/` (all binary NARC archives), and `include/constants/flags.h` / `vars.h` (only `FLAG_SYS_SAFARI` is named; no story flags are named). `tools/` has NARC pack/unpack tools but no script decompiler. Therefore **exact warp coordinates, script indices, and story flag numbers are UNVERIFIED**; map names/IDs below are DECOMP, adjacency/order is WEB.

---

## 1. Canonical progression order (corrected)

```
Twinleaf → Lake Verity (starter) → Sandgem → Jubilife → R203 Barry 1
→ Oreburgh Gate HM06 → Oreburgh Mine (talk Roark) → Roark [Coal]
→ R204/Ravaged Path → Floaroma → R205 SW → Valley Windworks (Mars)
→ Floaroma Meadow (Works Key) → Windworks unlock → Mars
→ R205 SW revisit → Eterna Forest (Cheryl) → Eterna City
→ Cynthia HM01 → Gardenia [Forest] → Galactic Eterna Building (Jupiter, Bicycle)
→ R206 Cycling Road → R207/208 → Hearthome 1st visit (Fantina refuses, Contest Hall)
→ R209 Lost Tower HM04 → Solaceon → R210S / R215 → Veilstone
→ Maylene [Cobble] → Galactic Warehouse (HM02 Fly)
→ R214 → Valor Lakefront → R213 → Pastoria → Great Marsh (HM05 Defog) → Wake [Fen]
→ Eterna → R211 east → Celestic ruins/mural/Old Charm → HM03 Surf
→ Fly Hearthome → Fantina [Relic] (Surf now usable)
→ Jubilife → R218 (Surf) → Canalave → Barry → Iron Island (optional) → Byron [Mine]
→ Canalave Library (Rowan/Barry/Dawn; Lake Valor bomb)
→ R216 → R217 (HM08 item) → Snowpoint → Candice [Icicle] → backtrack R216 TM13 Ice Beam
→ Lake Valor (Saturn) → Lake Verity (Mars/Dawn) → Lake Acuity (Jupiter)
→ Veilstone HQ (Storage Key → Warehouse → Galactic Key → Cyrus → Saturn)
→ Mt. Coronet → Spear Pillar (Mars & Jupiter w/ Barry → Cyrus → Dialga/Palkia Lv47)
→ R222 opens → Sunyshore (talk Volkner at lighthouse) → Volkner [Beacon]
→ Jasmine HM07 Waterfall → R223 (Surf+Waterfall) → Victory Road (5 HMs)
→ League castle: Barry final → League PC → Aaron → Bertha → Flint → Lucian → Cynthia → HoF
```

**Valley Windworks verdict — the contradiction is real.** `BEAT_PLAN.md` Stage 2 line 43 and its line 45 put Windworks **after** Gardenia; `DUAL_PLAY_PLAN.md` Tier 1 line 95 puts "Floaroma Meadow/Valley Windworks (Mars)" **before** Eterna Forest/Gardenia. **DUAL_PLAY_PLAN Tier 1 is correct.** Bulbapedia's DP walkthrough puts Valley Windworks in **Part 5** and Eterna Forest/Gardenia in **Part 6** ([WEB](https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_5), [WEB](https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_6)). Cynthia's HM01 is given in Part 6 **after** the Gardenia battle ([WEB](https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_6) § "Meet Cynthia, the Researcher"). Windworks is reachable before any badge: a grunt at the plant door locks himself in, the Works Key is held by grunts in Floaroma Meadow ([WEB](https://bulbapedia.bulbagarden.net/wiki/Valley_Windworks), [WEB](https://bulbapedia.bulbagarden.net/wiki/Valley_Windworks)).

**Second contradiction:** `DUAL_PLAY_PLAN.md` Tier 1 places the Galactic Eterna Building inside Tier 1 (before Gardenia). Wrong. The building entrance is blocked by cuttable plants and needs the Forest Badge; in walkthrough order it comes after Gardenia and awards the Bicycle, which unlocks Route 206 Cycling Road in Tier 2 ([WEB](https://bulbapedia.bulbagarden.net/wiki/Team_Galactic_Eterna_Building), [WEB](https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_6)).

---

## 2. HM → badge gates (fully DECOMP-verified)

All eight field-move checks read the badge flag directly. No web needed for these.

| HM | Required badge | Exact source |
|---|---|---|
| HM06 Rock Smash | Coal (0) | `arm9/src/field_move.c:367` `FieldMove_CheckRockSmash` → `BADGE_COAL` |
| HM01 Cut | Forest (1) | `arm9/src/field_move.c:200` `FieldMove_CheckCut` → `BADGE_FOREST` |
| HM02 Fly | Cobble (2) | `arm9/src/field_move.c:232` `FieldMove_CheckFly` → `BADGE_COBBLE` |
| HM05 Defog | Fen (3) | `arm9/src/field_move.c:335` `FieldMove_CheckDefog` → `BADGE_FEN` |
| HM03 Surf | Relic (4) | `arm9/src/field_move.c:265` `FieldMove_CheckSurf` → `BADGE_RELIC` |
| HM04 Strength | Mine (5) | `arm9/src/field_move.c:303` `FieldMove_CheckStrength` → `BADGE_MINE` |
| HM08 Rock Climb | Icicle (6) | `arm9/src/field_move.c:431` `FieldMove_CheckRockClimb` → `BADGE_ICICLE` |
| HM07 Waterfall | Beacon (7) | `arm9/src/field_move.c:399` `FieldMove_CheckWaterfall` → `BADGE_BEACON` |

Badge constants: `include/constants/badge.h:4-11`. `FIELD_MOVE_RESPONSE_NEED_BADGE` returned on failure for each.

Timing consequences:
- **Surf**: HM03 is received at Celestic **before** Fantina, but `go_to` must not attempt any surf route until Relic is held. Two distinct gates: Fantina's gym unlock checks the Celestic event / HM03 acquisition ([WEB](https://bulbapedia.bulbagarden.net/wiki/Hearthome_Gym), [WEB](https://strategywiki.org/wiki/Pok%C3%A9mon_Diamond_and_Pearl/Hearthome_City)); the field move checks the Relic badge [DECOMP above]. Web walkthroughs phrase the first gate as "ability to use Surf" ([WEB](https://bulbapedia.bulbagarden.net/wiki/Celestic_Town)) — that is a simplification; trust the decomp split.
- **Defog on Route 210 north**: the northern section is always foggy, but Bulbapedia explicitly says Defog "may be used, although this is not compulsory" ([WEB](https://bulbapedia.bulbagarden.net/wiki/Sinnoh_Route_210)). Badge gate for field use is Fen [DECOMP above]. The **hard gate on Route 210 north is a Psyduck blockade**; it clears only after Cynthia gives **Secret Medicine** ([WEB Sinnoh Route 210]) — i.e. during the lake events, *after* Canalave Library. For the pre-lake Celestic trip (Stage 4), go **Eterna → Route 211 east → Celestic** instead; Route 211 connects Eterna and Celestic ([WEB Sinnoh Route 210] connecting-locations box). Existing docs' "R210 north needs Defog before Celestic" is therefore a timing trap, not a real requirement.
- **Rock Climb**: needed on Mt. Coronet summit route ([WEB](https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_18) "Preparing for the Peak": Surf, Strength, Rock Climb required, Rock Smash recommended), Route 217 approach, and Victory Road ([WEB](https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_20)). Usable only after Candice [DECOMP above].
- **Waterfall**: Route 223 to the League island and Victory Road ([WEB](https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_19), [WEB](https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_20)). Usable only after Volkner [DECOMP above].
- **Strength**: HM04 is picked up at Lost Tower in Stage 2/3, *held unusable* until Byron (Mine). Never a Byron prerequisite, so no circular lock.

---

## 3. Boss teams — DECOMP-verified

`files/poketool/trainer/trdata.json` → `trdata` array. Index → team (species/level) read directly from file; all match `GAME_INFO.md` §6.

| Index | Boss | Team |
|---|---|---|
| 246 | Roark | GEODUDE 12, ONIX 12, CRANIDOS 14 |
| 315 | Gardenia | CHERUBI 19, TURTWIG 19, ROSERADE 22 |
| 317 | Maylene | MEDITITE 27, MACHOKE 27, LUCARIO 30 |
| 316 | Wake | GYARADOS 27, QUAGSIRE 27, FLOATZEL 30 |
| 318 | Fantina | DRIFBLIM 32, GENGAR 34, MISMAGIUS 36 |
| 250 | Byron | BRONZOR 36, STEELIX 36, BASTIODON 39 |
| 319 | Candice | SNOVER 38, SNEASEL 38, MEDICHAM 40, ABOMASNOW 42 |
| 320 | Volkner | RAICHU 46, AMBIPOM 47, OCTILLERY 47, LUXRAY 49 |
| 261-264 | Aaron/Bertha/Flint/Lucian | Dustox 53… Drapion 57 / Quagsire 55… Hippowdon 59 / Rapidash 58… Infernape 61 / Mr. Mime 59… Bronzong 63 |
| 267 | Cynthia | Spiritomb 61, Roserade 60, Gastrodon 60, Lucario 63, Milotic 63, Garchomp 66 |

---

## 4. Per-stage route

Map IDs are DECOMP (`include/constants/maps.h`, exact lines). Steps are WEB where marked. "Entry/Exit" map IDs are labels, not verified warp endpoints (see §1).

### Stage 0 — Twinleaf → Oreburgh (Coal)
- **Entry:** `MAP_TWINLEAF` (411, maps.h:415).
- Steps: rival-at-home → Lake Verity briefcase, pick Chimchar → Rowan Pokédex at `MAP_SANDGEM` (418, maps.h:422) → Jubilife (3, maps.h:7) Pokétch → R203 Barry 1 → Oreburgh Gate HM06 from Hiker → `MAP_OREBURGH_MINE_B1F` (198, maps.h:202) talk to Roark → `MAP_OREBURGH_GYM` (47, maps.h:51) Roark.
- **Prereq:** mine visit is mandatory; walkthrough Part 4 covers Oreburgh Mine before the gym ([WEB](https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_4)). Exact trigger script/flag **[UNVERIFIED]**.
- **Exit:** north to R204 (`MAP_ROUTE_204_SOUTH` 345, maps.h:349).
- **HM/item:** HM06 Rock Smash (usable now, Coal). **Skip:** school, contests.

### Stage 1 — Floaroma + Valley Windworks → Eterna (Forest) — CORRECTED ORDER
- **Entry:** R204 south (345). Ravaged Path (`MAP_RAVAGED_PATH` 254, maps.h:258) uses Rock Smash → Floaroma (426, maps.h:430).
- **Ordered Windworks steps [WEB](https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_5):**
  1. R205 southwest (`MAP_ROUTE_205_SOUTH` 347, maps.h:351) → girl asks rescue → `MAP_VALLEY_WINDWORKS_EXTERIOR` (200, maps.h:204).
  2. Talk/beating the grunt at the plant door; he locks himself inside ([WEB](https://bulbapedia.bulbagarden.net/wiki/Valley_Windworks)).
  3. `MAP_FLOAROMA_MEADOW` (256, maps.h:260): beat the two grunts, take the **Works Key** ([WEB](https://bulbapedia.bulbagarden.net/wiki/Valley_Windworks)).
  4. Back to `MAP_VALLEY_WINDWORKS_INTERIOR` (201, maps.h:205): unlock door → grunts → Commander Mars (Zubat ~15, Purugly ~17 per [WEB](https://www.ludo.guide/guide/pokemon-diamond-and-pearl/valley-windworks-2); DP levels vary by source — treat levels as UNVERIFIED, team species from walkthrough only).
  5. Exit → R205 southwest **revisited** → Eterna Forest (`MAP_ETERNA_FOREST_INTERIOR` 203, maps.h:207) with Cheryl (forced double battles, heals after each) → R205 northeast (349) → Eterna City (65, maps.h:69).
- **Eterna order [WEB Part 6]:** Cynthia outside the Galactic Eterna Building gives **HM01 Cut** → Eterna Gym: find/beat 4 hidden trainers in sequence, then Gardenia → **Forest Badge, Cut usable** → *then* Galactic Eterna Building (`MAP_ETERNA_GALACTIC_BUILDING_1F` 72, maps.h:76): cut the plants, beat grunts + Jupiter (Zubat 18, Skuntank 20), rescue Rad → **Bicycle**.
- **Prereq sources:** 4-hidden-trainer gate [WEB](https://www.serebii.net/diamondpearl/gymleaders.shtml). Galactic building needs Forest Badge [WEB](https://bulbapedia.bulbagarden.net/wiki/Team_Galactic_Eterna_Building).
- **Exit:** Route 206 Cycling Road (350, maps.h:354) — **Bicycle required**.
- **HM/item:** HM01 Cut, Bicycle. **Skip:** Drifloon Friday, Old Chateau, contests, Underground.

### Stage 2 — Cycling Road → Hearthome 1st visit → Veilstone (Cobble)
- **Entry:** R206 (350) via Cycling Road gate (351) → R207 (353) → R208 (354).
- **Hearthome first visit** (`MAP_HEARTHOME` 86, maps.h:90): Contest Hall scene; Fantina outside refuses until HM03/Celestic event ([WEB](https://strategywiki.org/wiki/Pok%C3%A9mon_Diamond_and_Pearl/Hearthome_City), [WEB](https://bulbapedia.bulbagarden.net/wiki/Hearthome_Gym)). Do NOT attempt Fantina here. Barry battle is placed on this visit in `BEAT_PLAN.md` Stage 4 — exact trigger **[UNVERIFIED]** (no named flag; walkthrough pages consulted do not pin the tile).
- **R209** (356, maps.h:360): `MAP_ROUTE_209_LOST_TOWER_5F` (361, maps.h:361) → **HM04 Strength** (hold until Mine).
- Solaceon (433, maps.h:437) → R210 south (362, maps.h:366) / R215 (382, maps.h:386) → Veilstone (132, maps.h:136).
- **Maylene:** gym puzzle — beat junior trainers, slide panels to open path ([WEB](https://www.serebii.net/diamondpearl/gymleaders.shtml)); Cobble Badge, Fly usable.
- **Post-badge:** professor's assistant outside gym → Galactic Warehouse (`MAP_VEILSTONE_GALACTIC_WAREHOUSE_ENTRANCE` 143, maps.h:147) grunt fight → **HM02 Fly** ([WEB](https://archive.org/stream/NintendoPower2009PokemonDiamondPearl/%28Nintendo%20Power%202009%29%20-%20Pokemon%20Diamond%20%26%20Pearl_djvu.txt), Nintendo Power DP guide §§8-9).
- **Exit:** Route 214 (380, maps.h:384) east. **Skip:** Solaceon Ruins, Day Care, Amity Square.

### Stage 3 — Valor Lakefront → Pastoria (Fen)
- R214 → Valor Lakefront (336, maps.h:340) hotel rest scene. Note: Route 222 east to Sunyshore is **blocked until Spear Pillar** ([WEB](https://pokemon.fandom.com/wiki/Pok%C3%A9mon_Diamond/Pearl_Walkthrough_(Part_9))).
- R213 (373, maps.h:377) → Pastoria (120, maps.h:124) → Great Marsh (`MAP_GREAT_MARSH` 223, maps.h:227): talk to man for **HM05 Defog**; leave, do not enter safari balls loop.
- Wake (Fen) → Defog usable.
- **Exit:** Route 212 north (367, maps.h:371). **Skip:** Ruin Maniac Cave, safari minigame.

### Stage 4 — Celestic → Hearthome (Relic)
- **Use Eterna → Route 211 (`MAP_ROUTE_211_WEST` 365 / `MAP_ROUTE_211_EAST` 366, maps.h:369-370) → Celestic (442, maps.h:446)**. Do NOT route Stage 4 through Route 210 north: a Psyduck blockade there needs Secret Medicine from Cynthia, which is only available during the post-Canalave lake events ([WEB](https://bulbapedia.bulbagarden.net/wiki/Sinnoh_Route_210)). Fog on R210 north is optional to clear with Defog; it is not a hard gate. The alternative R212 north → Solaceon → R210 south route is fine up to the Psyduck.
- `MAP_CELESTIC_RUINS` (449, maps.h:453): Galactic grunt scene → mural/Old Charm → Cynthia's grandmother (`MAP_CELESTIC_CYNTHIA_GRANDPARENTS_HOUSE` 445, maps.h:449) gives **HM03 Surf** ([WEB](https://bulbapedia.bulbagarden.net/wiki/Celestic_Town)).
- Fly/walk back to Hearthome → Fantina gym: math doors → **Relic Badge, Surf NOW usable**. Fantina unlock also requires the first-visit Contest Hall talk [WEB Hearthome Gym above].
- **Exit:** Fly to Jubilife → R218. **Skip:** Pokémon Mansion, honey trees, contests.

### Stage 5 — Canalave (Mine)
- R218 (388, maps.h:392) — surf segment, Relic gate passes → Canalave (33, maps.h:37).
- Barry battle Canalave ([WEB](https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Diamond_and_Pearl_Versions) plot summary).
- Iron Island (`MAP_IRON_ISLAND_1F` 289, maps.h:293) with Riley — **optional** for the story; skip Riolu egg if egg/party handling is not solid.
- `MAP_CANALAVE_GYM` (35, maps.h:39): lifts + moving platforms (13 rides, not a minecart) → Byron → **Mine Badge, Strength usable**. Puzzle solver fallback: screenshot + manual steps.
- Canalave Move Deleter (`MAP_CANALAVE_MOVE_DELETER_HOUSE` 42, maps.h:46) only if an HM blocks a boss move.
- **Do NOT leave the story here yet:** after Byron, go to `MAP_CANALAVE_LIBRARY_1F` (38, maps.h:42) top floor — Rowan, Barry, Dawn; Lake Valor bomb assignment ([WEB](https://strategywiki.org/wiki/Pok%C3%A9mon_Diamond_and_Pearl/Canalave_City), [WEB](https://bulbapedia.bulbagarden.net/wiki/Canalave_Library)). This is the gate for all three lake events.

### Stage 6 — Snowpoint (Icicle)
- R216 (383, maps.h:387) → R217 (385, maps.h:389): pick up **HM08 Rock Climb** item on the snowfield (no badge needed to pick up); usable only after Icicle.
- Snowpoint (165, maps.h:169) → gym ice-slide puzzle → Candice → **Icicle Badge, Rock Climb usable**.
- **Backtrack** R216 with Rock Climb for **TM13 Ice Beam** east of Skier Andrea ([WEB](https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_16)). Corrects `DUAL_PLAY_PLAN.md` Tier 6: Ice Beam is *not* obtainable before Candice despite Rock Climb being listed in the same tier.
- **Exit:** Lake Acuity approach (Route 217 east).

### Stage 7 — Lakes → HQ → Spear Pillar — CORRECTED ORDER
- **Lake order is Valor → Verity → Acuity**, not Acuity-first. `BEAT_PLAN.md` Stage 7 line 88 and `DUAL_PLAY_PLAN.md` Tier 7 line 101 both have it wrong. [WEB](https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Diamond_and_Pearl_Versions): Rowan assigns Valor to player, Verity to Dawn, Acuity to Barry; player beats Saturn at Lake Valor, flies to Twinleaf for Lake Verity (Mars vs Dawn), then goes to Lake Acuity. Part 17 opens on the **second** Acuity visit after the bomb ([WEB](https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_17)).
  1. `MAP_LAKE_VALOR_GALACTIC` (314, maps.h:318) — Saturn battle, bombed lake.
  2. `MAP_LAKE_VERITY_GALACTIC` (312, maps.h:316) — Mars/Dawn scene.
  3. `MAP_LAKE_ACUITY_GALACTIC` (318, maps.h:322) — Jupiter beat Barry, captures Uxie; grunts that blocked the earlier Acuity Lakefront visit have moved.
- **Galactic HQ sequence [WEB Part 17]:** talk to the grunt outside HQ → he drops **Storage Key** → HQ 1F electronic door rejects it → go west to Galactic Warehouse → Storage Key opens rusted 1F door → B2F grunts, **Galactic Key** → B1F → return to HQ → warp panels → 4F office **VS Cyrus** → 4F lab **VS Saturn** → free the lake guardians. Cyrus gives a **Master Ball** after this HQ fight ([WEB Bulbapedia DP article above]); `BEAT_PLAN.md` already says verify `bag[]` before using it.
- HQ maps: `MAP_VEILSTONE_GALACTIC_HEADQUARTERS_1F` 305…`B2F` 310 (maps.h:309-314).
- **Mt. Coronet → Spear Pillar** (`MAP_MOUNT_CORONET_SPEAR_PILLAR` 220, maps.h:224): Surf + Strength + Rock Climb required, Rock Smash recommended ([WEB Part 18]). Event order at the pillar is: grunt double battle → **Mars & Jupiter multi battle with Barry** → **Cyrus** → **Dialga (D) / Palkia (P) Lv47** ([WEB Part 18](https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_18), [WEB](https://pokemondungeon.com/pokemon-diamond-and-pearl/)). **BEAT_PLAN.md line 92 has the legendary and Cyrus reversed** — see §7.
- Save on the overworld tile before the pillar; no Escape Rope mid-event.

### Stage 8 — Sunyshore (Beacon) → Victory Road → League
- **Sunyshore unlock:** Route 222 is blocked by an NPC until the Spear Pillar event resolves (power outage), so this stage cannot be pulled earlier ([WEB](https://pokemon.fandom.com/wiki/Pok%C3%A9mon_Diamond/Pearl_Walkthrough_(Part_9))).
- R222 (395, maps.h:399) → Sunyshore (150, maps.h:154). Flint blocks the gym door; talk to Volkner at the top of Vista Lighthouse (`MAP_SUNYSHORE_VISTA_LIGHTHOUSE_OBSERVATION_DECK` 164, maps.h:168) via elevator, then he returns to the gym ([WEB](https://bulbapedia.bulbagarden.net/wiki/Sunyshore_Gym), [WEB Part 19](https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_19)).
- Gym: gear/panel puzzle → Volkner → **Beacon Badge**, Waterfall usable.
- Jasmine on north beach → **HM07 Waterfall** ([WEB Part 19] items table: "after defeating the Sunyshore Gym").
- R223 (`MAP_ROUTE_223` 468, maps.h:472): Surf + Waterfall to reach the League island — "a large waterfall ensures that only the strongest Trainers reach it" ([WEB Part 20](https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_20)).
- **Victory Road is REQUIRED**, not skippable: it separates League South from League North; Surf, Strength, Rock Smash, Waterfall, and Rock Climb all required ([WEB Part 20]). Maps 244/245/246 (maps.h:248-250).
- League North → castle → **Barry final battle (Rival Battle 5)** occurs here, after Victory Road and before the League lobby/PC ([WEB Part 20] TOC § "Rival Battle 5"). Heal before entering Victory Road; there is no PC inside it.
- **Route 224 is NOT required** — the postgame section, not the League path ([WEB](https://rankedboost.com/pokemon/walkthrough/diamond-pearl/)). Remove it from the critical path.

### Stage 9 — Elite Four + Champion
- League lobby PC (`MAP_POKEMON_LEAGUE_POKECENTER_1F` 173, maps.h:177) + Mart: heal, stock, teach TM13 Ice Beam to Gastrodon, save + evidence copy. Ace Trainer guard checks all 8 badges before entry ([WEB Part 21](https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_21)).
- Aaron → Bertha → Flint → Lucian → Cynthia, no heal between. Teams DECOMP-verified in §3.
- Hall of Fame (`MAP_POKEMON_LEAGUE_HALL_OF_FAME` 187, maps.h:187) → credits → final save.

---

## 5. Compact map-transition table

IDs/names **[DECOMP]** `include/constants/maps.h` (line in parentheses). Order/adjacency **[WEB]** per §4. No warp coordinates verified.

| # | From → To (named) | Map IDs | Gate / trigger | Source |
|---|---|---|---|---|
| 1 | Twinleaf → Lake Verity → Sandgem → Jubilife | 411 → 311 → 418 → 3 | starter, Pokédex | WEB P1-P3 |
| 2 | Jubilife → Oreburgh Gate → Mine → Gym | 3 → 45/47 → 198 → 47 | HM06; talk Roark in mine | WEB P4; maps.h DECOMP |
| 3 | Oreburgh → R204 → Ravaged Path → Floaroma | 45 → 345 → 254 → 426 | Rock Smash (Coal) | WEB P5 |
| 4 | Floaroma → R205 SW → Valley Windworks ext | 426 → 347 → 200 | grunt door, Works Key | WEB P5 |
| 5 | Floaroma Meadow → Windworks int | 256 → 201 | Works Key; Mars | WEB P5 / IGN |
| 6 | R205 SW → Eterna Forest → R205 NE → Eterna | 347 → 203 → 349 → 65 | Cheryl | WEB P6 |
| 7 | Eterna → Gym → Galactic Building → R206 | 65 → 68 → 72 → 350 | Cynthia HM01; Forest; Jupiter; Bicycle | WEB P6 / Team Galactic Eterna Building |
| 8 | R206 → R207 → R208 → Hearthome | 350 → 353 → 354 → 86 | Bicycle | WEB P7-P8 |
| 9 | Hearthome → R209 → Lost Tower 5F → Solaceon | 86 → 356 → 361 → 433 | HM04 pickup | WEB P8 |
| 10 | Solaceon → R210S/R215 → Veilstone → Gym | 433 → 362/382 → 132 → 133 | Maylene puzzle | WEB P9-P10 |
| 11 | Veilstone → Galactic Warehouse → Fly | 132 → 143 | post-Maylene grunt | WEB / Nintendo Power |
| 12 | Veilstone → R214 → Valor Lakefront → R213 → Pastoria | 132 → 380 → 336 → 373 → 120 | — | WEB P12-P13 |
| 13 | Pastoria → Great Marsh → Gym | 120 → 223 → 122 | HM05 pickup; Wake | WEB P14 |
| 14 | Eterna → R211 → Celestic → ruins (preferred); R212N→R210S only reaches the Psyduck | 65 → 365/366 → 442 → 449 | R210N hard gate = Secret Medicine from Cynthia, NOT Defog; ruins grunt/mural | WEB Sinnoh_Route_210 |
| 15 | Celestic → Hearthome → Gym | 442 → 86 → 88..100 | HM03; Contest Hall talk; Relic | WEB P16 / Hearthome Gym |
| 16 | Jubilife → R218 → Canalave → Iron Island → Gym | 3 → 388 → 33 → 289 → 35 | Surf (Relic); Strength gate is post-Byron | WEB P17 |
| 17 | Canalave → Library (after Byron) | 33 → 38 | Byron first | WEB StrategyWiki |
| 18 | Canalave → R216 → R217 → Snowpoint → Gym | 33 → 383 → 385 → 165 → 167 | HM08 pickup; backtrack TM13 | WEB P16 |
| 19 | Snowpoint → Lake Valor → Lake Verity → Lake Acuity | 165 → 314 → 312 → 318 | Library event; Rock Climb/Surf | WEB P16-P17 |
| 20 | Lake Acuity → Veilstone HQ → Warehouse → HQ 4F | 318 → 305..310 → 143 | Storage Key → Galactic Key → Cyrus/Saturn | WEB P17 |
| 21 | HQ → Mt. Coronet → Spear Pillar | 305 → 207..219 → 220 | Surf+Strength+Rock Climb; Mars/Jupiter/Cyrus/legend | WEB P18 |
| 22 | Spear Pillar → R222 → Sunyshore → Lighthouse → Gym | 220 → 395 → 150 → 164 → 154..156 | Spear Pillar clears blockade; talk Volkner; Beacon | WEB P19 |
| 23 | Sunyshore → R223 → League South | 150 → 468 → 172 | Surf + Waterfall | WEB P19-P20 |
| 24 | League South → Victory Road → League North → castle | 172 → 244/245/246 → 176 → 175 | Surf, Strength, Rock Smash, Waterfall, Rock Climb | WEB P20 |
| 25 | Castle → Barry 5 → League lobby PC → E4 → HoF | 175 → 173 → 177..185 → 187 | 8 badges; no heal in E4 | WEB P20-P21 |

---

## 6. Version differences

- Spear Pillar: **Dialga** in Diamond, **Palkia** in Pearl, Lv 47 ([WEB Part 18]; decomp trainer ID for the story legendary not verified — script data binary).
- Shellos/Gastrodon form differs by version; stats identical. Do not swap team slots on form.
- Everything else in this route is shared between the two ROMs. Use Diamond/Pearl gym order only (Fantina is the 5th gym in Diamond/Pearl — [WEB](https://bulbapedia.bulbagarden.net/wiki/Hearthome_Gym)).

---

## 7. Exact shared-doc corrections for the lead

Apply these to the lead-owned docs. Quotes are the current lines.

1. **`BEAT_PLAN.md` Stage 2 header line 43** — current: `## Stage 2 — Valley Windworks → Floaroma → Route 209/210 → Veilstone (badge 3)`. Corrected: `## Stage 2 — Cycling Road → Hearthome (1st visit) → Route 209/210 → Veilstone (badge 3)`; move Valley Windworks + Floaroma Meadow + Mars into Stage 1 before Eterna Forest. Source: Bulbapedia walkthrough Parts 5/6.
2. **`BEAT_PLAN.md` Stage 2 line 45** — current: `- [ ] Cycling Road Route 206: optional shortcut, skip if reader route via 205 store. Windworks: Galactic event (skip Drifloon).` Corrected: delete the Windworks clause; Cycling Road is **not** optional — it needs the Bicycle from the Galactic Eterna Building (post-Gardenia). Windworks now in Stage 1.
3. **`BEAT_PLAN.md` Stage 1 line 38** — current: `- [ ] Eterna City: PC heal/save. Cynthia by Galactic Eterna Building → **HM01 Cut** (teach Bibarel).` Corrected: add *"Cut usable only after Forest Badge; Galactic Eterna Building (Jupiter → Bicycle) comes AFTER Gardenia, not before."*
4. **`BEAT_PLAN.md` Stage 1 line 37** — current starts `- [ ] Route 204 north → Eterna Forest...` Corrected: insert before it the Windworks chain: `R204/Ravaged Path → Floaroma → R205 SW → Windworks door grunt → Floaroma Meadow Works Key → Windworks unlock → Mars → R205 SW revisit → Eterna Forest`.
5. **`BEAT_PLAN.md` Stage 7 line 88** — current: `- [ ] Lake Acuity (Route 217 east, Rock Climb wall segment): Galactic grunts, Cyrus scene at lake...` Corrected: `- [ ] Lake Acuity is THIRD, after Lake Valor (Saturn) and Lake Verity (Mars/Dawn); do not start here.` Then add Steps for Valor → Verity → Acuity → HQ key chain.
6. **`BEAT_PLAN.md` Stage 7 line 89** — current: `...Jupiter battle (skunktank), free scientists, Saturn battle, **Galactic Key** items.` Corrected: Storage Key from grunt outside HQ → HQ 1F door refuses → **Warehouse B2F** grunts → Galactic Key → back to HQ → warp panels → Cyrus (4F office) → Saturn (4F lab) → free guardians; Master Ball from Cyrus. Jupiter is at Lake Acuity, not HQ.
7. **`BEAT_PLAN.md` Stage 7 lines 90-91** — current: `- [ ] Lake Valor revisited... Lake Verity...` after HQ. Corrected: move both **before** Lake Acuity/HQ; add Canalave Library event (after Byron, Stage 5) as their trigger.
8. **`BEAT_PLAN.md` Stage 7 line 92** — current: `...**Dialga Lv47 (Diamond) / Palkia Lv47 (Pearl)**. Save immediately before encounter...` and line 93 `Cyrus battle immediately after legendary resolves.` Corrected: at Spear Pillar order is **Mars & Jupiter multi battle (with Barry) → Cyrus → THEN Dialga/Palkia Lv47**. Save before the Mars/Jupiter fight. Cyrus is not after the legendary.
9. **`BEAT_PLAN.md` Stage 8 line 101** — current: `- [ ] Route 223 surf → Route 224 → Waterfall climb → Pokémon League reception...` Corrected: `- [ ] Route 223 Surf + Waterfall → League South → Victory Road (Surf/Strength/Rock Smash/Waterfall/Rock Climb, all required) → League North → castle → Barry final → League PC.` **Route 224 removed** — postgame only.
10. **`BEAT_PLAN.md` Stage 8 line 101 (Barry)** — current: `**Barry final battle** at entrance (Lv ~55 team, heal full **before** trigger tile).` Corrected: Barry final is at the **League castle after Victory Road**, before the League lobby PC; heal before entering Victory Road (no PC inside), then heal again at League PC before E4.
11. **`BEAT_PLAN.md` Stage 5 line 77-78 area** — add after Byron: Canalave Library top-floor event (Rowan/Barry/Dawn, Lake Valor bomb). It is the trigger for all lake events and is currently missing entirely.
12. **`BEAT_PLAN.md` Stage 6 line 82 and Stage 6 heading** — add backtrack after Candice for TM13 Ice Beam on Route 216 (needs Rock Climb, so cannot be picked up on the pre-Candice pass).
13. **`DUAL_PLAY_PLAN.md` Tier 1 line 95** — current: `Route 204 → Floaroma Meadow/Valley Windworks (Mars) → Route 205 → Eterna Forest (Cheryl) → Eterna (Cynthia HM01; Galactic Eterna building [verify]) → **Gardenia**`. Verdict: first half **correct**, second half wrong. Corrected: `...Eterna (Cynthia HM01 → **Gardenia** → THEN Galactic Eterna Building/Jupiter/Bicycle)`. Move the Galactic Building/Bicycle to Tier 2.
14. **`DUAL_PLAY_PLAN.md` Tier 2 line 96** — current: `Cycling Road/Route 206–208 [verify route] → Hearthome (Fantina away)...`. Corrected: `Galactic Eterna Building + Bicycle (post-Gardenia) → Cycling Road/Route 206–208 → Hearthome 1st visit (talk Fantina at Contest Hall; she refuses)...` — Wheel gate resolved.
15. **`DUAL_PLAY_PLAN.md` Tier 6 line 100** — current: `Route 216 → Route 217 (HM08 Rock Climb item; **TM13 Ice Beam** on Route 216 once Rock Climb is usable) → Snowpoint → **Candice**...`. Corrected: pick up HM08 item on R217 pre-badge; **TM13 Ice Beam only on the backtrack AFTER Candice** (Rock Climb gate).
16. **`DUAL_PLAY_PLAN.md` Tier 7 line 101** — current: `Lake Acuity → Galactic HQ (Veilstone; full sequence [verify order]) → Lakes Valor/Verity [verify order] → ... Spear Pillar: Dialga/Palkia then Cyrus`. Corrected: `Canalave Library (after Byron) → Lake Valor (Saturn) → Lake Verity (Mars/Dawn) → Lake Acuity (Jupiter) → HQ key chain (Storage Key → Warehouse/Galactic Key → Cyrus → Saturn) → Spear Pillar (Mars & Jupiter w/ Barry → Cyrus → Dialga/Palkia Lv47)`.
17. **`DUAL_PLAY_PLAN.md` Tier 8 line 102** — current: `Route 223 Surf + Waterfall → Victory Road (...; heal at League PC) → stock ... Ultra Balls; Barry final fight before the League; ...`. Corrected: `Route 223 Surf + Waterfall → Victory Road → Barry final at League castle → League PC heal/stock → E4`. Remove any Route 224 implication; keep Ultra Balls but check `bag[]` for the HQ Master Ball first.
18. **`GAME_INFO.md` line 70** — current: `HM07 Waterfall — Jasmine gift, Sunyshore beach (after Volkner; usable immediately, needed for Victory Road approach Route 224).` Corrected: `...needed for Route 223 → League island and Victory Road; Route 224 is postgame and NOT on the League path.`
19. **`BEAT_PLAN.md` Stage 4 line 64** — current: `- [ ] Route 212 north: Pokemon Mansion side beat only if go_to routes past; Route 210 north (fog — Defog field move if reader requires).` Corrected: `- [ ] Fly/walk to Eterna → Route 211 east → Celestic. Do not route through R210 north: Psyduck blockade needs Secret Medicine from Cynthia (post-Canalave) and fog is only optional; Defog is not the gate.` Same fix for **`DUAL_PLAY_PLAN.md` Tier 4 line 98** (`Route 212 → ... → Route 210 north (Defog) → Celestic ruins/mural`) → `Eterna → Route 211 east → Celestic ruins/mural`. Source [WEB](https://bulbapedia.bulbagarden.net/wiki/Sinnoh_Route_210).
20. **`BEAT_PLAN.md` line 117** — current: `Fog blocks route = Defog not taught/reachable: go Great Marsh man (Stage 3) before Route 210 north segments.` Corrected: fog is cosmetic; the R210 north blocker is Secret Medicine from Cynthia. Keep Defog for visibility, but do not treat it as the gate.

---

## 8. Remaining UNVERIFIED

- Exact warp coords, script indices, event flag/variable numbers: binary NARCs; no decompiler in `tools/pokediamond/`. Tried raw `.bin` read, `file`, `strings`, `flags.h`/`vars.h` (no named story flags).
- Roark's "talk in mine first" exact trigger: web walkthrough Part 4 only.
- Barry battle at Hearthome exact tile/trigger: sources disagree on visit.
- Commander Mars' exact DP levels at Windworks (Ludo says Zubat 15/Purugly 17; IGN says Zubat 14/Purugly 16) — species consistent, levels conflicting. Do not encode levels from web.
- Iron Island story necessity: treated optional; no source found that makes it a Byron prerequisite.
- Byron/Canalave Gym lift + moving-platform puzzle internals: screenshot fallback per existing plan (PUZZLES.md §3.6).
- Dialga/Palkia story-battle trainer record: binary script data; Lv47 from web only.

Skipped: emulator execution and any ROM/save inspection (B5 mandate). Risk: web walkthrough facts remain web-sourced; the lead must decide whether to wire them into the driver as hard gates.
