# Boss teams — verified from decomp (subagent B2)

Scope: Diamond/Pearl originals (Rev 5). One file written: this one.

## 0. Method, sources, confidence

- Primary: `tools/pokediamond/files/poketool/trainer/trdata.json` → root key `trdata` (850 records). Each record: `index`, `class`, `name`, `items[]`, `party[]`. Each party member: `level`, `species`, `moves[]`, and (for `TRTYPE_MON_ITEM_MOVES`) `item`.
- Species types: `tools/pokediamond/files/poketool/personal/personal.json` → `baseStats[].types`.
- Move type / power / class: `tools/pokediamond/files/poketool/waza/waza_tbl.json` → `waza_tbl[].type/power/class`.
- All rows below were extracted with `json.load` + field access, never hand-typed. Trainer items and held items are the decomp `ITEM_*` enums, abbreviated here (`POTION` = `ITEM_POTION`, `SITRUS_BERRY` = `ITEM_SITRUS_BERRY`, etc.). `NONE` = `ITEM_NONE`; `<ABSENT>` = the party member has no `item` field at all (`TRTYPE_MON_MOVES` records).
- `difficulty` is an **AI parameter**, not a level and not a move. Values seen: 30/50/80/100/150/200/250 scaling with progress. Never parse it as a level.
- Confidence tags:
  - **VERIFIED** = read directly from the named decomp file+field.
  - **DERIVED** = type-chart reasoning from VERIFIED types/moves using the Gen IV chart. Not a decomp claim.
  - **INFERRED / UNVERIFIED** = not present in decomp (no event→trainer-index map in the decomp files checked). Labeled at the point of use.
- Web cross-check only for Barry's *battle-location names* (Bulbapedia `Barry (game)/Diamond and Pearl`): 5 story battles = Route 203, Hearthome, Pastoria, Canalave, Pokémon League. Teams themselves come from decomp. Location↔index pairing is web-sourced, **not** decomp-verified.

Our six (types VERIFIED from `personal.json`): Infernape FIRE/FIGHTING, Staraptor NORMAL/FLYING (Intimidate), Luxray ELECTRIC (Rivalry/Intimidate), Gastrodon WATER/GROUND (Sticky Hold/Storm Drain), Roserade GRASS/POISON (Natural Cure/Poison Point), Bronzong STEEL/PSYCHIC (Levitate/Heatproof).

---

## 1. Gym leaders (VERIFIED)

### 1.1 Roark — Coal Badge, Oreburgh, Rock — index 246

| Slot | Species | Type | Lv | Held item | Moves (type/power) |
|---|---|---|---|---|---|
| 1 | Geodude | ROCK/GROUND | 12 | `<ABSENT>` | Stealth Rock (Rock/status), Rock Throw (Rock/50) |
| 2 | Onix | ROCK/GROUND | 12 | `<ABSENT>` | Stealth Rock, Rock Throw, Screech (Normal/status) |
| 3 | Cranidos | ROCK/ROCK | 14 | `<ABSENT>` | Headbutt (Normal/70), Pursuit (Dark/40), Leer (Normal/status) |

Trainer items: `POTION` ×2. Source: `trdata.json` index 246 `items[]`, `party[0..2]`.
Counters (DERIVED): Gastrodon Surf = 4× on Geodude/Onix (Rock 2× × Ground 2×); Infernape Close Combat / Mach Punch = 4× on Cranidos, neutral on the first two; Roserade Grass Knot neutral on Rock/Ground, 4× on Cranidos. Items: no status threat. Heal if <60% before Cranidos (Headbutt flinch).
Source line: `trdata.json index 246 party[]; personal.json Geodude/Onix/Cranidos; waza_tbl.json moves above`.

### 1.2 Gardenia — Forest Badge, Eterna, Grass — index 315

| Slot | Species | Type | Lv | Held item | Moves |
|---|---|---|---|---|---|
| 1 | Cherubi | GRASS | 19 | `NONE` | Grass Knot (Grass/1), Leech Seed, Growth, Safeguard |
| 2 | Turtwig | GRASS | 19 | `NONE` | Grass Knot, Razor Leaf (Grass/55), Withdraw, Reflect |
| 3 | Roserade | GRASS/POISON | 22 | `SITRUS_BERRY` | Grass Knot, Magical Leaf (Grass/60), Poison Sting (Poison/15), Stun Spore (Grass/status) |

Trainer items: `SUPER_POTION` ×2. Source: `trdata.json` index 315 `items[]`, `party[0..2]`.
Counters (DERIVED): Infernape Fire STAB 2× on all three; Staraptor Flying STAB 2× on all three. Staraptor resists Grass Knot (0.5×) and is a safe switch. Stun Spore = sleep → carry a Full Heal; Roserade's Sitrus Berry triggers at 25% HP. Items: heal to full before Roserade if pumpkins low, then Fire and finish — do not let Stun Spore land on Infernape.
Source line: `trdata.json index 315 party[]; personal.json Cherubi/Turtwig/Roserade; waza_tbl.json moves above`.

### 1.3 Maylene — Cobble Badge, Veilstone, Fighting — index 317

| Slot | Species | Type | Lv | Held item | Moves |
|---|---|---|---|---|---|
| 1 | Meditite | FIGHTING/PSYCHIC | 27 | `NONE` | Drain Punch (Fight/60), Confusion (Psychic/50), Meditate, Detect |
| 2 | Machoke | FIGHTING | 27 | `NONE` | Brick Break (Fight/75), Rock Tomb (Rock/50), Leer, Foresight |
| 3 | Lucario | FIGHTING/STEEL | 30 | `SITRUS_BERRY` | Drain Punch, Force Palm (Fight/60), Metal Claw (Steel/50), Bone Rush (Ground/25) |

Trainer items: `HYPER_POTION` ×2. Source: `trdata.json` index 317 `items[]`, `party[0..2]`.
Counters (DERIVED): Staraptor Flying 2× on Meditite/Machoke but only neutral on Lucario; vs Lucario use Infernape Fire/Fighting 2× or Gastrodon TM26 Earthquake (Ground 2×). Lucario's Bone Rush is Ground — 2× on Infernape, resisted by Gastrodon. Heal before Lucario if Infernape <70%.
Source line: `trdata.json index 317 party[]; personal.json Meditite/Machoke/Lucario; waza_tbl.json moves above`.

### 1.4 Wake — Fen Badge, Pastoria, Water — index 316

| Slot | Species | Type | Lv | Held item | Moves |
|---|---|---|---|---|---|
| 1 | Gyarados | WATER/FLYING | 27 | `NONE` | Brine (Water/65), Dragon Rage (Dragon/1), Bite (Dark/60), Swagger |
| 2 | Quagsire | WATER/GROUND | 27 | `NONE` | Mud Bomb (Ground/65), Slam (Normal/80), Mud Sport, Tail Whip |
| 3 | Floatzel | WATER | 30 | `SITRUS_BERRY` | Brine, Ice Fang (Ice/65), Pursuit (Dark/40), Swift (Normal/60) |

Trainer items: `SUPER_POTION` ×2. Source: `trdata.json` index 316 `items[]`, `party[0..2]`.
Counters (DERIVED): Luxray Electric = 4× on Gyarados, 2× on Floatzel, **0× on Quagsire** (Ground immune); Roserade Grass Knot = 4× on Quagsire, 2× on Floatzel. Do **not** send Roserade into Floatzel — Ice Fang is 2× vs Grass; Luxray is the Floatzel answer. Heal if Gyarados Bite/Swagger confusion lands (Full Heal).
Source line: `trdata.json index 316 party[]; personal.json Gyarados/Quagsire/Floatzel; waza_tbl.json moves above`.

