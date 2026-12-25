# Walkthrough — Endgame: 4 badges → Hall of Fame (Diamond & Pearl)

Consolidated one-page walkthrough for the rest of the game, for both ROMs.
Compiled 2026-12-22 from `docs/ROUTE.md`, `docs/PUZZLES.md`, `docs/BOSSES.md`,
`docs/DUAL_PLAY_PLAN.md` (Tiers 4–8), `docs/GAME_INFO.md`, `docs/ITEMS.md`, `docs/TEAM.md`.
Same route for Diamond and Pearl; the only version split is the Spear Pillar legendary.

## 0. Where both games stand (2026-12-22)

- Badges: **Coal, Forest, Cobble, Fen — 4/8**. Location: Route 214 grass (farming) / Veilstone PC.
- Diamond: INFERNAPE 55, MEDITITE 36, CHINGLING 36, BIBAREL 36, PONYTA 33 — ₽37,372
- Pearl: INFERNAPE 56, BIBAREL 40, GRAVELER 38, MEDICHAM 37, PONYTA 36 — ₽26,448
- Not started yet: Celestic / HM03 Surf, Fantina (Relic), Byron (Mine), Candice (Icicle),
  Volkner (Beacon), lakes, Galactic HQ, Spear Pillar, Victory Road, Elite Four, Cynthia.

## 1. Order of play — do not reorder

| Tier | Steps | Checkpoint |
|---|---|---|
| 4 | Eterna → **Route 211 east** → Celestic (do NOT use R210 north: Psyduck blockade, needs SecretPotion; Defog is optional) → Celestic Ruins grunt + mural → Old Charm → grandma → **HM03 Surf** → Hearthome: heal, **Barry 2 (idx472)**, **Fantina** → **Relic Badge → Surf usable** | Hearthome PC after Relic |
| 5 | Fly Jubilife → Route 218 (Surf) → Canalave: **Barry 4 (idx478) on drawbridge** → **Byron** → **Mine Badge → Strength usable** → **Canalave Library top floor** (Rowan/Barry/Dawn, Lake Valor bomb = gate for all lakes) | Canalave PC after Mine and after Library |
| 6 | Route 216 → Route 217 (**HM08 Rock Climb** pickup) → Snowpoint → **Candice** → **Icicle Badge → Rock Climb usable** → backtrack R216 for **TM13 Ice Beam** (east of Skier Andrea) | Snowpoint PC after Icicle and after Ice Beam |
| 7 | Lakes **Valor (Saturn) → Verity (Mars/Dawn) → Acuity (Jupiter)** → Veilstone: grunt drops **Storage Key** → Warehouse B2F grunts → **Galactic Key** → HQ 4F **Cyrus** → **Saturn** → free guardians → Mt. Coronet (Surf + Strength + Rock Smash + Rock Climb) → **Spear Pillar: grunts → Mars & Jupiter (with Barry) → Cyrus → Dialga (D) / Palkia (P) Lv47** | save before Mars/Jupiter; after Cyrus + legendary |
| 8 | Route 222 → Sunyshore: **talk Flint → Vista Lighthouse → talk Volkner** → return → **Volkner** → **Beacon Badge** → Jasmine on north beach → **HM07 Waterfall** → Route 223 (Surf + Waterfall) → **Victory Road** (Surf, Strength, Rock Smash, Waterfall, Rock Climb, Bicycle) → League castle **Barry 5 (idx481)** → League PC → Aaron → Bertha → Flint → Lucian → Cynthia → **Hall of Fame** | after Beacon; League PC before E4; final save after HoF |

Route 224 is postgame — never needed. No heal between Elite Four members.

### Travel notes — Hearthome → Eterna (backtrack route)

Hearthome City → **Route 208** (west) → **Route 207** (north-west, past Mt. Coronet west door) →
Jubilife City → **Route 204** (north) → **Ravaged Path** (Cut) → Floaroma Town →
**Route 205** (north) → Eterna City.

