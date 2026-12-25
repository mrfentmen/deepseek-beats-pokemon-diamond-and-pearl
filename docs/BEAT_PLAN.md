# Pokémon Diamond / Pearl — Agent Beat Plan

Goal: **8 badges → lakes/Galactic HQ → Spear Pillar (Mars/Jupiter → Cyrus → Dialga/Palkia) → Volkner → Victory Road → Elite Four → Cynthia → Hall of Fame.** Exact Cyrus-vs-legendary order is WEB-contested; trust `state.battle` live.
Post-game (Battle Tower, Pal Park, Stark Mountain, optional legendaries): out of scope unless user asks.
Facts/HM gates/teams: `GAME_INFO.md`. Driver rules below apply every stage.

## Driver rules (every stage, no exceptions)

1. **Profiler first:** new game → naming → `set_options{text_speed:fast, battle_scene:off, battle_style:set}`. Verify in `get_state.options` and the `set_options` entry in `get_state.actions` (`fast = now`, `off = now`, `set = now`). Re-apply after soft reset/new run (`tools/dp_bot.py:602-640`).
2. **Loop:** `settle()` dialogue/yes-no/move-learn → if `battle_command` → `auto_battle()` (type-score moves, heal at ≤42% HP, switch fainted) → if overworld → `go_to(next named target, avoid_tall_grass=true)` → on `INTERRUPTED`, read `screen.kind`, settle/fight, retry same target. Never blind-retry inside battle/menu.
3. **Targets from state only:** use `get_state.actions` person/item/warp ids. Coordinates only when reader map gives absolute x/y for current map. Named-map `go_to` preferred.
4. **Heal+save rhythm:** Pokémon Center heal at every town arrival; `save_game` only on overworld, after: starter chosen, each badge, each HM taught, each new party member, Spear Pillar save-point, League entrance. Copy save to `evidence/{diamond,pearl}/` with a stage tag. Verified save paths: `.harness/diamond-data/saves/Pokemon - Diamond Version (USA) (Rev 5).dsv` and `.harness/pearl-data/saves/Pokemon - Pearl Version (USA) (Rev 5).dsv` (re-check at first live save).
5. **EXP spots only:** route trainers once → Vs. Seeker loops beside PC if under level target for next boss (GAME_INFO §5 targets). No wild-grass grinding, no honey/Underground/contest/Drifloon-Friday waits.
6. **HM discipline:** teach HM only at stage listed, check move slot cost vs next boss counter first. Bibarel helper early, deposit when replaced.
7. **Stuck rule:** same `go_to` fails 3× with no position/dialogue change → stop, screenshot, LLM re-plans from screenshot+state (fallback draw). Do not loop forever (Claude Mt. Moon failure mode).

## Team reminders

Infernape / Staraptor (Fly + Defog) / Luxray / Gastrodon (Surf, TM26 Earthquake, Ice Beam TM13 before League) / Roserade / Bronzong. Helper Bibarel early (Rock Smash, Cut, Strength — **not Defog**). Catch list with stages below; skip optional catches.

---

## Stage 0 — Twinleaf → Lake Verity → Sandgem → Jubilife → Oreburgh (badge 1)

- [ ] New game, name player + rival (any names; record in notes). Prof Rowan intro → title → naming keyboard.
- [ ] Twinleaf: talk rival-at-home event → Lake Verity: pick **Chimchar** from briefcase → auto Starly battle → Rowan allows keeping it.
- [ ] Sandgem Town → Rowan lab (**Pokédex**). Route 201 north. **Pokétch comes from 3 Jubilife clown Coupons → Pokétch Co. President**, not a Rowan coupon (WEB).
- [ ] South Route 201 → 202: Dawn catching tutorial → buy Poké Balls. Catch **Starly** (Route 201/202), **Bidoof** (helper), **Shinx** (Route 203 — do later grass if needed this stage).
- [ ] Jubilife City: 3 clowns → 3 Coupons → Pokétch Co. President → **Pokétch**. TV station gives Fashion Case/mask only; **Vs. Seeker is from Dawn/Lucas on Route 207 after Forest badge + Bicycle** (WEB), not here. Heal/save.
- [ ] Route 203: **Barry battle 1** (his Piplup line if Chimchar picked; team ~Lv5-7). Heal at Jubilife PC after.
- [ ] Oreburgh Gate: Hiker → **HM06 Rock Smash** (teach Bibarel helper or Infernape if slot free; usable after Coal).
- [ ] Oreburgh Mine: find Roark, talk (gym unlock). Route trainers to Lv 12-13, catch **Budew** Route 204 daytime if slot (Roserade line) and **Shellos** Route 205 later.
- [ ] **Oreburgh Gym — Roark** (Geodude 12, Onix 12, Cranidos 14): Water/Grass/Fighting moves. → **Coal Badge**, TM76. Rock Smash usable. Save.