### 1.5 Fantina — Relic Badge, Hearthome, Ghost — index 318

| Slot | Species | Type | Lv | Held item | Moves |
|---|---|---|---|---|---|
| 1 | Drifblim | GHOST/FLYING | 32 | `NONE` | Ominous Wind (Ghost/60), Gust (Flying/40), Astonish (Ghost/30), Minimize |
| 2 | Gengar | GHOST/POISON | 34 | `NONE` | Shadow Claw (Ghost/70), Poison Jab (Poison/80), Spite, Confuse Ray |
| 3 | Mismagius | GHOST | 36 | `SITRUS_BERRY` | Shadow Ball (Ghost/80), Psybeam (Psychic/65), Magical Leaf (Grass/60), Confuse Ray |

Trainer items: `HYPER_POTION` ×2. Source: `trdata.json` index 318 `items[]`, `party[0..2]`.
Counters (DERIVED): Luxray Bite/Crunch (Dark) = 2× on all three (Dark 2× vs Ghost, neutral vs Flying/Poison). Staraptor is immune to Ghost STAB (Normal typing), but Flying STAB is only neutral vs Ghost. No Normal/Fighting moves land (Ghost immunity). Confuse Ray ×2 → carry Full Heals; heal to full before Mismagius, account for Sitrus at 25%.
Source line: `trdata.json index 318 party[]; personal.json Drifblim/Gengar/Mismagius; waza_tbl.json moves above`.

### 1.6 Byron — Mine Badge, Canalave, Steel — index 250

| Slot | Species | Type | Lv | Held item | Moves |
|---|---|---|---|---|---|
| 1 | Bronzor | STEEL/PSYCHIC | 36 | `NONE` | Flash Cannon (Steel/80), Extrasensory (Psychic/80), Confuse Ray, Hypnosis |
| 2 | Steelix | STEEL/GROUND | 36 | `NONE` | Gyro Ball (Steel/1), Ice Fang (Ice/65), Dragon Breath (Dragon/60), Sandstorm |
| 3 | Bastiodon | ROCK/STEEL | 39 | `CHESTO_BERRY` | Flash Cannon, Ancient Power (Rock/60), Iron Defense, Rest |

Trainer items: `HYPER_POTION`, `FULL_RESTORE`. Source: `trdata.json` index 250 `items[]`, `party[0..2]`.
Counters (DERIVED): Infernape Fire 2× on Bronzor/Steelix, Fighting 2× on Steelix; **vs Bastiodon use Fighting (Close Combat) 4× or Gastrodon TM26 Earthquake 4× — Fire is only neutral (0.5× Fire vs Rock × 2× vs Steel = 1×)**. Bastiodon holds Chesto Berry and has Rest → it wakes immediately; do not stall. Confuse Ray/Hypnosis → Full Heals. Heal before Bastiodon; expect a Full Restore.
Source line: `trdata.json index 250 party[]; personal.json Bronzor/Steelix/Bastiodon; waza_tbl.json moves above`.

### 1.7 Candice — Icicle Badge, Snowpoint, Ice — index 319

| Slot | Species | Type | Lv | Held item | Moves |
|---|---|---|---|---|---|
| 1 | Snover | GRASS/ICE | 38 | `NONE` | Avalanche (Ice/60), Razor Leaf (Grass/55), Ingrain, Leer |
| 2 | Sneasel | DARK/ICE | 38 | `NONE` | Avalanche, Slash (Normal/70), Feint Attack (Dark/60), Taunt |
| 3 | Medicham | FIGHTING/PSYCHIC | 40 | `NONE` | Ice Punch (Ice/75), Force Palm (Fight/60), Detect, Bulk Up |
| 4 | Abomasnow | GRASS/ICE | 42 | `SITRUS_BERRY` | Avalanche, Wood Hammer (Grass/120), Grass Whistle, Swagger |

Trainer items: `HYPER_POTION`, `FULL_RESTORE`. Source: `trdata.json` index 319 `items[]`, `party[0..3]`.
Counters (DERIVED): Infernape Fire = 4× on Snover/Abomasnow, 2× on Sneasel; Fighting = 4× on Sneasel (**Fighting vs Medicham is 0.5× — resisted**). Medicham's clean answer is Staraptor Flying 2× (but watch Ice Punch, 2× vs Flying). Avalanche doubles to 120 if it takes damage first — Infernape resists Ice (0.5×); Roserade takes 2×, Staraptor 2×, so keep both out of Abomasnow. Grass Whistle = sleep → Full Heal. Heal before Medicham/Abomasnow.
Source line: `trdata.json index 319 party[]; personal.json Snover/Sneasel/Medicham/Abomasnow; waza_tbl.json moves above`.

### 1.8 Volkner — Beacon Badge, Sunyshore, Electric — index 320

| Slot | Species | Type | Lv | Held item | Moves |
|---|---|---|---|---|---|
| 1 | Raichu | ELECTRIC | 46 | `NONE` | Charge Beam (Electric/50), Brick Break (Fight/75), Thunder Wave, Light Screen |
| 2 | Ambipom | NORMAL | 47 | `NONE` | Shock Wave (Electric/60), Agility, Nasty Plot, Baton Pass |
| 3 | Octillery | WATER | 47 | `NONE` | Charge Beam, Octazooka (Water/65), Aurora Beam (Ice/65), Bullet Seed (Grass/10) |
| 4 | Luxray | ELECTRIC | 49 | `SITRUS_BERRY` | Charge Beam, Thunder Fang (Electric/65), Crunch (Dark/80), Thunder Wave |

Trainer items: `HYPER_POTION`, `FULL_RESTORE`. Source: `trdata.json` index 320 `items[]`, `party[0..3]`.
Counters (DERIVED): Gastrodon Ground STAB = 2× on Raichu/Luxray and **immune to all Electric** (0×); Infernape/Staraptor Fighting 2× on Ambipom. Octillery: Roserade Grass 2× is the best offense but **Aurora Beam is 2× vs Roserade** — heal/switch rather than tank; Bullet Seed does 1× to Gastrodon, Charge Beam 0×. Ambipom Nasty Plot + Baton Pass → switch Gastrodon in on the pass (Electric immune). Thunder Wave → Full Heal / carry lucky statuses.
Source line: `trdata.json index 320 party[]; personal.json Raichu/Ambipom/Octillery/Luxray; waza_tbl.json moves above`.

---

## 2. Elite Four + Champion (VERIFIED)

Common: E4 members Aaron/Bertha/Flint/Lucian each have `FULL_RESTORE` ×2. **Cynthia has `FULL_RESTORE` ×4** (index 267 `items[]` — this is the count the shared doc omits). No PC between members.

### 2.1 Aaron — Bug — index 261

