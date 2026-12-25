# B3 — Team verification (Pokémon Diamond/Pearl dual play)

Scope: verify the planned team against the local decomp at `tools/pokediamond/` and, where the decomp
has no clean data, against named web sources. Every factual claim below carries a source and a
source type (`decomp` = exact JSON file + index/field, or decomp header; `web` = URL). No emu/ROM
execution was performed by this subagent.

## Source map (what was parsed)

| Source | Type | Used for |
|---|---|---|
| `files/poketool/personal/personal.json` → `baseStats[i]` (Diamond) and `files/poketool/personal_pearl/personal.json` → `baseStats[i]` (Pearl) | decomp | stats, types, growthRate, abilities, `tms[]`, `hms[]` |
| `files/poketool/personal/wotbl.json` → `wotbl[i].moves[]` | decomp | exact level-up moves AND levels |
| `files/poketool/personal/evo.json` → `evos[i]` | decomp | evolution method + level/item |
| `files/poketool/personal/growtbl.json` → `growtbl[n].table[level]` | decomp | cumulative XP thresholds |
| `files/poketool/waza/waza_tbl.json` → `waza_tbl[i]` | decomp | move power/type/category/PP |
| `files/poketool/trainer/trdata.json` → `trdata[i].party[].level` | decomp | boss ace levels |
| `include/constants/items.h:690-791` (`TM_*` / `HM_*` defines) | decomp | TM number ↔ move, HM number ↔ move |
| `files/poketool/personal/personal.json.txt:53-54` (JSON template) | decomp | confirms `hms[]` holds HM numbers 1..8 |
| Serebii DP Pokédex #399/#400, Bulbapedia route pages, Smogon DP TM guide, Pokémon Database TM013 | web | wild locations, TM13 acquisition, Earth Power availability |

Note: `wotbl.json` (level-up learnsets) and `evo.json` exist only under `personal/` (Diamond). Gen IV
learnsets/evolutions are version-independent for these species; the **only** D/P data that differs is
in `personal.json` vs `personal_pearl/personal.json`, and all 22 team-related species compare with
**zero differences** in stats, types, growthRate, abilities, `tms[]`, `hms[]` (see Version differences).

## 1. Verified team (acquisition + evolution; both versions)

All evolutions below are `decomp`: `evo.json → evos[<index>]`. Base stats/types/abilities:
`personal.json → baseStats[<index>]` (Diamond; Pearl identical).

| Slot | Line (species index) | Evolution (decomp) | Type / growthRate / ability | Base stats (HP/Atk/Def/Spd/SpA/SpD) |
|---|---|---|---|---|
| 1 | Chimchar (390) → Monferno (391) → **Infernape (392)** | Lv14 → Lv36 (`evos[390]`, `evos[391]`) | Fire/Fighting; MEDIUM_SLOW; Blaze | 76/104/71/108/104/71 |
| 2 | Starly (396) → Staravia (397) → **Staraptor (398)** | Lv14 → Lv34 (`evos[396]`, `evos[397]`) | Normal/Flying; MEDIUM_SLOW; Intimidate (Staravia/Staraptor) | 85/120/70/100/50/50 |
| 3 | Shinx (403) → Luxio (404) → **Luxray (405)** | Lv15 → Lv30 (`evos[403]`, `evos[404]`) | Electric; MEDIUM_SLOW; Rivalry / Intimidate | 80/120/79/70/95/79 |
| 4 | Shellos (422) → **Gastrodon (423)** | Lv30 (`evos[422]`) | Water/Ground; MEDIUM_FAST; Sticky Hold / Storm Drain | 111/83/68/39/92/82 |
| 5 | Budew (406) → Roselia (315) → **Roserade (407)** | `EVO_FRIENDSHIP_DAY` → `EVO_STONE` item `ITEM_SHINY_STONE` (`evos[406]`, `evos[315]`) | Grass/Poison; MEDIUM_SLOW; Natural Cure / Poison Point | 60/70/55/90/125/105 |
| 6 | Bronzor (436) → **Bronzong (437)** | Lv33 (`evos[436]`) | Steel/Psychic; MEDIUM_FAST; Levitate / Heatproof | 67/89/116/33/79/116 |
| HM | Bidoof (399) → **Bibarel (400)** | Lv15 (`evos[399]`) | Normal/Water; MEDIUM_FAST; Simple / Unaware | 79/85/60/71/55/60 |
| Flex | Buizel (418) → Floatzel (419); Ponyta (77) → Rapidash (78) | Lv26; Lv40 (`evos[418]`, `evos[77]`) | Water; Fire. MEDIUM_FAST | Floatzel 85/105/55/115/85/50; Rapidash 65/100/70/105/80/80 |