## Stage 1 — Floaroma → Valley Windworks → Eterna Forest → Eterna (badge 2)

- [ ] Route 204 south → Floaroma Town → Floaroma Meadow: talk Honey Man → **Works Key**; Galactic grunt scene. Heal/save. (**Windworks belongs BEFORE Gardenia** — the old Stage 2 ordering was wrong.)
- [ ] Valley Windworks: grunt battle (Mars, WEB), rescue workers; skip Drifloon. Backtrack via Route 205/204.
- [ ] Route 204 north → Eterna Forest: Cheryl partner segment (follow Cheryl; she heals team after forest exit). Forest exit heals — do not fight Cheryl segment with low HP party.
- [ ] Eterna City: PC heal/save. **Galactic Eterna Building is AFTER Gardenia** (needs Forest badge/Cut; gives Bicycle). Get **HM01 Cut** from Cynthia here.
- [ ] Catch **Budew** (Route 204, daytime) if not yet; friendship day-level → Roserade soon.
- [ ] Trainers to Lv 20-22 (Staraptor flying moves vs grass).
- [ ] **Eterna Gym — Gardenia** (Cherubi 19, Turtwig 19, Roserade 22): hidden trainers first (PUZZLES.md §3.2), then Infernape Flame Wheel, Staraptor flying. Answers Gardenia's plant riddles from her hints. → **Forest Badge**, TM86 Grass Knot. Cut usable. Save.
- [ ] After badge: Galactic Eterna Building → Jupiter → **Bicycle** (mandatory for Route 206/Cycling Road).

## Stage 2 — Route 206 → Route 209 → Solaceon → Veilstone (badge 3)

- [ ] Cycling Road Route 206: **Bicycle mandatory** (from Eterna Galactic Building). Catch **Bronzor** here (Route 206 / Wayward Cave / Mt. Coronet / Turnback Cave — not Route 209/210). Windworks already done in Stage 1.
- [ ] Floaroma Town/Meadow: story grunt beat; north Route 205 → catch **Shellos** (either side), **Buizel** optional.
- [ ] Ravaged Path west Route 204 (Rock Smash rocks, Coal badge now allows): shortcut to Route 206 — take if `go_to` supports smash rocks.
- [ ] Route 209: **Lost Tower** top floor → **HM04 Strength** (hold, usable after Byron). Bronzor catch already covered on Route 206.
- [ ] Route 210 south → Solaceon Town: PC heal/save (Day Care skip). Ruins skip.
- [ ] Route 215 west → Veilstone City. Dept. Store: buy repels/potions. **TM13 Ice Beam is NOT sold here** (DECOMP `scrcmd_mart.c` TM arrays) — get it for 10,000 Game Corner coins (`scrcmd_prizes.c:23`) or as a Route 216 tile east of Skier Andrea after Rock Climb (WEB); teach before League.
- [ ] **Veilstone Gym — Maylene** (Meditite 27, Machoke 27, Lucario 30): Staraptor flying moves, level 29-30. → **Cobble Badge**, TM60. Fly usable.
- [ ] Galactic Warehouse (Veilstone, after badge): beat 2 grunts → inside **HM02 Fly** (teach Staraptor).
- [ ] Barry battle at Hearthome? No — next Barry is Hearthome approach later. Heal/save Veilstone.

## Stage 3 — Route 214 → Valor Lakefront → Pastoria (badge 4)

- [ ] Route 214 → Ruin Maniac Cave skip (optional item cave, no story item needed).
- [ ] Valor Lakefront hotel: story rest scene. Route 213 south → Pastoria City PC heal/save. **Barry battle (idx475)** — heal before; 5 Barry fights total (249/472/475/478/481), see `docs/BOSSES.md` §3.
- [ ] Great Marsh: man gives **HM05 Defog**. Enter safari only to get Defog if man is inside gate segment reader supports; otherwise screenshot fallback for that NPC talk. Exit immediately. **Teach Defog to Staraptor only — Bibarel cannot learn it** (`Bibarel hms[]=[1,3,4,6,7,8]` (has Rock Climb 8, lacks only Defog 5)).
- [ ] **Pastoria Gym — Crasher Wake** (Gyarados 27, Quagsire 27, Floatzel 30): Luxray electric vs Gyarados/Floatzel, Roserade grass vs Quagsire, Lv 30. → **Fen Badge**, TM55. Defog usable. Save.