| Slot | Species | Type | Lv | Held item | Moves |
|---|---|---|---|---|---|
| 1 | Dustox | BUG/POISON | 53 | `NONE` | Toxic, Bug Buzz (Bug/90), Double Team, Light Screen |
| 2 | Beautifly | BUG/FLYING | 53 | `NONE` | Energy Ball (Grass/80), Bug Buzz, Psychic (Psychic/90), Shadow Ball (Ghost/80) |
| 3 | Vespiquen | BUG/FLYING | 54 | `NONE` | Attack Order (Bug/90), Defend Order, Heal Order, Power Gem (Rock/70) |
| 4 | Heracross | BUG/FIGHTING | 54 | `NONE` | Megahorn (Bug/120), Close Combat (Fight/120), Night Slash (Dark/70), Stone Edge (Rock/100) |
| 5 | Drapion | POISON/DARK | 57 | `SITRUS_BERRY` | X-Scissor (Bug/80), Cross Poison (Poison/70), Ice Fang (Ice/65), Aerial Ace (Flying/60) |

Trainer items: `FULL_RESTORE` ×2. Source: `trdata.json` index 261 `items[]`, `party[0..4]`.
Counters (DERIVED): Infernape Fire 2× on Dustox/Beautifly/Vespiquen/Heracross; Staraptor Flying 4× on Heracross, 2× on Dustox, neutral on Beautifly/Vespiquen (Bug 2× × Flying 0.5×); Gastrodon TM26 Earthquake 2× on Drapion (Ground vs Poison 2×, vs Dark 1×), Infernape Close Combat 2×. **Heracross resists Fighting (Bug 0.5× × Fighting 1×) — use Fire/Flying, not Close Combat.** Toxic → Antidote/Full Heal. Heal before Drapion (2 Full Restores available to him).
Source line: `trdata.json index 261 party[]; personal.json Dustox/Beautifly/Vespiquen/Heracross/Drapion; waza_tbl.json moves above`.

### 2.2 Bertha — Ground — index 262

| Slot | Species | Type | Lv | Held item | Moves |
|---|---|---|---|---|---|
| 1 | Quagsire | WATER/GROUND | 55 | `NONE` | Dig (Ground/80), Double Team, Protect, Sandstorm |
| 2 | Sudowoodo | ROCK | 56 | `NONE` | Earthquake (Ground/100), Sucker Punch (Dark/80), Hammer Arm (Fight/100), Sandstorm |
| 3 | Golem | ROCK/GROUND | 56 | `NONE` | Earthquake, Gyro Ball (Steel/1), Brick Break (Fight/75), Sandstorm |
| 4 | Whiscash | WATER/GROUND | 55 | `NONE` | Fissure (Ground/1 OHKO), Aqua Tail (Water/90), Zen Headbutt (Psychic/80), Rock Slide (Rock/75) |
| 5 | Hippowdon | GROUND | 59 | `SITRUS_BERRY` | Earthquake, Stone Edge (Rock/100), Crunch (Dark/80), Curse |

Trainer items: `FULL_RESTORE` ×2. Source: `trdata.json` index 262 `items[]`, `party[0..4]`.
Counters (DERIVED): Roserade Grass Knot = 4× on the two Water/Ground and 2× on Hippowdon; Gastrodon Surf = 2× on Sudowoodo, 4× on Golem. **Staraptor and Bronzong (Levitate) are immune to Earthquake** — safe switch-ins. Whiscash has Fissure (low accuracy, OHKO): do not stall it with a slow mon. Sandstorm chips non-Rock/Ground/Steel mons — keep HP up. Heal before Hippowdon.
Source line: `trdata.json index 262 party[]; personal.json Quagsire/Sudowoodo/Golem/Whiscash/Hippowdon; waza_tbl.json moves above`.

### 2.3 Flint — Fire — index 263

| Slot | Species | Type | Lv | Held item | Moves |
|---|---|---|---|---|---|
| 1 | Rapidash | FIRE | 58 | `NONE` | Flare Blitz (Fire/120), Solar Beam (Grass/120), Bounce (Flying/85), Sunny Day |
| 2 | Steelix | STEEL/GROUND | 57 | `NONE` | Fire Fang (Fire/65), Rock Tomb (Rock/50), Screech, Sunny Day |
| 3 | Drifblim | GHOST/FLYING | 58 | `NONE` | Will-O-Wisp, Ominous Wind (Ghost/60), Double Team, Baton Pass |
| 4 | Lopunny | NORMAL | 57 | `NONE` | Fire Punch (Fire/75), Charm, Mirror Coat, Sunny Day |
| 5 | Infernape | FIRE/FIGHTING | 61 | `SITRUS_BERRY` | Flare Blitz, Thunder Punch (Electric/75), Mach Punch (Fight/40), Earthquake (Ground/100) |

Trainer items: `FULL_RESTORE` ×2. Source: `trdata.json` index 263 `items[]`, `party[0..4]`.
Counters (DERIVED): Gastrodon handles Rapidash and enemy Infernape — Water/Ground resists Fire, is **immune to Thunder Punch**, and hits Water/Ground STAB 2×; Infernape Fire/Fighting 2× on Steelix. **Drifblim's best answer is Luxray (Electric/Dark 2×), not Roserade** (Grass 0.5× vs Flying, Poison 0.5× vs Ghost); Will-O-Wisp burns → Full Heal. Lopunny Mirror Coat → avoid special hits; use physical Infernape/Staraptor. Sunny Day boosts Fire and weakens Water — Gastrodon still survives. Heal before enemy Infernape.
Source line: `trdata.json index 263 party[]; personal.json Rapidash/Steelix/Drifblim/Lopunny/Infernape; waza_tbl.json moves above`.

### 2.4 Lucian — Psychic — index 264

Decomp class string is `TRAINER_CLASS_ELITE_FOUR_LUCIEN` (typo); `name` is `{TRNAME}Lucian` — use **Lucian**.

| Slot | Species | Type | Lv | Held item | Moves |
|---|---|---|---|---|---|
| 1 | Mr. Mime | PSYCHIC | 59 | `NONE` | Psychic (Psychic/90), Thunderbolt (Electric/95), Reflect, Light Screen |
| 2 | Girafarig | NORMAL/PSYCHIC | 59 | `NONE` | Psychic, Shadow Ball (Ghost/80), Double Hit (Normal/35), Crunch (Dark/80) |
| 3 | Medicham | FIGHTING/PSYCHIC | 60 | `NONE` | Drain Punch, Fire Punch, Thunder Punch, Ice Punch (all 75 except Drain 60) |
| 4 | Alakazam | PSYCHIC | 60 | `NONE` | Psychic, Energy Ball (Grass/80), Focus Blast (Fight/120), Recover |
| 5 | Bronzong | STEEL/PSYCHIC | 63 | `SITRUS_BERRY` | Psychic, Gyro Ball, Earthquake (Ground/100), Calm Mind |

Trainer items: `FULL_RESTORE` ×2. Source: `trdata.json` index 264 `items[]`, `party[0..4]`.
Counters (DERIVED): Luxray Bite/Crunch (Dark) = 2× on Mr. Mime/Girafarig/Alakazam; Staraptor Flying 2× on Medicham (Dark only neutral there); **enemy Bronzong: Infernape Fire 2× or Gastrodon TM26 Earthquake 2×** (our Bronzong mirrors it but must fear Earthquake). Bronzong (Steel/Psychic) resists Psychic 0.25× — good wall, immune to Earthquake via Levitate. Reflect + Light Screen up together → both physical and special damage halved; expect a long fight. Alakazam Recover → pressure hard. Heal before Alakazam/Bronzong.
Source line: `trdata.json index 264 party[]; personal.json Mr. Mime/Girafarig/Medicham/Alakazam/Bronzong; waza_tbl.json moves above`.