- Cut is needed for Ravaged Path once per direction (held: Forest Badge).
- Route 207 — Mt. Coronet west entrance is *not* usable yet (needs Strength/Rock Smash;
  use the Hearthome-side path and go round via Jubilife).
- Hearthome ↔ Eterna also works via Route 209 → Solaceon → Route 210 (south) → Route 215,
  but the 208→207→Jubilife→204→Ravaged Path→Floaroma→205→Eterna line above is the
  consistent one for both games.

## 2. The last four gyms

### Gym 5 — Hearthome: Fantina (Ghost) — Relic Badge — target Lv36
- **Opens only after** the Celestic HM03 Surf event (first-visit Contest Hall step already done).
- Team: Drifblim 32, Gengar 34, Mismagius 36 (Sitrus).
- **Puzzle — 5-floor math quiz, 4 doors** (answers decomp-verified, `narc_0100.h:9`, `0101.h:9`,
  `0102.h:9`, `0103.h:9`):

  | Floor | Question | Answer | Door |
  |---|---|---|---|
  | 1 | 3 + 5 + 7 | 15 | **right** |
  | 2 | 12 + 28 | 40 | **middle / up** |
  | 3 | 3 × 13 | 39 | **left** |
  | 4 | the first room's answer | 15 | **right** |

  Correct door → elevator up; wrong door → trainer battle, then retry the same floor.
- Counter: **Luxray Bite/Crunch** (Dark 2× on all three); **never Normal/Fighting vs Ghosts**;
  Staraptor is immune to Ghost STAB; Full Heal for Confuse Ray.
- Weakness to exploit: her whole team is Ghost — Dark/Electric (Drifblim) only.

### Gym 6 — Canalave: Byron (Steel) — Mine Badge — target Lv39
- **Pre-step:** beat **Barry 4** (idx478) on the Canalave drawbridge first.
- Team: Bronzor 36, Steelix 36, Bastiodon 39 (Chesto + Rest).
- **Puzzle — lifts + moving platforms, 13 rides (not minecarts)** — full step list `docs/PUZZLES.md` §3.6:
  1. 1F: beat Black Belt Ricky; **easternmost of four yellow lifts** up to 2F.
  2. 2F: SE, next lift **down** to 1F; beat Ace Trainer Cesar; **western lift up** to 2F.
  3. 2F: moving platform **west** → next lift up to 3F.
  4. 3F: platform **north**; beat Worker Gerardo; **east** across two platforms; beat Black Belt David.
  5. South over two more platforms; lift near east wall **down** to 2F.
  6. 2F: beat Ace Trainer Breanna; next lift **down** to 1F.
  7. 1F: west to the **red lift** → top floor → Byron.
- Counter: Infernape Fire 2× vs Bronzor/Steelix; **Bastiodon: Infernape Fighting 4× (Close Combat)
  or Gastrodon Earthquake 4× — Fire is only neutral**; Full Heal for Hypnosis/Confuse Ray.
- Prize TM91 Flash Cannon (Bronzong-compatible).

### Gym 7 — Snowpoint: Candice (Ice) — Icicle Badge — target Lv42
- Team: Snover 38, Sneasel 38, Medicham 40, Abomasnow 42 (Sitrus).
- **Puzzle — ice slides:** slide until wall / snow patch / snowball / trainer; only high-speed
  slides off ramps break snowballs — full step list `docs/PUZZLES.md` §3.7.
- Counter: Infernape Fire **4× Snover/Abomasnow, 2× Sneasel**; Staraptor Flying 2× Medicham
  (watch Ice Punch); Full Heal for Grass Whistle; Avalanche doubles after damage.
- After badge: Rock Climb usable → backtrack R216 for **TM13 Ice Beam** (teach Gastrodon).

### Gym 8 — Sunyshore: Volkner (Electric) — Beacon Badge — target Lv49
- **Pre-step:** talk Flint outside gym → **Vista Lighthouse** elevator → observation deck →
  **talk Volkner** → return to gym (Flint leaves the door).