Wild acquisition routes (all **web**, not in clean decomp JSON — `pms.narc` is binary and was not parsed):

- Starly: Route 201 (Lv2-3), 202 (Lv2-4), 203 (Lv4-6) — https://bulbapedia.bulbagarden.net/wiki/Sinnoh_Route_201 , https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_2
- Bidoof: Route 201/202 (Lv2-4), 203, 204, 205, 208, 211, Lake Verity — https://bulbapedia.bulbagarden.net/wiki/Sinnoh_Route_201 , https://www.serebii.net/pokedex-dp/399.shtml
- Shinx: Route 203 (Lv4-5), also 202/204 — https://bulbapedia.bulbagarden.net/wiki/Sinnoh_Route_203
- Budew: Route 204 both sides (Lv4-5 south / Lv6-7 north), also 205 north — https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_5
- Shellos: Route 205 (south segment Lv8-10) — **West Sea in both versions** — https://bulbapedia.bulbagarden.net/wiki/Sinnoh_Route_205
- Bronzor: **both Diamond and Pearl** — Route 206 (Lv15, 10%), Wayward Cave 1F/B1F (Lv14-17, 40%), Mt. Coronet 2F/3F (Lv36), Turnback Cave — https://www.serebii.net/pokedex-dp/location/436.shtml , https://bulbapedia.bulbagarden.net/wiki/Bronzor_(Pok%C3%A9mon) . **Not Route 209/210** (see corrections).

## 2. Version differences (Diamond vs Pearl)

- All 22 team/flex species: `personal.json → baseStats[i]` vs `personal_pearl/personal.json → baseStats[i]`
  compared on `hp,atk,def,speed,spatk,spdef,types,growthRate,abilities,tms,hms` → **no field differs**
  (`decomp`). Stats, type, growth curve, TM/HM compatibility, and abilities are identical in both versions.
- No team species is version-exclusive (`web`, same location table above). The only version-exclusive
  in the plan is the story legendary: Dialga (Diamond) / Palkia (Pearl), Lv47 at Spear Pillar.