### 2.5 Champion Cynthia — index 267

| Slot | Species | Type | Lv | Held item | Moves |
|---|---|---|---|---|---|
| 1 | Spiritomb | GHOST/DARK | 61 | `NONE` | Dark Pulse (Dark/80), Psychic (Psychic/90), Silver Wind (Bug/60), Embargo |
| 2 | Roserade | GRASS/POISON | 60 | `NONE` | Energy Ball (Grass/80), Sludge Bomb (Poison/90), Shadow Ball (Ghost/80), Extrasensory (Psychic/80) |
| 3 | Gastrodon | WATER/GROUND | 60 | `NONE` | Muddy Water (Water/95), Earthquake (Ground/100), Stone Edge (Rock/100), Sludge Bomb (Poison/90) |
| 4 | Lucario | FIGHTING/STEEL | 63 | `NONE` | Aura Sphere (Fighting/90), Dragon Pulse (Dragon/90), Psychic, Earthquake |
| 5 | Milotic | WATER | 63 | `NONE` | Surf (Water/95), Ice Beam (Ice/95), Mirror Coat, Aqua Ring |
| 6 | Garchomp | DRAGON/GROUND | 66 | `SITRUS_BERRY` | Dragon Rush (Dragon/100), Earthquake (Ground/100), Brick Break (Fight/75), Giga Impact (Normal/150) |

Trainer items: **`FULL_RESTORE` ×4** (`trdata.json` index 267 `items[]` — 4 entries). Source: `trdata.json` index 267 `items[]`, `party[0..5]`.
Counters (DERIVED, in order): Spiritomb has **no type weakness** — Bite is only neutral (Dark 2× vs Ghost × 0.5× vs Dark = 1×); use neutral STAB and items, do not expect a super-effective hit. Roserade → Infernape Fire 2× or Staraptor Flying 2×. Gastrodon → Roserade Grass Knot 4×. Lucario → Gastrodon TM26 Earthquake 2× / Infernape Fire 2×. Milotic → Luxray Electric 2× or Roserade Grass 2×; **Mirror Coat retaliates on special hits — do not discharge a low-HP Luxray into it**. Garchomp → **Gastrodon Ice Beam = 4×** (Ice 2× vs Dragon × 2× vs Ground); Garchomp holds Sitrus Berry, so a non-OHKO heals 25% — finish it. Heal to full before Garchomp; budget around 4 enemy Full Restores.
Source line: `trdata.json index 267 party[]; personal.json Spiritomb/Roserade/Gastrodon/Lucario/Milotic/Garchomp; waza_tbl.json moves above`.

---

## 3. Rival Barry — five story battles (teams VERIFIED, locations web-sourced)

Decomp quirk: every Barry record has `class = TRAINER_CLASS_PKMN_TRAINER_BARRY` but `name = "{TRNAME}Cedric"`. The name field is **not** "Barry" — do not filter on name; filter on class. Our run picks Chimchar → Barry picks Piplup (type advantage, Bulbapedia), so the relevant variants are those with a Piplup→Prinplup→Empoleon ace. Other two variants per battle exist (Turtwig and Chimchar aces) and are listed as alternate indices.

### 3.1 Barry 1 — Route 203 — index 249 (alt: 247 Turtwig, 248 Chimchar)

| Species | Type | Lv | Moves |
|---|---|---|---|
| Starly | NORMAL/FLYING | 7 | Quick Attack (Normal/40), Growl |
| Piplup | WATER | 9 | Pound (Normal/40), Growl |

Trainer items: none. Source: `trdata.json index 249 party[]`.
Counters (DERIVED): Infernape Fighting or Electric-less neutral; Staraptor resists nothing here but wins by level. No heal needed if full.
Source line: `trdata.json index 249 party[]; waza_tbl.json moves above`. Location: Bulbapedia `Barry (game)/Diamond and Pearl#First battle` (UNVERIFIED in decomp).

### 3.2 Barry 2 — Hearthome City — index 472 (alt: 470 Turtwig, 471 Chimchar)

| Species | Type | Lv | Moves |
|---|---|---|---|
| Starly | NORMAL/FLYING | 19 | Wing Attack (Flying/60), Quick Attack, Endeavor (Normal/1), Double Team |
| Roselia | GRASS/POISON | 20 | Mega Drain (Grass/40), Poison Sting, Leech Seed, Stun Spore |
| Ponyta | FIRE | 20 | Ember (Fire/40), Tackle, Tail Whip, Growl |
| Prinplup | WATER | 21 | Bubble (Water/20), Peck (Flying/35), Metal Claw (Steel/50), Growl |

Trainer items: none. Source: `trdata.json index 472 party[]`.
Counters (DERIVED): Infernape Fire 2× on Roselia; Luxray Electric 2× on Prinplup; Gastrodon Ground/Water resists Ponyta Fire. Stun Spore → Full Heal. Heal to full first (Endeavor can leave you at 1 HP).
Source line: `trdata.json index 472 party[]; waza_tbl.json moves above`. Location: Bulbapedia `...#Second battle` (UNVERIFIED in decomp).

### 3.3 Barry 3 — Pastoria City — index 475 (alt: 473 Turtwig, 474 Chimchar)

| Species | Type | Lv | Moves |
|---|---|---|---|
| Starly | NORMAL/FLYING | 26 | Wing Attack, Quick Attack, Endeavor, Double Team |
| Roselia | GRASS/POISON | 25 | Mega Drain, Poison Sting, Leech Seed, Magical Leaf (Grass/60) |
| Ponyta | FIRE | 25 | Ember, Stomp (Normal/65), Tail Whip, Growl |
| Prinplup | WATER | 28 | Bubble Beam (Water/65), Peck, Metal Claw, Growl |

Trainer items: none. Source: `trdata.json index 475 party[]`.
Counters (DERIVED): Infernape Fire vs Roselia, Luxray Electric vs Prinplup; watch Endeavor. Heal before Prinplup.
Source line: `trdata.json index 475 party[]; waza_tbl.json moves above`. Location: Bulbapedia `...#Third battle` (UNVERIFIED in decomp). **Not listed in our shared plan's Barry list** — plan names Route 203/Hearthome?/Canalave/League only; Pastoria is a real fifth? No: it is battle 3 of 5. Flag to lead: plan omits Pastoria Barry fight.

### 3.4 Barry 4 — Canalave City — index 478 (alt: 476 Turtwig, 477 Chimchar)

| Species | Type | Lv | Moves |
|---|---|---|---|
| Staravia | NORMAL/FLYING | 31 | Aerial Ace (Flying/60), Take Down (Normal/90), Quick Attack, Double Team |
| Roselia | GRASS/POISON | 32 | Giga Drain (Grass/60), Toxic Spikes, Leech Seed, Grass Whistle |
| Heracross | BUG/FIGHTING | 30 | Brick Break (Fight/75), Aerial Ace, Night Slash (Dark/70), Horn Attack (Normal/65) |
| Ponyta | FIRE | 32 | Fire Spin (Fire/15), Take Down, Stomp, Tail Whip |
| Prinplup | WATER | 35 | Bubble Beam, Aerial Ace, Metal Claw, Fury Attack (Normal/15) |