- Team: Raichu 46, Ambipom 47, Octillery 47, Luxray 49 (Sitrus).
- **Puzzle — gear switches, 3 rooms: blue = 90° CW, green = 90° CCW, red = 180°** —
  step list `docs/PUZZLES.md` §3.8:
  1. Room 1: **east green once, west green once**; beat School Kid Tiera → Room 2.
  2. Room 2: **south blue ×3**; SW stairway, cross gear; beat School Kid Forrest (NE).
  3. Room 2: **north blue once, then green**; beat Guitarist Jerry; east stairway → Poké Kid Meghan → Room 3.
  4. Room 3: **east red once, west red once**; beat Ace Trainer Destiny.
  5. West wall: beat Guitarist Preston (NW); **NW green ×2, east blue**.
  6. Stairway down: Ace Trainer Zachery; pass Guitarist Lonnie.
  7. **East red once**; east wall → Volkner.
- Counter: **Gastrodon Ground (immune to Electric)**; **do NOT put Roserade in vs Octillery
  (Aurora Beam Ice 2×)**; Ambipom Nasty Plot + Baton Pass → switch Gastrodon in on the pass.

## 3. HM → badge gate (decomp `field_move.c`, `include/constants/badge.h`)

| HM | Usable after | Move |
|---|---|---|
| HM06 Rock Smash | Coal (held) | ✓ |
| HM01 Cut | Forest (held) | ✓ |
| HM02 Fly | Cobble (held) | ✓ |
| HM05 Defog | Fen (held) | ✓ |
| HM03 Surf | **Relic** (Fantina) | next |
| HM04 Strength | **Mine** (Byron) | held, unusable until then |
| HM08 Rock Climb | **Icicle** (Candice) | picked up R217 |
| HM07 Waterfall | **Beacon** (Volkner) | from Jasmine after badge |

## 4. Spear Pillar — exact event order

grunt double battle → **Mars & Jupiter multi battle with Barry** → **Cyrus**
→ **Dialga (Diamond) / Palkia (Pearl) Lv47**. Save on the overworld tile before the pillar;
no Escape Rope mid-event. Catch is optional — knocking it out advances the story.

## 5. Elite Four + Cynthia (entry Lv61-63)

- Aaron (Bug): Dustox 53, Beautifly 53, Vespiquen 54, Heracross 54, Drapion 57 (Sitrus)
- Bertha (Ground): Quagsire 55, Sudowoodo 56, Golem 56, Whiscash 55, Hippowdon 59 (Sitrus)
- Flint (Fire): Rapidash 58, Steelix 57, Drifblim 58, Lopunny 57, Infernape 61 (Sitrus)
- Lucian (Psychic): Mr. Mime 59, Medicham 60, Alakazam 60, Girafarig 62, Bronzong 63 (Sitrus)
- Cynthia: Spiritomb 61, Roserade 60, Gastrodon 60, Lucario 63, Milotic 63, Garchomp 66 (Sitrus)
  — **4 Full Restores**; Garchomp → Gastrodon Ice Beam 4×; heal to full before Garchomp.
- Every E4 member holds 2 Full Restores. No PC inside — heal/stock at League PC first.
- Full movesets/counters: `docs/BOSSES.md` §1.5–1.8, §2; `docs/DUAL_PLAY_PLAN.md` §6.

## 6. Sources

- Local: `docs/ROUTE.md`, `docs/PUZZLES.md`, `docs/BOSSES.md`, `docs/DUAL_PLAY_PLAN.md`,
  `docs/GAME_INFO.md`, `docs/ITEMS.md`, `docs/TEAM.md`, `walkthroughs.md`.
- Web walkthrough (Bulbapedia, D/P Parts 13–21):
  https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl
  (Part 13 Hearthome/Fantina · Part 14 Canalave/Byron · Part 16 Snowpoint/Candice ·
  Part 17 lakes/HQ · Part 18 Spear Pillar · Part 19 Sunyshore/Volkner · Part 20 Victory Road ·
  Part 21 Elite Four/Cynthia)
- Decomp: `tools/pokediamond/arm9/src/field_move.c`, `files/msgdata/msg/narc_0100-0103.h`,
  `files/poketool/trainer/trdata.json`.