- **Shellos/Gastrodon form**: two forms, appearance only — same stats/abilities/learnset
  (`personal.json → baseStats[422]/[423]` has a single entry per species; `web`:
  https://bulbapedia.bulbagarden.net/wiki/Shellos_(Pok%C3%A9mon) "two forms differ in appearance only").
  Distributions (`web`, altissimo1 location table): West Sea — D: Routes 205/218/221, Valley Windworks,
  Fuego Ironworks; P: Route 205 southern half, Valley Windworks. East Sea — D: Routes 213/224;
  P: Routes 212 southern half, 213. Practical: the Route 205 catch is West Sea in **both** versions.
- Evolution methods (`decomp`): Budew→Roselia is `EVO_FRIENDSHIP_DAY` (friendship + daytime, no item),
  Roselia→Roserade is Shiny Stone, Bronzor→Bronzong Lv33. These are version-independent.

## 3. Move availability — exact levels and TM numbers

### 3a. Level-up moves (`wotbl.json → wotbl[i].moves[]`, decomp, exact level)

| Move | Pokémon | Level | Citation |
|---|---|---|---|
| Flame Wheel | Chimchar / Monferno / Infernape | 17 / 19 / 21 | `wotbl[390]/[391]/[392]` |
| Mach Punch | Monferno / Infernape | 14 / 14 | `wotbl[391]/[392]` |
| Close Combat | **Monferno 36 / Infernape 41** | — | `wotbl[391]/[392]` |
| Flare Blitz | Monferno 49 / Infernape 57; Ponyta 48 / Rapidash 58 | — | `wotbl[391]/[392]/[77]/[78]` |
| Brave Bird | Starly 37 / Staravia 43 / **Staraptor 49** | — | `wotbl[396]/[397]/[398]` |
| Aerial Ace | Starly 25 / Staraptor 28 | — | `wotbl[396]/[398]` |
| Close Combat (Staraptor) | **Staraptor 34** | — | `wotbl[398]` |
| Bite | Shinx 13 / Luxray 13 | — | `wotbl[403]/[405]` |
| Spark | Shinx 17 / Luxray 18 | — | `wotbl[403]/[405]` |
| Crunch | Shinx 29 / Luxray 35 | — | `wotbl[403]/[405]` |
| Discharge | Shinx 41 / Luxray 56 | — | `wotbl[403]/[405]` |
| Muddy Water | Shellos 37 / **Gastrodon 41** | — | `wotbl[422]/[423]` |
| Recover | Gastrodon 54 | — | `wotbl[423]` |
| **Earth Power** | **NOT IN GASTRODON'S LEARNSET AT ANY LEVEL** | — | `wotbl[423].moves[]` (absent) |
| Extrasensory | Bronzor 19 / Bronzong 19 | — | `wotbl[436]/[437]` |
| Gyro Ball | Bronzor 35 / Bronzong 38 | — | `wotbl[436]/[437]` |
| Hypnosis | Bronzor 7 / Bronzong 1, 7 | — | `wotbl[436]/[437]` |
| Grass Knot | **not a level-up move for any team member** — TM86 only | — | `wotbl` team entries |

Move stats (`waza_tbl.json → waza_tbl[i]`): Bite idx44 Dark/phys/60; Crunch idx242 Dark/phys/80;
Close Combat idx370 Fighting/phys/120; Flare Blitz idx394 Fire/phys/120; Brave Bird idx413
Flying/phys/120; Earth Power idx414 Ground/spec/90; Extrasensory idx326 Psychic/spec/80;
Gyro Ball idx360 Steel/phys (variable); Grass Knot idx447 Grass/spec (variable); Ice Beam idx58
Ice/spec/95; Surf idx57 Water/spec/95; Waterfall idx127 Water/phys/80; Fly idx19 Flying/phys/90;
Strength idx70 Normal/phys/80; Cut idx15 Normal/phys/50; Rock Smash idx249 Fighting/phys/40;
Rock Climb idx431 Normal/phys/90; Defog idx432 Flying/status.

### 3b. TM compatibility (personal.json → baseStats[i].tms[]; numbers from items.h)

Requested moves that exist as TMs in Gen IV:

| TM | Move | Can learn (team) | Cannot learn (team) |
|---|---|---|---|
| TM13 | Ice Beam | Gastrodon (423), Bibarel (400), Bidoof (399) | Infernape, Staraptor, Luxray, Roserade, Bronzong |
| TM26 | Earthquake | Infernape (392), Gastrodon (423), Bronzong (437) | Staraptor, Luxray, Roserade, Bibarel |
| TM36 | Sludge Bomb | Gastrodon, Roserade (315/407) | Infernape, Staraptor, Luxray, Bronzong, Bibarel |
| TM53 | Energy Ball | Roserade line (406/315/407) | all other team members |
| TM74 | Gyro Ball | Bronzor/Bronzong (436/437) | all other team members |
| TM86 | Grass Knot | Infernape (392), Roserade line (406/315/407), Bronzong (437), Bibarel (400) | Staraptor, Luxray, Gastrodon |
| TM19 | Giga Drain | Roserade line only | others |

Requested moves that are **NOT TMs in Gen IV** (so level-up or tutor only):
**Flare Blitz, Close Combat, Brave Bird, Bite, Crunch, Earth Power, Extrasensory, Spark, Discharge,
Muddy Water** (TM roster `include/constants/items.h:690-791`, full list confirms). Practical notes:

- Luxray's only electric TM options are TM24 Thunderbolt / TM25 Thunder / TM57 Charge Beam
  (`tms[405]` contains 24,25,57); Spark/Discharge are level-up (Lv18/Lv56).
- Staraptor's only flying TM is TM40 Aerial Ace (`tms[398]` contains 40); Brave Bird is Lv49.
- Infernape's fire TMs: TM35 Flamethrower, TM38 Fire Blast, TM50 Overheat (`tms[392]`); Flare Blitz is Lv57.
- Earth Power status: **not learned by Gastrodon in Diamond or Pearl** — absent from `wotbl[423]` and
  absent from the DP TM roster. `web` confirm: https://rankedboost.com/pokemon/gastrodon/ ("DP — Not
  learned in Diamond & Pearl"), https://www.smogon.com/ingame/guides/dpp_movetutorlist
  (Earth Power is not available in Diamond/Pearl). Replacement ground STAB:
  Earthquake TM26 (`tms[423]` includes 26) or Muddy Water Lv41.

## 4. HM compatibility (`personal.json → baseStats[i].hms[]`; mapping confirmed by template `personal.json.txt:53-54`)

HM numbers: 1=Cut, 2=Fly, 3=Surf, 4=Strength, 5=Defog, 6=Rock Smash, 7=Waterfall, 8=Rock Climb
(`include/constants/items.h:783-791` + template `add(i,1)..add(i,8)`).

| Member | `hms[]` (decomp) | Can carry |
|---|---|---|
| Infernape | `[1,4,6,8]` | Cut, Strength, Rock Smash, Rock Climb |
| Staraptor | `[2,5]` | **Fly, Defog** (cannot Surf/Strength/Cut/Waterfall/Rock Smash/Rock Climb) |
| Luxray | `[4]` | Strength only |
| Gastrodon | `[3,4,6,7]` | Surf, Strength, Rock Smash, Waterfall |
| Roserade | `[1]` | Cut only |
| Bronzong | `[4,6]` | Strength, Rock Smash (Bronzor `[ ]` = none) |
| Bidoof | `[1,6]` | Cut, Rock Smash **only** |
| Bibarel | `[1,3,4,6,7,8]` | Cut, Surf, Strength, Rock Smash, Waterfall, Rock Climb (**no Defog**) |
| Floatzel | `[3,4,6,7]` | Surf, Strength, Rock Smash, Waterfall |
| Rapidash | `[4]` | Strength only |

`web` cross-check: Serebii DP #399 Bidoof TM/HM list = HM01 Cut + HM06 Rock Smash only
(https://www.serebii.net/pokedex-dp/399.shtml); #400 Bibarel = HM01/03/04/06/07/08, no HM05
(https://www.serebii.net/pokedex-dp/400.shtml). Matches decomp exactly.

**HM routing forced by compatibility:** Fly → Staraptor (only carrier). Defog → Staraptor (only carrier;
Bibarel cannot). Surf/Waterfall → Gastrodon or Bibarel. Rock Climb → Bibarel or Infernape.
Cut → Bibarel/Infernape/Roserade. Strength → many. Rock Smash → many.

**4-move slot conflicts (flag for lead):**
- Staraptor must hold Fly + Defog + Brave Bird + Close Combat = 4 slots full; Aerial Ace/Return/
  Roost cannot also be carried. Drop Defog after Route 210 north via Move Deleter (Canalave) if
  Aerial Ace needed.
- Gastrodon: Surf + Waterfall + Ice Beam + (Muddy Water or Earthquake) = 4 slots full; no room for
  Recover/Strength/Rock Smash. Keep Strength/Rock Smash off Gastrodon.
- Bibarel can hold only 4 of its 6 usable HMs at once; re-teach via Move Deleter or use two helpers
  (Bidoof for early Cut+Rock Smash, Bibarel for Surf/Strength/Waterfall/Rock Climb).
- Infernape: Flare Blitz + Close Combat + Mach Punch = 3; only one of Cut/Strength/Rock Smash/
  Rock Climb fits, and single-use TMs (Flamethrower/Fire Blast/Earthquake/Grass Knot/etc.) compete.

## 5. Level curve and boss-target sufficiency

Growth rates (`personal.json → baseStats[i].growthRate`; curves `growtbl.json → growtbl[n].table[]`):
Infernape/Staraptor/Luxray/Roserade/Budew line = MEDIUM_SLOW (`growtbl[3]`);
Gastrodon/Bronzong/Bibarel/flex = MEDIUM_FAST (`growtbl[0]`). MEDIUM_SLOW is the *cheaper* curve here
(Lv60: 211,060 XP vs MEDIUM_FAST 216,000), so no species is an XP trap.

Boss aces (`trdata.json`, verified): Roark 14 (idx246), Gardenia 22 (315), Maylene 30 (317),
Wake 30 (316), Fantina 36 (318), Byron 39 (250), Candice 42 (319), Volkner 49 (320),
Aaron 57 (261), Bertha 59 (262), Flint 61 (263), Lucian 63 (264), Cynthia 66 (267).

| Target in GAME_INFO §5 | Boss ace | Verdict |
|---|---|---|
| Roark 13 | 14 | 1 under ace; OK with type advantage + Potions, fragile otherwise → prefer 14 |
| Gardenia 21 | 22 | 1 under → prefer 22 |
| Maylene 29 | 30 | 1 under → prefer 30 |
| Wake 30 | 30 | equal — sufficient |
| Fantina 36 | 36 | equal — sufficient (Ghost matchups want Hyper Potions regardless) |
| Byron 39 | 39 | equal — sufficient |
| Candice 42 | 42 | equal — sufficient |
| Volkner 49 | 49 | equal — sufficient |
| E4/Cynthia 60 | E4 aces 57-63, Cynthia 63/66 | under Flint 61, Lucian 63, Cynthia's Lucario/Milotic 63 and Garchomp 66 → raise E4 entry to 61-63 for neutral matchups |
| Garchomp 66 "answered by Ice Beam 4×, not a level race" | 66 | tactic valid (Ice vs Dragon/Ground = 4×, `waza_tbl[58]` Ice type); needs Gastrodon alive through 6-level gap — Full Restore before swap |

XP thresholds for reference (`growtbl[0]` MEDIUM_FAST / `growtbl[3]` MEDIUM_SLOW): Lv30 27,000 /
21,760; Lv39 59,319 / 52,127; Lv49 117,649 / 109,923; Lv60 216,000 / 211,060; Lv66 287,496 /
286,115. The plan's "route trainers once + Vs. Seeker loops" can supply this; no growth-rate blocker.

## 6. UNVERIFIED / not provable from decomp

- Wild encounter locations/levels — `pms.narc` (encounter data) is binary and was not parsed; all
  route claims in §1 are **web**-sourced (URLs given). Not decomp-verified.
- TM13 acquisition (Route 216 northeast / Veilstone Game Corner) — item-placement scripts are binary
  NARC scripts; `ITEM_TM13` appears in `arm9/src/scrcmd_prizes.c` (Game Corner) but overworld placement
  not parsable from clean files. **web**: https://pokemondb.net/item/tm013 ,
  https://www.smogon.com/ingame/guides/dp-tms . Note web conflict on Game Corner price: 10,000 coins
  (Pokémon Database / Neoseeker) vs 6,000 (Smogon) — **DECOMP resolves this: `scrcmd_prizes.c:23` lists `ITEM_TM13, 10000`**. Treat decomp as authoritative.
- Shellos form encounter rates/colors per route-half — **web** only (Bulbapedia/altissimo1); decomp has
  one species entry.
- Exact trainer-rebattle (Vs. Seeker) XP yield per route — not derived; the grind plan is qualitative only.

## 7. Exact corrections for shared docs (lead to apply)

### GAME_INFO.md §5 — quote current → corrected

1. `Flare Wheel→Flare Blitz (Lv57), Close Combat (Lv36), Mach Punch early.`
   → `Flame Wheel (Lv21) → Flare Blitz (Lv57), Close Combat (Lv41 as Infernape / Lv36 as Monferno), Mach Punch (Lv14).`
   Sources: `wotbl[392]`, `wotbl[391]`. ("Flare Wheel" typo; Close Combat level wrong for final form.)

2. `Brave Bird (Lv49), Close Combat (Lv53), Intimidate.`
   → `Brave Bird (Lv49), Close Combat (Lv34), Intimidate; Fly + Defog are its only HMs.`
   Source: `wotbl[398]`, `personal.json baseStats[398].hms=[2,5]`.

3. `Earth Power (Lv39) for Byron/Volkner immunity, Muddy Water, Ice Beam TM13 for Cynthia Garchomp (4×).`
   → `Earthquake (TM26) or Muddy Water (Lv41) for Byron/Volkner; Ice Beam (TM13) for Cynthia Garchomp (4×). Earth Power is unavailable in Diamond/Pearl.`
   Sources: `wotbl[423]` (no Earth Power), `tms[423]` (26 present), `waza_tbl[58]/[414]`, Smogon tutor list.

4. `Rock Smash + Cut + Strength + Defog early so main team keeps move slots.`
   → `Bidoof: Cut + Rock Smash only (hms=[1,6]); after Lv15 Bibarel adds Surf/Strength/Waterfall/Rock Climb (hms=[1,3,4,6,7,8]) but CANNOT learn Defog. Defog must go to Staraptor (hms=[2,5]).`
   Sources: `personal.json baseStats[399]/[400]/[398].hms`, Serebii #399/#400.

5. `Bronzor Route 209/210 (morning/day) → Lv33`
   → `Bronzor Route 206 (both versions) / Wayward Cave / Mt. Coronet / Turnback Cave → Lv33.`
   Source: web (Serebii #436 location, Bulbapedia Bronzor). Decomp confirms the Lv33 evolution (`evos[436]`).

6. `Shellos Route 205 (form differs by version half, same stats)`
   → `Shellos Route 205 (West Sea in BOTH versions; East Sea is Routes 213/224 in Diamond, 212S/213 in Pearl; forms are cosmetic only, same stats).`
   Source: web (Bulbapedia Route 205, altissimo1), `personal.json baseStats[422]/[423]`.

7. `E4/Cynthia 60 (Garchomp 66 answered by Ice Beam 4×, not level race)`
   → `E4 entry 61-63 (Flint ace 61, Lucian ace 63), Cynthia 60+ with Full Restore before Garchomp; Garchomp 66 answered by Ice Beam 4×.`
   Sources: `trdata[263]/[264]/[267]`, `wotbl`, `waza_tbl[58]`.

### DUAL_PLAY_PLAN.md §3 (same errors, shorter form)

- `Close Combat; hits Gardenia...` (Infernape row) — add Lv41 (Infernape) / Lv36 (Monferno).
- `Wing Attack → Aerial Ace/Brave Bird, Close Combat` (Staraptor row) — Close Combat Lv34; note
  Fly+Defog+Brave Bird+Close Combat fills all four move slots.
- `Earth Power/Muddy Water` (Gastrodon row) → `Earthquake (TM26)/Muddy Water (Lv41); Earth Power not in D/P`.
- `Budew, Route 204 (day) / Roselia Route 212` — fine (friendship+day confirmed in `evo.json`).
- TM13 correction already present in that doc is correct (Route 216 / Game Corner); keep it.

Skipped/not checked: raw `pms.narc` encounter parsing, ROM execution, and the D/P Game Corner coin
price conflict. Risk: wild-route and TM13-location claims rest on web sources, not on the local decomp.