Trainer items: none. Source: `trdata.json index 478 party[]`.
Counters (DERIVED): Staraptor Flying 4× vs Heracross; Infernape Fire 2× vs Roselia, Electric/Gastrodon vs Prinplup; Toxic Spikes + Grass Whistle → Antidote/Full Heal, switch carefully. Heal to full (5 mons, no items on his side but no PC mid-fight).
Source line: `trdata.json index 478 party[]; waza_tbl.json moves above`. Location: Bulbapedia `...#Fourth battle` (UNVERIFIED in decomp).

### 3.5 Barry 5 — Pokémon League (pre-League) — index 481 (alt: 479 Turtwig, 480 Chimchar)

| Species | Type | Lv | Moves |
|---|---|---|---|
| Staraptor | NORMAL/FLYING | 48 | Close Combat (Fight/120), Aerial Ace, Steel Wing (Steel/70), U-turn (Bug/70) |
| Roserade | GRASS/POISON | 49 | Poison Jab (Poison/80), Giga Drain, Shadow Ball (Ghost/80), Grass Whistle |
| Heracross | BUG/FIGHTING | 50 | Close Combat, Rock Slide (Rock/75), Night Slash, Aerial Ace |
| Rapidash | FIRE | 49 | Fire Blast (Fire/120), Sunny Day, Bounce (Flying/85), Will-O-Wisp |
| Snorlax | NORMAL | 51 | Body Slam (Normal/85), Crunch (Dark/80), Earthquake (Ground/100), Rest |
| Empoleon | WATER/STEEL | 53 | Brine (Water/65), Aerial Ace, Metal Claw, Shadow Claw (Ghost/70) |

Trainer items: none. Source: `trdata.json index 481 party[]`.
Counters (DERIVED): Staraptor Flying 4× on Heracross, neutral on his Staraptor (use Electric/Gastrodon or a stronger Flying); Infernape Fire 2× on Roserade/Rapidash; Gastrodon TM26 Earthquake 2× on Empoleon (Steel 2× × Water 1×) and immune to Brine? No — Brine is Water, 1× vs Water/Ground? Water vs Water 0.5, vs Ground 2 → 1×; neutral. **Staraptor is immune to Snorlax Earthquake (Flying)**; Bronzong immune via Levitate. Will-O-Wisp → Full Heal. Rest on Snorlax → pressure or wait. **Heal to full before this fight — plan Tier 8 already says so.**
Source line: `trdata.json index 481 party[]; waza_tbl.json moves above`. Location: Bulbapedia `...#Fifth battle` and main-page Fifth battle (UNVERIFIED in decomp).

Post-game/rematch Barry variants (not used; stop at Hall of Fame): 837/838/839 (L58–64), 840/841/842 (L68–74), 607/619/620 (L40–43, weekend battle). Listed here only so B8 does not mistake them for story fights.

---

## 4. Team Galactic bosses (teams VERIFIED; event location INFERRED by level band + plan)

Decomp has no event→trainer-index table in the files checked (`fielddata/script/scr_seq_release.naix` is binary). Locations below are INFERRED/UNVERIFIED; teams and levels are VERIFIED.

### 4.1 Mars — idx 295 (early, Windworks — inferred from L14–16 + plan Tier 1)

| Species | Type | Lv | Held item | Moves |
|---|---|---|---|---|
| Zubat | POISON/FLYING | 14 | `NONE` | Bite (Dark/60), Leech Life (Bug/20), Toxic |
| Purugly | NORMAL | 16 | `ORAN_BERRY` | Feint Attack (Dark/60), Scratch (Normal/40), Fake Out (Normal/40) |

Source: `trdata.json index 295 party[]`. Counters (DERIVED): Luxray Electric 2× on Zubat (Flying); Infernape Fighting 2× on Purugly; Fake Out flinch on lead — lead with a bulky mon. Trainer items: none.

### 4.2 Mars — idx 405 (mid) / idx 528 (late)

idx 405: Golbat L37 (Poison/Flying), Bronzor L37 (Steel/Psychic), Purugly L39 @SITRUS_BERRY — moves: Air Cutter/Bite/Toxic/Supersonic; Gyro Ball/Extrasensory/Iron Defense/Confuse Ray; Slash/Feint Attack/Hypnosis/Fake Out.
idx 528: Bronzor L41, Golbat L42, Purugly L45 @SITRUS_BERRY — moves: Gyro Ball/Extrasensory/Light Screen/Confuse Ray; Air Cutter/Bite/Poison Fang/Confuse Ray; Slash/Shadow Claw/Aerial Ace/Hypnosis.
Trainer items: none. Source: `trdata.json index 405 party[]`, `index 528 party[]`.
Counters (DERIVED): Luxray Electric 2× on Golbat; Infernape Fire 2× on Bronzor, Fighting 2× on Purugly; Hypnosis/Confuse Ray → Full Heal.

### 4.3 Jupiter — idx 406 (early) / idx 407 (late)

idx 406: Zubat L18 (Giga Drain/Wing Attack/Bite), Skuntank L20 @SITRUS_BERRY (Night Slash/Poison Gas/Screech/Smokescreen).
idx 407: Bronzor L41 (Gyro Ball/Extrasensory/Rock Slide/Reflect), Golbat L41 (Sludge Bomb/Air Cutter/Giga Drain/Mean Look), Skuntank L46 @SITRUS_BERRY (Night Slash/Poison Jab/Flamethrower/Smokescreen).
Trainer items: none. Source: `trdata.json index 406 party[]`, `index 407 party[]`.
Counters (DERIVED): Gastrodon Ground 2× on Skuntank (Poison 2× × Dark 1×) and immune to its Poison moves; Infernape Fire 2× on Bronzor; Luxray Electric 2× on Golbat. Mean Look on idx 407 Golbat → cannot switch; Kill it first. Bulbapedia notes Jupiter beats Barry at Lake Acuity — that fight is scripted, not a player battle (UNVERIFIED in decomp).

### 4.4 Saturn — idx 408 / idx 409

idx 408: Kadabra L35 (Psychic/Shock Wave/Recover/Embargo), Bronzor L35 (Gyro Ball/Shadow Ball/Rock Tomb/Iron Defense), Toxicroak L37 @SITRUS_BERRY (Poison Jab/Revenge/Mud Bomb/Feint Attack).
idx 409: Kadabra L38 (same moves), Bronzor L38 (Gyro Ball/Extrasensory/Shadow Ball/Confuse Ray), Toxicroak L40 @SITRUS_BERRY (Poison Jab/Brick Break/X-Scissor/Swagger).
Trainer items: none. Source: `trdata.json index 408 party[]`, `index 409 party[]`.
Counters (DERIVED): Luxray Bite/Crunch 2× on Kadabra (Psychic); Infernape Fire 2× on Bronzor; Bronzong Psychic/Gyro Ball or Gastrodon TM26 Earthquake 2× on Toxicroak (Ground vs Poison 2×, vs Fighting 1×). Kadabra Recover → pressure.

### 4.5 Cyrus — idx 403 (early) / idx 404 (Spear Pillar final)