## Stage 4 — Route 212 → Celestic → Hearthome (badge 5)

- [ ] Route 212 north: Pokemon Mansion side beat only if `go_to` routes past. **Route 210 north is gated by Psyduck → Cynthia's Secret Medicine → Old Charm chain; Defog only clears fog.** Prefer Eterna → Route 211 into Celestic (WEB — script data binary).
- [ ] Celestic Town: Old Charm from Cynthia on Route 210 after curing Psyduck → grunt at ruins → mural → Cynthia's grandmother → **HM03 Surf** (teach Gastrodon). **Surf not usable until Fantina/Relic badge** (`field_move.c:265`) — `go_to` must not attempt surf routes pre-Relics.
- [ ] Fly to Veilstone → Route 209 south → Solaceon → Route 210 north alternative if Fly target map missing; or walk Hearthome approach per reader map.
- [ ] Hearthome City: **first visit MUST talk to Fantina outside the Contest Hall and ENTER the hall** — this opens Route 209 (DECOMP msgdata narc_0098.h:15-16, narc_0100.h:15-19). Second visit may skip. **Barry battle** (idx472; his team ~Lv30+ — heal full at PC first).
- [ ] Train Shinx/Luxray Bite ready; team Lv 34-36 before gym.
- [ ] **Hearthome Gym — Fantina** (Drifblim 32, Gengar 34, Mismagius 36): math doors DECOMP-VERIFIED answers right/middle/left/right = 15/40/39/15 (`msgdata narc_0100-0103.h:9`). Luxray Bite/Crunch (Dark 2× vs Drifblim/Gengar), Hyper Potions ready, never Normal/Fighting. → **Relic Badge**, TM65. **Surf usable now.** Save.

## Stage 5 — Jubilife → Route 218 → Canalave → Iron Island side (badge 6)

- [ ] Fly/walk Jubilife → Route 218 (Surf beach segment, Relic badge now passes gate).
- [ ] Canalave City PC heal/save. **Barry battle Canalave** (idx478; heal before). Canalave Library event after Byron → Lake Valor bomb report.
- [ ] Iron Island: story segment with Riley; Riolu egg **optional** — take only if reader handles egg hatch party slot cleanly, else skip (Bronzong plan stands without it). Do not grind island.
- [ ] Byron gym puzzle is **lifts + moving platforms (13-ride route), not minecarts** — follow PUZZLES.md §3.6 with screenshot fallback if the reader puzzle solver is missing.
- [ ] **Canalave Gym — Byron** (Bronzor 36, Steelix 36, Bastiodon 39): Gastrodon TM26 Earthquake lead, Infernape vs Bronzor only. Lv 39. → **Mine Badge**, TM91. Strength usable (teach Bronzong/Bibarel). Save.
- [ ] Canalave house south of PC: Move Deleter — only if an HM blocks a needed boss move later.

## Stage 6 — Snowpoint approach → Candice (badge 7)

- [ ] Route 211 → Mt. Coronet north (Strength) → Route 216/217 (snow — no level gate). **HM08 Rock Climb** Route 217 item pickup (teach later after badge; usable only post Candice). **TM13 Ice Beam** is a Route 216 field tile (WEB) — backtrack now that Rock Climb is obtainable, or use Game Corner coins.
- [ ] Snowpoint City PC heal/save.
- [ ] **Snowpoint Gym — Candice** (Snover 38, Sneasel 38, Medicham 40, Abomasnow 42): sliding ice puzzle (screenshot fallback if no solver; slide stops at walls — plan each slide from state position). Infernape fire/fighting sweep. Lv 42-44. → **Icicle Badge**, TM72. Rock Climb usable. Save.

## Stage 7 — Lakes Valor → Verity → Acuity → Galactic HQ Veilstone → Spear Pillar (story climax)

