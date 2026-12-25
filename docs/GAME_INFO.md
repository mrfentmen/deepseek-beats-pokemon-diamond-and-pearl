# Pokémon Diamond / Pearl — Game Info for Agent

Companion: `BEAT_PLAN.md` (stage checklist). ROM identity, reader contract, mechanics, boss teams.
Sources bottom. Boss levels taken from local decomp `tools/pokediamond/files/poketool/trainer/trdata.json`, cross-checked web guides.

## 1. ROMs on disk

| File | Title | Game code | Size |
|---|---|---|---|
| `rom/Pokemon - Diamond Version (USA) (Rev 5).nds` | POKEMON D | `ADAE` | 64 MiB |
| `rom/Pokemon - Pearl Version (USA) (Rev 5).nds` | POKEMON P | `APAE` | 64 MiB |

- Plain USA Rev 5, no NDSi features. DeSmuME libretro core runs them.
- One playthrough = one ROM. Route/team below uses only Pokémon available in **both** versions, except Spear Pillar legendary (Dialga in Diamond, Palkia in Pearl, Lv 47).
- Diamond/Pearl (USA Rev 5) content only — do not mix in teams, levels or routes from other versions (some leaders' teams differ across versions).

## 2. Reader contract expected from RAM builder

Mirror the typed harness (`get_state` / `act` / `lookup` / `screenshot`); the shared layer already exists in harness src (`Gen4Memory`, `Gen4Pokemon`, `Gen4SaveData`, `Gen4NamingKeyboard`). DP-specific work is addresses + save layout + screens DP owns.

`get_state` must give, or agent loop breaks:

- `screen.kind`: at minimum `overworld`, `dialogue:*`, `press_to_continue`, `yes_no`, `battle_command`, `move_select`, `party:battle_replace_fainted`, `party:battle_switch`, `move_learn`, intro/title/naming kinds.
- `team[]`: name, level, HP `cur/max`, types, moves (name + PP; power if reader has move data). Type-scored `auto_battle` needs **battler** moves as `move:<id> Name (Type, category, power N, ...) pp/max`; team-move strings `Name pp/max` are not enough. Missing type/power → fail-closed (`tools/dp_bot.py:261-296,444-447`).
- `battle.battlers[]` with `position` (`ally_left`/`foe_left`...), HP, types, moves.
- `bag[]` item ids+counts (`item:17`-style ids), `money`.
- `badges` count/list (8 names below).
- `position`: map name/id, `x`, `y`, `facing`. Map names from ROM text so `go_to` targets can be named places.
- `actions`: currently valid targets (people/items/signs/warps) with ids — agent discovers targets from this, never guesses coordinates blind.
- Field-move availability per badge (below), so `go_to` only attempts Cut/Surf/Fly/etc. when badge gate passes.

`act` must support typed actions used by driver: `go_to{x,y | target}`, `interact{target}`, `attack{move}`, `choose{entry}`, `advance_dialogue`, `use_item`, `set_options{text_speed,battle_scene,battle_style}`, `save_game` (overworld only).

DP reader notes — flag to builder:

- **X menu = Pokétch apps + Bag/Pokémon/Save.** No radio or phone actions.
- **No following Pokémon, no touch-button battle UI dependency.** Typed attack is fine.
- **Defog (HM05) and Rock Climb (HM08) are DP field moves.** Reader `go_to` must handle Defog in fog (Mt. Coronet / Route 210 fog) and Rock Climb walls (Mt. Coronet, Route 217 area, Spear Pillar approach), gated by badges below.
- TMs single-use (break after teach). HMs reusable, relearnable; forget only via Move Deleter in Canalave City (house south of Pokémon Center).
- Save starts only after intro naming. Filenames verified on disk: `.harness/diamond-data/saves/Pokemon - Diamond Version (USA) (Rev 5).dsv` and `.harness/pearl-data/saves/Pokemon - Pearl Version (USA) (Rev 5).dsv`; copy to `evidence/{diamond,pearl}/` with a stage tag, re-check after first live save.

## 3. Starters and rival

- Pick **Chimchar** → Monferno Lv 14 → Infernape Lv 36 (Fire/Fighting). Flame Wheel Lv21, Close Combat Lv36 as Monferno / Lv41 as Infernape, Flare Blitz Lv57 (`files/poketool/personal/wotbl.json[391-392]`). Fastest evo line, Fighting covers Roark/Candice/Byron steel, Fire covers Gardenia/Candice/Aaron bug. Speedrun consensus: Ember early power beats Piplup Bubble.
- Barry (rival) always picks type-advantage starter vs yours: Chimchar chosen → Barry gets Piplup line (water beats fire). Fill team counters Barry starter with Grass/Electric (plan team already has Roserade/Luxray), heal before every Barry fight (list in BEAT_PLAN).
- Alternates if Chimchar fainted-locked bugs: Piplup→Empoleon (Water/Steel) also viable, then team slot 1 coverage changes (add Ponyta/Rapidash fire for Candice). Default run: Chimchar. Do not soft-reset for nature/IVs — agent run, not RNG manip.

## 4. Badges, HMs, gates (exact)

| # | Badge | Leader / City | HM unlocked | TM prize |
|---|---|---|---|---|
| 1 | Coal | Roark, Oreburgh (Rock) | HM06 Rock Smash usable | TM76 Stealth Rock |
| 2 | Forest | Gardenia, Eterna (Grass) | HM01 Cut usable | TM86 Grass Knot |
| 3 | Cobble | Maylene, Veilstone (Fighting) | HM02 Fly usable | TM60 Drain Punch |
| 4 | Fen | Crasher Wake, Pastoria (Water) | HM05 Defog usable | TM55 Brine |
| 5 | Relic | Fantina, Hearthome (Ghost) | HM03 Surf usable | TM65 Shadow Claw |
| 6 | Mine | Byron, Canalave (Steel) | HM04 Strength usable | TM91 Flash Cannon |
| 7 | Icicle | Candice, Snowpoint (Ice) | HM08 Rock Climb usable | TM72 Avalanche |
| 8 | Beacon | Volkner, Sunyshore (Electric) | HM07 Waterfall usable | TM57 Charge Beam |

HM acquisition (teach only when next stage needs it, check slot cost first):

- HM06 Rock Smash — Hiker gift, Oreburgh Gate (before Roark is fought; usable after Coal).
- HM01 Cut — Cynthia (Eterna City, in front of Galactic Eterna Building, before Gardenia fight; usable after Forest).
- HM02 Fly — inside Team Galactic Warehouse, Veilstone (after Maylene grunt fight).
- HM05 Defog — man inside Great Marsh, Pastoria (usable after Fen).
- HM03 Surf — Cynthia's grandmother, Celestic Town, after Galactic ruins grunt + Old Charm/mural (usable **only after Relic/Fantina**, despite learning earlier — critical ordering trap).
- HM04 Strength — Lost Tower top floor, Route 209 (usable only after Mine/Byron).
- HM08 Rock Climb — Route 217 snowfield item (usable after Icicle/Candice).
- HM07 Waterfall — Jasmine gift, Sunyshore beach (after Volkner; usable immediately, needed for Route 223 → League approach. Route 224 is post-game and not required).

Obedience: traded mons obey by badge caps (this run trades nothing — all caught own OT, no cap issue).

## 5. Team plan (both versions, no exclusives)

| Slot | Pokémon | Get | Role / planned moves |
|---|---|---|---|
| 1 | **Infernape** Fire/Fighting | Chimchar starter → Monferno Lv14 → Infernape Lv36 | Physical STAB sweep: Flame Wheel (Lv21) → Flare Blitz (Lv57), Close Combat (Lv36 as Monferno / Lv41 as Infernape), Mach Punch early. Candice, Flint's Infernape, Aaron's Heracross neutral. `wotbl.json[391-392]`. |
| 2 | **Staraptor** Normal/Flying | Starly Route 201/202 → Lv14/34 | Fly + Defog HM carrier (only planned mon with both: `hms[]=[2,5]`). Brave Bird (Lv49), Close Combat (Lv34, not 53), Intimidate. Gardenia, Maylene, Aaron bugs 2×. `wotbl.json[398]`. |
| 3 | **Luxray** Electric | Shinx Route 203 → Lv15/30 | Physical Electric: Spark, Bite (Lv13), Crunch (Lv35), Discharge. Intimidate helps Cynthia Lucario/Garchomp. Wake's Gyarados/Floatzel. `wotbl.json[405]`. |
| 4 | **Gastrodon** Water/Ground | Shellos Route 205 (West Sea in both versions on 205; East Sea 213/224 in D, 212S/213 in P — cosmetic) → Lv30 | Surf + Waterfall + Rock Smash + Strength (`hms[]=[3,4,6,7]`). **Earth Power does not exist in D/P** — use TM26 Earthquake (`tms[423]` contains 26) or Muddy Water (Lv41). Ice Beam TM13 (`tms[423]` contains 13) for Cynthia Garchomp (4×). `wotbl.json[423], personal.json[423]`. |
| 5 | **Roserade** Grass/Poison | Budew Route 204 (daytime friendship → Roselia, Shiny Stone → Roserade) or Roselia Route 212 | Special: Grass Knot TM86, Sludge Bomb TM36, Energy Ball TM53. Bertha grounds, Wake Quagsire, Cynthia Gastrodon/Milotic. `evo.json`, `tms[427]`. |
| 6 | **Bronzong** Steel/Psychic | Bronzor Route 206 / Wayward Cave / Mt. Coronet / Turnback Cave (morning/day) → Lv33 | Tank/resist Psychic (Lucian), Gyro Ball TM74, Hypnosis, Extrasensory. HM helper backup: Strength, Rock Smash (`hms[]=[4,6]`). `evo.json`, `personal.json[436]`. |
| HM | **Bibarel** Normal/Water (early helper, deposit when 6 full) | Bidoof Route 201 → Lv15 | Rock Smash + Cut + Strength early; **no Defog** (`Bibarel hms[]=[1,3,4,6,7,8]` — lacks only 5 (Defog), has 8 (Rock Climb)). Defog goes to Staraptor. Deposit at PC once the six are assembled. |
| Flex | **Floatzel** or **Rapidash** (Ponyta Route 206) | Buizel 205 / Ponyta 206 | Only if a slot underperforms: Floatzel speed Surf/Waterfall alt, Rapidash fire backup if Infernape plan changes. Default: not carried. |

Level targets at each boss (do not arrive under — aligned to boss aces): Roark 14, Gardenia 22, Maylene 30, Wake 30, Fantina 36, Byron 39, Candice 42, Volkner 49, E4 entry 61-63 (Flint's Infernape 61, Lucian's Bronzong 63), Cynthia 60+ with a Full Restore held before Garchomp 66 (answered by Ice Beam 4×, not a level race). Boss levels from `trdata.json`; Cynthia holds 4 Full Restores, Garchomp a Sitrus Berry.

EXP policy: skip wild grass (`avoid_tall_grass` detours), fight route trainers once, then Vs. Seeker re-battles on cleared route next to a PC when under target (deterministic grind loop). **Vs. Seeker is obtained from Dawn/Lucas on Route 207 after Forest badge + Bicycle — not from the Jubilife TV station (WEB); the harness exposes no Vs. Seeker action yet (`tools/dp_bot.py:708-739`), so treat farming as manual/unverified.** Drifloon Friday, honey trees, Underground, contests, Amity Square: **skip all** — time-gated/optional, agent-hostile.

## 6. Boss teams (Diamond/Pearl originals, decomp-verified)

Gym leaders (trainer items in decomp file; aces hold Sitrus Berry unless noted; full movesets and all 13 boss teams in `docs/BOSSES.md`):

- Roark: Geodude 12, Onix 12, Cranidos 14. Counter: Water/Grass/Fighting (Budew/Buizel/Shellos catches before gym if needed; Infernape Mach Punch neutral).
- Gardenia: Cherubi 19, Turtwig 19, Roserade 22. Counter: Staraptor flying moves, Infernape fire, Kricketune if caught.
- Maylene: Meditite 27, Machoke 27, Lucario 30. Counter: Staraptor flying, Psychic if Abra caught (Route 203/215).
- Wake: Gyarados 27, Quagsire 27, Floatzel 30. Counter: Luxray Electric (Gyarados/Floatzel), Roserade Grass (Quagsire).
- Fantina: Drifblim 32, Gengar 34, Mismagius 36. Hardest mid boss. Counter: Luxray Bite (Dark), Bronzong none — bring Staraptor? Flying neutral. Overlevel to 36 + Hyper Potions, Bite spam. No Normal/Fighting moves vs Ghosts.
- Byron: Bronzor 36, Steelix 36, Bastiodon 39. Counter: Gastrodon TM26 Earthquake (Earth Power unavailable in D/P), Infernape Fighting/Ground vs Bastiodon (Fighting 4×, Ground 4×; Fire only neutral vs Rock/Steel). Bastiodon holds Chesto Berry (`trdata.json[250].party[2].item`).
- Candice: Snover 38, Sneasel 38, Medicham 40, Abomasnow 42. Counter: Infernape fire/fighting.
- Volkner: Raichu 46, Ambipom 47, Octillery 47, Luxray 49. Counter: Gastrodon Ground (Electric immune), Bronzong neutral bulk. Octillery's Aurora Beam is **Ice 2× vs Roserade** (`waza_tbl.json MOVE_AURORA_BEAM`) — switch Roserade to Luxray/Infernape. Gastrodon is immune to its Charge Beam and neutral to Aurora Beam/Octazooka; watch HP.

Elite Four + Champion (no PC between; battle items allowed; Full Restore x2 each E4 member, x4 for Cynthia — `trdata.json[261-264,267].items`):

- Aaron Bug: Dustox 53, Beautifly 53, Vespiquen 54, Heracross 54, Drapion 57. Counter: Staraptor flying, Infernape fire (Heracross bug/fighting resists fighting — use fire/flying).
- Bertha Ground: Quagsire 55, Sudowoodo 56, Golem 56, Whiscash 55, Hippowdon 59. Counter: Roserade grass, Gastrodon water/ground, Floatzel if carried.
- Flint Fire: Rapidash 58, Steelix 57, Drifblim 58, Lopunny 57, Infernape 61. Counter: Gastrodon water (Rapidash/Infernape), ground vs Steelix, Luxray Electric/Dark 2× vs Drifblim (beware Will-O-Wisp).
- Lucian Psychic: Mr. Mime 59, Girafarig 59, Medicham 60, Alakazam 60, Bronzong 63. Counter: Luxray Bite, Bronzong steel resist psychics, Staraptor X? no — dark/bug/steel physical. Medicham fighting hits Bronzong neutral, use Luxray.
- Champion Cynthia: Spiritomb 61, Roserade 60, Gastrodon 60, Lucario 63, Milotic 63, Garchomp 66. Counters in order: Spiritomb (Ghost/Dark, no weak — Luxray Bite neutral? Dark resists? Bite Dark vs Dark neutral... use Gastrodon neutral strong or stall items), Roserade → Infernape fire, Gastrodon → Roserade grass, Lucario → Gastrodon ground / TM26 Earthquake (Earth Power unavailable in D/P), Milotic → Roserade grass / Luxray electric, Garchomp → Gastrodon Ice Beam 4× (teach TM13 before League, heal first). Cynthia: 4× Full Restore (`trdata.json[267].items`); Garchomp holds Sitrus Berry (`party[5].item`) — a non-OHKO triggers a 25% heal, so finish it. Boss aces hold Sitrus Berry except Roark's (no item field) and Byron's Bastiodon (Chesto Berry).

Barry / Galactic bosses: five Barry fights are in decomp as class `PKMN_TRAINER_BARRY` — Route 203 (idx249), Hearthome (idx472), Pastoria (idx475), Canalave (idx478), League (idx481) — decomp `name` field is `{TRNAME}Cedric`, not "Barry" (`trdata.json`). Mars 295/405/528, Jupiter 406/407, Saturn 408/409, Cyrus 403/404. Full team lists, movesets and counters: `docs/BOSSES.md` §3-4. Event locations for these indices are UNVERIFIED from decomp (binary script NARC; web inference only).

Items before League: 15+ Hyper/Full Restore, 10 Revive, antidotes/full heals (Aaron poison), Max Repel for Victory Road skip-grass, Ultra Balls 20 for Spear Pillar legendary if catching (weakening plan in BEAT_PLAN Stage 9).

## 7. Locations / events agent must not miss

- Oreburgh Mine: talk Roark in mine first — gym locked until mine scene done.
- Jubilife: talk the **three clowns** for 3 Coupons → Pokétch Co. President → **Pokétch**; the TV station gives a Fashion Case/mask only, not the Vs. Seeker. Vs. Seeker comes from Dawn/Lucas on Route 207 after Forest badge + Bicycle. School optional skip. (WEB — item placement scripts are binary NARC.)
- Eterna Forest: Cheryl joins, heals after forest. Walk with Cheryl (driver `go_to` must follow partner; if reader can't route partner forest, fall back screenshot/manual steps for that segment).
- Floaroma Meadow (before Eterna): Galactic grunt story beat → **Works Key** from the Honey Man opens Valley Windworks. Windworks/Floaroma come before Gardenia, not after. (WEB.)
- Solaceon Day Care: skip (no breeding in run).
- Pastoria Great Marsh: Defog man inside; safari catching minigame **skip** — take Defog, leave. Do not enter safari balls loop.
- Celestic Ruins: **Old Charm comes from Cynthia on Route 210 after curing the Psyduck**, then deliver it at the ruins after the grunt + mural → HM03 Surf from Cynthia's grandmother. Route 210 north passage is gated by that Secret Medicine/Old Charm chain; Defog only clears the fog. Prefer Eterna → Route 211 into Celestic. (WEB — script data binary.)
- Lakes: canonical order **Valor (Saturn, Azelf, bombed) → Verity (Mars, Mesprit) → Acuity (Jupiter, Uxie) → Galactic HQ (Cyrus → Saturn) → Spear Pillar** (WEB: Bulbapedia Team Galactic / DP walkthrough Part 15). Guardians are sightings, no catch needed. Save before Lake Acuity HQ sequence.
- Spear Pillar: order is **Mars + Jupiter (with Barry) → Cyrus → Dialga (Diamond) / Palkia (Pearl) Lv47** (WEB; the old docs reversed Cyrus and the legendary). Battle or catch is story-required progress; save before, weaken, Ultra Balls, Escape Rope not usable mid-event. Lv47 is web-sourced, not decomp-verified.
- Victory Road: approach via Route 223 Surf + Waterfall (Route 224 is **post-game**, not the League approach). Required HMs: Surf, Strength, Rock Smash, Waterfall, Rock Climb; heal at League PC. Barry final battle is at the League entrance **after** Victory Road — heal full before it.

## 8. Sources

- Bulbapedia DP walkthrough appendix parts 1–21: https://bulbapedia.bulbagarden.net/wiki/Appendix:Diamond_and_Pearl_walkthrough
- HM gates/locations: https://www.dittobase.com/diamond-pearl/hms (cross-checked against a second HM reference for the same table shape)
- Boss teams: local `tools/pokediamond/files/poketool/trainer/trdata.json` (Roark idx246, Byron 250, Aaron 261, Bertha 262, Flint 263, Lucian 264, Cynthia 267, Gardenia 315, Wake 316, Maylene 317, Fantina 318, Candice 319, Volkner 320); web cross-check against Diamond/Pearl gym-leader and Elite Four team listings
- Starter/rival cycle: https://bulbapedia.bulbagarden.net/wiki/Barry_(game)/Diamond_and_Pearl
- Speedrun route core (Chimchar, manip versions skipped): speedrun.com pkmndp/pkmnplat boards, wiki.pokemonspeedruns.com DP route.