idx 403 — class `GALACTIC_BOSS`, trainer items `SUPER_POTION` ×2:
Murkrow L40 (Drill Peck/Night Shade/Astonish/Embargo), Golbat L40 (Poison Fang/Air Cutter/Bite/Supersonic), Sneasel L43 @SITRUS_BERRY (Slash/Ice Punch/Quick Attack/Screech).
idx 404 — class `GALACTIC_BOSS`, trainer items `SUPER_POTION`, `FULL_RESTORE`:
Honchkrow L45 (Drill Peck/Dark Pulse/Steel Wing/Embargo), Crobat L46 (Cross Poison/Air Slash/Bite/Confuse Ray), Gyarados L45 (Giga Impact/Aqua Tail/Ice Fang/Earthquake), Weavile L48 @SITRUS_BERRY (Night Slash/Ice Punch/Brick Break/X-Scissor).
Source: `trdata.json index 403 party[] / items[]`, `index 404 party[] / items[]`.
Counters (DERIVED): Luxray Electric 4× on Gyarados (Water/Flying); Infernape Fighting = **4× on Weavile** (Fighting vs Dark 2× × vs Ice 2×), Fire 2×. **Honchkrow and Crobat are Flying — Ground does 0 damage to both**; use Luxray Electric 2× on them instead of Gastrodon. Earthquake from Gyarados: Staraptor/Bronzong immune. Ice Punch/X-Scissor on Weavile threaten Roserade/Bronzong — use Infernape. Heal before Weavile; expect 1 Full Restore + 1 Super Potion.
Location: `Spear Pillar, after Dialga/Palkia` is INFERRED from L45–48 + DUAL_PLAY_PLAN Tier 7, **UNVERIFIED in decomp**.

---

## 5. Canonical data spec for B8

B8 owns `tools/plan/data/**`. Extractor output must equal the records below exactly. Fields: `index`, `name` (decomp `name` string), `badge`/`city`/`type` (boss metadata for report only), `trainer_items` (decomp `items[]`), `party` in order with `species` (strip `SPECIES_`), `level`, `moves` (strip `MOVE_`), `held_item` (`ITEM_NONE` or `<ABSENT>` where the field is missing).

Decomp `name` for every gym leader/E4/Cynthia is `{TRNAME}<Name>`; store the human part. Barry records are `class = PKMN_TRAINER_BARRY`, `name = {TRNAME}Cedric` (do not normalize to Barry in the stored record — keep raw, add a display alias).

| idx | name | badge / city | type | trainer_items |
|---|---|---|---|---|
| 246 | Roark | Coal / Oreburgh | Rock | POTION, POTION |
| 315 | Gardenia | Forest / Eterna | Grass | SUPER_POTION, SUPER_POTION |
| 317 | Maylene | Cobble / Veilstone | Fighting | HYPER_POTION, HYPER_POTION |
| 316 | Wake | Fen / Pastoria | Water | SUPER_POTION, SUPER_POTION |
| 318 | Fantina | Relic / Hearthome | Ghost | HYPER_POTION, HYPER_POTION |
| 250 | Byron | Mine / Canalave | Steel | HYPER_POTION, FULL_RESTORE |
| 319 | Candice | Icicle / Snowpoint | Ice | HYPER_POTION, FULL_RESTORE |
| 320 | Volkner | Beacon / Sunyshore | Electric | HYPER_POTION, FULL_RESTORE |
| 261 | Aaron | — / League | Bug | FULL_RESTORE, FULL_RESTORE |
| 262 | Bertha | — / League | Ground | FULL_RESTORE, FULL_RESTORE |
| 263 | Flint | — / League | Fire | FULL_RESTORE, FULL_RESTORE |
| 264 | Lucian | — / League | Psychic | FULL_RESTORE, FULL_RESTORE |
| 267 | Cynthia | Champion / League | — | FULL_RESTORE ×4 |
| 249 | Barry 1 | — / Route 203 | — | (none) |
| 472 | Barry 2 | — / Hearthome | — | (none) |
| 475 | Barry 3 | — / Pastoria | — | (none) |
| 478 | Barry 4 | — / Canalave | — | (none) |
| 481 | Barry 5 | — / Pokémon League | — | (none) |
| 295 | Mars | — / Windworks (inferred) | — | (none) |
| 406 | Jupiter | — (inferred) | — | (none) |
| 408 | Saturn | — (inferred) | — | (none) |
| 403 | Cyrus | — (inferred) | — | SUPER_POTION, SUPER_POTION |
| 404 | Cyrus | — / Spear Pillar (inferred) | — | SUPER_POTION, FULL_RESTORE |

Exact party records (one line per party member; `<ABSENT>` means the `item` key is missing):