- [ ] Lakes in order: **Valor — Saturn / Azelf** (bombed lake), **Verity — Mars / Mesprit**, **Acuity — Jupiter / Uxie** (Route 217 east, Rock Climb wall). Story interact, no catch. Canonical order Valor → Verity → Acuity (WEB: Bulbapedia DP Part 15).
- [ ] Fly Veilstone → Galactic Warehouse → HQ entrance (Galactic Key from story path): HQ 4F office **Cyrus** → 4F lab **Saturn** → free the lake guardians (Cyrus gives a Master Ball — verify in `bag[]`). Jupiter was fought in the Eterna Galactic Building and appears at Lake Acuity, not HQ. Chain: Storage Key → Warehouse B2F → Galactic Key → HQ. Heal at Veilstone PC between floors if reader returns to field.
- [ ] Lakes in order: **Valor — Saturn, guardian Azelf** (bombed lake); **Verity — Mars, guardian Mesprit**; **Acuity — Jupiter, guardian Uxie**. Guardians are sightings, no catch needed.
- [ ] Heal full + save at nearest PC. Buy Ultra Balls (20+) + revives before Mt. Coronet south.
- [ ] Mt. Coronet south → Spear Pillar: **Mars + Jupiter (with Barry) → Cyrus → Dialga Lv47 (Diamond) / Palkia Lv47 (Pearl)** (WEB — old docs reversed Cyrus). Save immediately before the legendary (in-game save at pillar approach overworld tile). Weaken to red + status if catch attempted; defeating progresses story identically. Do not use Master Ball unless bag actually contains one (verify in `bag[]`).
- [ ] Cyrus battle comes BEFORE the legendary. Heal/revive after each phase, save after.

## Stage 8 — Sunyshore (badge 8) → Victory Road

- [ ] Route 222 east → Sunyshore City. **Talk Volkner at Vista Lighthouse (elevator to observation deck) first** to open the gym; PC heal/save.
- [ ] **Talk to Volkner at Vista Lighthouse first** to open the gym. Gear puzzle: blue 90° CW / green 90° CCW / red 180° (PUZZLES.md §3.8); screenshot fallback if no solver, note gear positions from state.
- [ ] **Sunyshore Gym — Volkner** (Raichu 46, Ambipom 47, Octillery 47, Luxray 49): Gastrodon ground lead vs Electric (immune to Charge Beam); **Octillery Aurora Beam is Ice 2× vs Roserade** — use Luxray/Infernape instead. Lv 49-50. → **Beacon Badge**, TM57.
- [ ] Jasmine on Sunyshore beach → **HM07 Waterfall** (teach Gastrodon). Save.
- [ ] Route 223 Surf + Waterfall → Pokémon League (Route 224 is **post-game**, not the path). Victory Road requires Surf, Strength, Rock Smash, Waterfall, Rock Climb. Heal at League PC. **Barry final battle** (idx481) at entrance after Victory Road (Lv ~55 team, heal full **before** trigger tile).

## Stage 9 — Elite Four + Champion (no heal between battles)

- [ ] League PC: heal, **teach TM13 Ice Beam to Gastrodon** now if not taught, stock 15 Hyper/Full Restore, 10 Revive, antidotes, Full Heals. Save + copy `evidence/` backup.
- [ ] Aaron (Dustox 53, Beautifly 53, Vespiquen 54, Heracross 54, Drapion 57): Staraptor flying / Infernape fire.
- [ ] Bertha (Quagsire 55, Sudowoodo 56, Golem 56, Whiscash 55, Hippowdon 59): Roserade grass / Gastrodon water.
- [ ] Flint (Rapidash 58, Steelix 57, Drifblim 58, Lopunny 57, Infernape 61): Gastrodon water/ground.
- [ ] Lucian (Mr. Mime 59, Girafarig 59, Medicham 60, Alakazam 60, Bronzong 63): Luxray Bite / Bronzong steel.
- [ ] **Champion Cynthia** (Spiritomb 61, Roserade 60, Gastrodon 60, Lucario 63, Milotic 63, Garchomp 66): Spiritomb → Gastrodon neutral shell game with potions; Roserade → Infernape fire; Gastrodon → Roserade grass; Lucario → Gastrodon TM26 Earthquake; Milotic → Roserade/Luxray; Garchomp → **Gastrodon Ice Beam ×4, heal first, do not let Garchomp setup Swords Dance** (attack immediately).
- [ ] Win → Hall of Fame + credits. In-game save. Copy final save to `evidence/`, log badges/playtime in notes.

## Backup rules

- Black out = back to last PC, money loss only (banked savings safe). Heal, reload stage target, do not save-state rewind.
- Gym locked = missing prerequisite in GAME_INFO §4/§7 (Roark mine scene; Eterna Galactic Building needs Forest badge; Fantina needs Celestic/Surf event; Volkner needs Vista Lighthouse talk). Strength is unlocked **by** Mine badge, not a gate to Byron.
- Route 210 north blocked = Secret Medicine + Old Charm chain (Psyduck/Cynthia/Celestic), not Defog; Defog only clears fog. Go Eterna → Route 211. Great Marsh Defog (Stage 3) still needed for fog. (WEB.)
- Surf route refused = Relic badge missing (Stage 4 must finish before Stage 5 surf segments).