```
246 GEODUDE 12 <ABSENT> STEALTH_ROCK,ROCK_THROW
246 ONIX 12 <ABSENT> STEALTH_ROCK,ROCK_THROW,SCREECH
246 CRANIDOS 14 <ABSENT> HEADBUTT,PURSUIT,LEER
315 CHERUBI 19 NONE GRASS_KNOT,LEECH_SEED,GROWTH,SAFEGUARD
315 TURTWIG 19 NONE GRASS_KNOT,RAZOR_LEAF,WITHDRAW,REFLECT
315 ROSERADE 22 SITRUS_BERRY GRASS_KNOT,MAGICAL_LEAF,POISON_STING,STUN_SPORE
317 MEDITITE 27 NONE DRAIN_PUNCH,CONFUSION,MEDITATE,DETECT
317 MACHOKE 27 NONE BRICK_BREAK,ROCK_TOMB,LEER,FORESIGHT
317 LUCARIO 30 SITRUS_BERRY DRAIN_PUNCH,FORCE_PALM,METAL_CLAW,BONE_RUSH
316 GYARADOS 27 NONE BRINE,DRAGON_RAGE,BITE,SWAGGER
316 QUAGSIRE 27 NONE MUD_BOMB,SLAM,MUD_SPORT,TAIL_WHIP
316 FLOATZEL 30 SITRUS_BERRY BRINE,ICE_FANG,PURSUIT,SWIFT
318 DRIFBLIM 32 NONE OMINOUS_WIND,GUST,ASTONISH,MINIMIZE
318 GENGAR 34 NONE SHADOW_CLAW,POISON_JAB,SPITE,CONFUSE_RAY
318 MISMAGIUS 36 SITRUS_BERRY SHADOW_BALL,PSYBEAM,MAGICAL_LEAF,CONFUSE_RAY
250 BRONZOR 36 NONE FLASH_CANNON,EXTRASENSORY,CONFUSE_RAY,HYPNOSIS
250 STEELIX 36 NONE GYRO_BALL,ICE_FANG,DRAGON_BREATH,SANDSTORM
250 BASTIODON 39 CHESTO_BERRY FLASH_CANNON,ANCIENT_POWER,IRON_DEFENSE,REST
319 SNOVER 38 NONE AVALANCHE,RAZOR_LEAF,INGRAIN,LEER
319 SNEASEL 38 NONE AVALANCHE,SLASH,FEINT_ATTACK,TAUNT
319 MEDICHAM 40 NONE ICE_PUNCH,FORCE_PALM,DETECT,BULK_UP
319 ABOMASNOW 42 SITRUS_BERRY AVALANCHE,WOOD_HAMMER,GRASS_WHISTLE,SWAGGER
320 RAICHU 46 NONE CHARGE_BEAM,BRICK_BREAK,THUNDER_WAVE,LIGHT_SCREEN
320 AMBIPOM 47 NONE SHOCK_WAVE,AGILITY,NASTY_PLOT,BATON_PASS
320 OCTILLERY 47 NONE CHARGE_BEAM,OCTAZOOKA,AURORA_BEAM,BULLET_SEED
320 LUXRAY 49 SITRUS_BERRY CHARGE_BEAM,THUNDER_FANG,CRUNCH,THUNDER_WAVE
261 DUSTOX 53 NONE TOXIC,BUG_BUZZ,DOUBLE_TEAM,LIGHT_SCREEN
261 BEAUTIFLY 53 NONE ENERGY_BALL,BUG_BUZZ,PSYCHIC,SHADOW_BALL
261 VESPIQUEN 54 NONE ATTACK_ORDER,DEFEND_ORDER,HEAL_ORDER,POWER_GEM
261 HERACROSS 54 NONE MEGAHORN,CLOSE_COMBAT,NIGHT_SLASH,STONE_EDGE
261 DRAPION 57 SITRUS_BERRY X_SCISSOR,CROSS_POISON,ICE_FANG,AERIAL_ACE
262 QUAGSIRE 55 NONE DIG,DOUBLE_TEAM,PROTECT,SANDSTORM
262 SUDOWOODO 56 NONE EARTHQUAKE,SUCKER_PUNCH,HAMMER_ARM,SANDSTORM
262 GOLEM 56 NONE EARTHQUAKE,GYRO_BALL,BRICK_BREAK,SANDSTORM
262 WHISCASH 55 NONE FISSURE,AQUA_TAIL,ZEN_HEADBUTT,ROCK_SLIDE
262 HIPPOWDON 59 SITRUS_BERRY EARTHQUAKE,STONE_EDGE,CRUNCH,CURSE
263 RAPIDASH 58 NONE FLARE_BLITZ,SOLAR_BEAM,BOUNCE,SUNNY_DAY
263 STEELIX 57 NONE FIRE_FANG,ROCK_TOMB,SCREECH,SUNNY_DAY
263 DRIFBLIM 58 NONE WILL_O_WISP,OMINOUS_WIND,DOUBLE_TEAM,BATON_PASS
263 LOPUNNY 57 NONE FIRE_PUNCH,CHARM,MIRROR_COAT,SUNNY_DAY
263 INFERNAPE 61 SITRUS_BERRY FLARE_BLITZ,THUNDER_PUNCH,MACH_PUNCH,EARTHQUAKE
264 MR_MIME 59 NONE PSYCHIC,THUNDERBOLT,REFLECT,LIGHT_SCREEN
264 GIRAFARIG 59 NONE PSYCHIC,SHADOW_BALL,DOUBLE_HIT,CRUNCH
264 MEDICHAM 60 NONE DRAIN_PUNCH,FIRE_PUNCH,THUNDER_PUNCH,ICE_PUNCH
264 ALAKAZAM 60 NONE PSYCHIC,ENERGY_BALL,FOCUS_BLAST,RECOVER
264 BRONZONG 63 SITRUS_BERRY PSYCHIC,GYRO_BALL,EARTHQUAKE,CALM_MIND
267 SPIRITOMB 61 NONE DARK_PULSE,PSYCHIC,SILVER_WIND,EMBARGO
267 ROSERADE 60 NONE ENERGY_BALL,SLUDGE_BOMB,SHADOW_BALL,EXTRASENSORY
267 GASTRODON 60 NONE MUDDY_WATER,EARTHQUAKE,STONE_EDGE,SLUDGE_BOMB
267 LUCARIO 63 NONE AURA_SPHERE,DRAGON_PULSE,PSYCHIC,EARTHQUAKE
267 MILOTIC 63 NONE SURF,ICE_BEAM,MIRROR_COAT,AQUA_RING
267 GARCHOMP 66 SITRUS_BERRY DRAGON_RUSH,EARTHQUAKE,BRICK_BREAK,GIGA_IMPACT
249 STARLY 7 <ABSENT> QUICK_ATTACK,GROWL
249 PIPLUP 9 <ABSENT> POUND,GROWL
472 STARLY 19 <ABSENT> WING_ATTACK,QUICK_ATTACK,ENDEAVOR,DOUBLE_TEAM
472 ROSELIA 20 <ABSENT> MEGA_DRAIN,POISON_STING,LEECH_SEED,STUN_SPORE
472 PONYTA 20 <ABSENT> EMBER,TACKLE,TAIL_WHIP,GROWL
472 PRINPLUP 21 <ABSENT> BUBBLE,PECK,METAL_CLAW,GROWL
475 STARLY 26 <ABSENT> WING_ATTACK,QUICK_ATTACK,ENDEAVOR,DOUBLE_TEAM
475 ROSELIA 25 <ABSENT> MEGA_DRAIN,POISON_STING,LEECH_SEED,MAGICAL_LEAF
475 PONYTA 25 <ABSENT> EMBER,STOMP,TAIL_WHIP,GROWL
475 PRINPLUP 28 <ABSENT> BUBBLE_BEAM,PECK,METAL_CLAW,GROWL
478 STARAVIA 31 <ABSENT> AERIAL_ACE,TAKE_DOWN,QUICK_ATTACK,DOUBLE_TEAM
478 ROSELIA 32 <ABSENT> GIGA_DRAIN,TOXIC_SPIKES,LEECH_SEED,GRASS_WHISTLE
478 HERACROSS 30 <ABSENT> BRICK_BREAK,AERIAL_ACE,NIGHT_SLASH,HORN_ATTACK
478 PONYTA 32 <ABSENT> FIRE_SPIN,TAKE_DOWN,STOMP,TAIL_WHIP
478 PRINPLUP 35 <ABSENT> BUBBLE_BEAM,AERIAL_ACE,METAL_CLAW,FURY_ATTACK
481 STARAPTOR 48 <ABSENT> CLOSE_COMBAT,AERIAL_ACE,STEEL_WING,U_TURN
481 ROSERADE 49 <ABSENT> POISON_JAB,GIGA_DRAIN,SHADOW_BALL,GRASS_WHISTLE
481 HERACROSS 50 <ABSENT> CLOSE_COMBAT,ROCK_SLIDE,NIGHT_SLASH,AERIAL_ACE
481 RAPIDASH 49 <ABSENT> FIRE_BLAST,SUNNY_DAY,BOUNCE,WILL_O_WISP
481 SNORLAX 51 <ABSENT> BODY_SLAM,CRUNCH,EARTHQUAKE,REST
481 EMPOLEON 53 <ABSENT> BRINE,AERIAL_ACE,METAL_CLAW,SHADOW_CLAW
295 ZUBAT 14 NONE BITE,LEECH_LIFE,TOXIC
295 PURUGLY 16 ORAN_BERRY FEINT_ATTACK,SCRATCH,FAKE_OUT
406 ZUBAT 18 NONE GIGA_DRAIN,WING_ATTACK,BITE
406 SKUNTANK 20 SITRUS_BERRY NIGHT_SLASH,POISON_GAS,SCREECH,SMOKESCREEN
408 KADABRA 35 NONE PSYCHIC,SHOCK_WAVE,RECOVER,EMBARGO
408 BRONZOR 35 NONE GYRO_BALL,SHADOW_BALL,ROCK_TOMB,IRON_DEFENSE
408 TOXICROAK 37 SITRUS_BERRY POISON_JAB,REVENGE,MUD_BOMB,FEINT_ATTACK
403 MURKROW 40 NONE DRILL_PECK,NIGHT_SHADE,ASTONISH,EMBARGO
403 GOLBAT 40 NONE POISON_FANG,AIR_CUTTER,BITE,SUPERSONIC
403 SNEASEL 43 SITRUS_BERRY SLASH,ICE_PUNCH,QUICK_ATTACK,SCREECH
404 HONCHKROW 45 NONE DRILL_PECK,DARK_PULSE,STEEL_WING,EMBARGO
404 CROBAT 46 NONE CROSS_POISON,AIR_SLASH,BITE,CONFUSE_RAY
404 GYARADOS 45 NONE GIGA_IMPACT,AQUA_TAIL,ICE_FANG,EARTHQUAKE
404 WEAVILE 48 SITRUS_BERRY NIGHT_SLASH,ICE_PUNCH,BRICK_BREAK,X_SCISSOR
```

`difficulty` values (AI, not level) for B8 to store verbatim if wanted: 246/315=50, 317/316=100, 318/250=150, 319/320=200, E4+Cynthia=250; Barry 249=30, 472=50, 475=80, 478=100, 481=200; Mars 295=100, Jupiter 406=100, Saturn 408=100, Cyrus 403=150 / 404=200.

---

## 6. Differences vs shared docs (for lead)

### 6.1 GAME_INFO.md §6 — exact corrections

Every species and level in §6 matches the decomp. No level/species error found. The gaps are items/moves and one count:

- Current line 104: `Elite Four (no PC between; battle items allowed; Full Restore x2 each E4 member):`
  → Corrected: `Elite Four + Champion (no PC between; battle items allowed; Full Restore x2 each E4 member; Cynthia x4):`
  Reason: `trdata.json` index 267 `items[]` has four `ITEM_FULL_RESTORE`; the current line is silent on Cynthia.
- Current line 93 header: `Gym leaders (trainer items in decomp file):`
  → Corrected: `Gym leaders (trainer items in decomp file; held items on aces; full movesets in docs/BOSSES.md):`
  Reason: no held items or moves listed anywhere in §6; B8 will need them.
- Add after the Cynthia bullet (line 110), as a new line:
  `Cynthia trainer items: 4x Full Restore (idx267 items[]). Garchomp holds Sitrus Berry (idx267 party[5].item). Boss aces hold Sitrus Berry except Roark's (no `item` field) and Byron's Bastiodon (Chesto Berry); Mars's Purugly holds Oran Berry. Source: trdata.json.`
- Current line 99 (Fantina) `Counter: Luxray Bite (Dark)... Overlevel to 36 + Hyper Potions, Bite spam. No Normal/Fighting moves vs Ghosts.`
  → Keep, but append: `Drifblim is Ghost/Flying — Electric also 2x; Staraptor is immune to Ghost STAB.`
  Reason: DERIVED type chart; not a factual error, an added counter.
- Current line 100 (Byron) `Infernape fire/fighting (avoid vs Bastiodon rock hits — ground first).`
  → Corrected: `Infernape fighting / Gastrodon ground vs Bastiodon (Fighting 4x, Ground 4x). Fire is only neutral vs Bastiodon (Rock/Steel).`
  Reason: DERIVED; prevents a bad type matchup.
- Current line 102 (Volkner) `Roserade/Bronzong neutral bulk. Octillery Water hits Gastrodon super — switch Roserade on Octillery.`
  → Corrected: `Roserade/Bronzong neutral bulk. Octillery's Aurora Beam is Ice 2x vs Roserade — switch Luxray/Infernape, not Roserade, unless Roserade is healthy.`
  Reason: `waza_tbl.json` `MOVE_AURORA_BEAM` = TYPE_ICE / 65; DERIVED 2× vs Grass.
- Current line 108 (Flint) `Roserade vs Drifblim neutral bulk.`
  → Corrected: `Luxray Electric/Dark 2x vs Drifblim; beware Will-O-Wisp (Full Heal).`
  Reason: DERIVED; Roserade is actually 0.5× on both of Drifblim's types.
- Current line 110 (Cynthia) `Garchomp → Gastrodon Ice Beam 4× (teach TM13 before League, heal first).`
  → Append: `Garchomp holds Sitrus Berry — a non-OHKO triggers a 25% heal; finish it.`
  Reason: `trdata.json` index 267 party[5].item = ITEM_SITRUS_BERRY.

### 6.2 GAME_INFO.md §5 — move-name error

- Current line 78: `Infernape ... Flare Wheel→Flare Blitz (Lv57), Close Combat (Lv36), Mach Punch early.`
  → Corrected: `Infernape ... Flame Wheel→Flare Blitz (Lv57), Close Combat (Lv36), Mach Punch early.`
  Reason: `waza_tbl.json` contains `MOVE_FLAME_WHEEL`; **`MOVE_FLARE_WHEEL` does not exist** in the 471-move table. "Flare Wheel" is not a Pokémon move.
- Same typo in DUAL_PLAY_PLAN.md §3 line 60: `Flare Wheel / Flare Blitz` → `Flame Wheel / Flare Blitz`.

### 6.3 DUAL_PLAY_PLAN.md §6

- Line 121 header `Boss counter sheet [values from decomp trdata; Agent B verifies]` — verified: all species/levels correct. Append `See docs/BOSSES.md for items/movesets and B8's canonical records.`
- Line 131 `Galactic bosses / Cyrus / Barry: use get_state.battle types and prize type matchups; heal before each.` → replace with: `Barry/Cyrus/Galactic teams are in docs/BOSSES.md §3–4. Barry 5 at League is idx481 (Staraptor 48, Roserade 49, Heracross 50, Rapidash 49, Snorlax 51, Empoleon 53).`
- The plan's Barry list (Route 203 / Canalave / League) omits **Hearthome (idx472)** and **Pastoria (idx475)**. There are 5 story Barry fights, not 3. Add them to Tier 4 (Pastoria) and Tier 2/4 (Hearthome) checkpoints; heal before each.

---

## 7. Remaining UNVERIFIED

- Barry battle **locations**: decomp `trdata.json` has no location/event field; pairing index→battle name comes from Bulbapedia (web cross-check), not decomp. Teams/levels VERIFIED; locations UNVERIFIED in decomp.
- Galactic commander/Cyrus **locations**: no event→trainer-index map in decomp files inspected (script `.naix` is binary). INFERRED by level band + shared plan. `Mars idx295 = Windworks` and `Cyrus idx404 = Spear Pillar` are inferences, not decomp facts.
- Which Barry variant spawns for our run: game rule "rival picks type-advantage starter" is Bulbapedia knowledge (UNVERIFIED in decomp). We use the Piplup-ace variants; all three variants per battle are VERIFIED in decomp.
- `difficulty` field semantics: name suggests AI parameter; its exact use in `tr_ai` was not disassembled. Do not treat as verified AI behavior beyond "not a level".
- Learn levels for our team's moves (e.g. Brave Bird Lv49, Close Combat Lv53, Ice Beam TM13) were **not** checked against decomp learnset data (`waza` / `personal.json` `tms`/`hms` only lists TM compatibility, not level-up). Those plan claims remain UNVERIFIED by B2.
- Retail ROM not inspected. All boss data here is decomp-derived; a ROM cross-check was out of scope (no emulator/ports per task).

## 8. Ponytail close

Used existing decomp JSON as-is; no new parser file, no new dependencies, no editors outside `docs/BOSSES.md`. Did not check: disassembly of `difficulty` AI use, level-up learnsets, retail ROM bytes. Risk: Barry/Galactic location labels rest on web/level inference, not decomp — treat them as UNVERIFIED at the tabletop.
