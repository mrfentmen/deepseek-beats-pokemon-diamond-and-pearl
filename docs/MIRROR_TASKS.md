# Mirror task list — everything from here to both Halls of Fame

Dec 20, 2026 — Buffy. Companion to `docs/MIRROR_PLAN.md`.
Sources: muse spec *Mirror mode* + `docs/DUAL_PLAY_PLAN.md` tiers 1–8 + `docs/CHECKLIST.md` + `docs/ROUTE.md` +
`docs/BOSSES.md` + `docs/TEAM.md` + `docs/ITEMS.md` + `docs/PUZZLES.md` + `.harness/reader-progress.md`.

Legend: `[!]` blocker now · `[ ]` open · `[~]` optional · `[x]` done with evidence on disk.
Size: S ≤ 1 h · M 1–3 h · L 3–6 h.
**Reader tasks are Diamond-first**: live proof on Diamond only; Pearl runs the same jar and only its
mirror keys are trusted (see `MIRROR_PLAN.md §2`).

---

## 0. Done already (so this list is "what's left")

- [x] Reader live on both ROMs with typed actions: `go_to`, `interact`, `step`, `attack` (single battle),
  `run`, PC nurse `heal`, `buy`, `teach`/`learn_move`, `save_game`, `continue_game`, `set_options`,
  `choose_starter`, `advance_dialogue`/`choose`, `enter_text`.
  Evidence: ledger `.harness/reader-progress.md`; `.harness/agent-reports/a24-verify-*.md`.
- [x] Both games: Coal badge, TM76 in bag, HM06 Rock Smash taught, ₽4812 (D) / ₽4564 (P).
- [x] Muse checks 1–5 evidence (except badge screenshot + a clean re-run) — `MIRROR_PLAN.md §8`.
- [x] Jar shipped `8854ffad…` (19:06); staged `58589be7…` (19:45; Eterna Gym puzzle state).

---

## A. Mirror core — build once (M-*, est 2–4 h total)

| ID | Task | Size | State |
|---|---|---|---|
| M-1 | `mirror.py read`: `get_state detail=full` on diamond + pearl; print both fingerprints | S | [ ] |
| M-2 | `compare(a,b)`: strict keys (map, x, y, facing, screen.kind, badges, team species/levels) + tolerant (HP in battle, money, bag, exp, PP); ignore max-stat/nature/IV differences | S | [ ] |
| M-3 | Classifier IN_SYNC / DESYNC / BLOCKED + "freeze ahead" flag (no action to the ahead game until IN_SYNC) | S | [ ] |
| M-4 | `broadcast(action)`: same JSON action + reasoning to both; one decision record with both executions (`ok`, `performed`, `error`, `screen`) | S | [ ] |
| M-5 | `correct(side, reason, actions)`: act on ONE game only; bounded; refuses to end without re-compare; logged as correction | S | [ ] |
| M-6 | Shared action log `docs/action-log.jsonl` — append-only, timestamped, game-tagged, one line per decision, never rewritten; seq numbers | S | [ ] |
| M-7 | State writer: `diamond-state.md` + `pearl-state.md` from each game's own state (team, HP, badges, location, money/bag, open goals) | S | [ ] |
| M-8 | Screenshot helper `shot(side, label)` → `evidence/<game>/shots/<stamp>_<label>.png` (labeled) | S | [ ] |
| M-9 | Checkpoint helper: `save_game` both → copy `.dsv` to `evidence/<game>/<UTC>/`; state snapshot + log line | S | [ ] |
| M-10 | Timeout handling: act can run minutes; on timeout re-read state (never blind retry); log verdict; surface `previous_calls` / `messages_repeated` | S | [ ] |
| M-11 | Block macros: named short scripts per tier (walk, talk, choose, battle policy), targets only from `state.actions` | M | [ ] |
| M-12 | Stop conditions coded: cross-talk, read-vs-screen disagreement, soft-lock (no state change after N acts), save corruption | S | [ ] |

## B. Reader — Diamond-first (R-*, the "reader for one game")

| ID | Task | Size | State |
|---|---|---|---|
| **R-1** | **Doubles target-select live read (DP) — BLOCKER NOW.** Live in the Jubilife Grunt battle the screen reads `battle / awaiting:animation`; the screenshot is the target list (WURMPLE / ZUBAT / TURTWIG / CANCEL). Source has `targetScreen()` → `Screen.TargetSelect` (`DiamondPartyBagBattle.kt:555-597`) and `BattleRecipes.kt:154` handles it, but the live path never reaches it. Fix: `get_state.screen.kind = target_select` with entries + cursor; `attack move:N target:…` completes the turn. Fixture test + live on diamond (Pearl mirror reads confirm). | M | [!] |
| R-2 | Doubles flow: target choice → turn runs; spread moves (`target:all`); own second Pokémon command (`battle_command.actor` = right); partner-AI doubles (Cheryl in Eterna Forest, Barry at Spear Pillar) | M | [ ] |
| R-3 | Catch flow: battle bag → Poké Balls pocket → ball → target → shakes → caught / broke free; caught mon lands in party or box; `keep_battling` if the battle goes on. Needed for Starly / Bidoof / Shinx / Shellos / Budew / Bronzor | M | [ ] |
| R-4 | Battle paths: `switch`, battle `use_item`, `run` (live both), `keep_battling`, fainted → replacement prompt (`party:battle_switch`) | M | [ ] |
| R-5 | Level-up / move-learn / evolution prompts: `move_learn`/`learn_move` (`forget:move:N`), evolution `choose`; `team[].moves` updated | S | [ ] |
| R-6 | PC storage: `withdraw`, `deposit`, `pc` (move/swap) live — needed when the team fills (Bibarel HM helper out/in the box) | M | [ ] |
| R-7 | Field moves via `go_to`: Rock Smash (done), Cut (T1), Fly (T2), Surf (T4), Strength (T5), Defog (T3), Rock Climb (T6), Waterfall (T8) — first use live per tier | M | [ ] |
| R-8 | Gym puzzles: Eterna (staged `58589be7`), Maylene panels, Wake water switches, Fantina doors, Byron lifts, Candice slides, Volkner gears — verify typed path per gym; model if `PuzzleState(UNMODELED)` blocks | L | [ ] |
| R-9 | Hall of Fame + credits decode (`HallOfFameStage`, CREDITS, `watch_hall_of_fame`) for the finish-line evidence | M | [ ] |
| R-10 | Spec fields not in `get_state` yet: trainer name, trainer ID, play time, held item, status condition, story flags (gym/E4/champion). Low priority | M | [ ] |
| R-11 | Jar swap procedure: stop pair (:6060/:4040) → build → sha == shipped → relaunch → `continue_game` both → record sha. (Stop :7070/:8080 first.) | S | [ ] |
| R-12 | `dp_bot.py` `aw` NameError in `auto_battle` (P3-14); `dp_live_battery` fixes (P3-13); `dp_tier_probe` (P3-15) | S | [ ] |
| R-13 | Optional: `use_key_item` / Vs. Seeker (P1-7), signposts (P2-8), hidden items (P2-9) | S | [~] |

## C. Verification — muse spec 7 checks (V-*)

| ID | Task | State |
|---|---|---|
| V-1 | Known-value check — evidence exists (ASH, Twinleaf 4,6, money 3000, badges []); re-run "one step each direction" on diamond; record | [ ] |
| V-2 | Party check — evidence exists (species/level/HP/moves; damage 20→17; heal to full; exp fields) | [ ] |
| V-3 | Badge check — Coal in both `badges:['Coal']`; add per-game labeled screenshot + state-file agreement | [ ] |
| V-4 | Money & bag check — evidence exists (buy Poké Ball both: ₽−200, count +1) | [ ] |
| V-5 | Battle check — evidence exists (wild species/level matches; run clears) — re-run once on the mirror pair | [ ] |
| V-6 | Cross-talk check — **not passed yet**: run `muse_crosstalk.py` on the pair (10 acts diamond → pearl unchanged; reverse); any cross-talk = STOP | [!] |
| V-7 | Soak check — 1 h alternating blocks, no crash / stale read / unlabeled line (run during Tier 1) | [ ] |
| V-8 | Write `docs/MIRROR_VERIFICATION.md` — one row per check, pass/fail, evidence path, date | [ ] |

## D. Play — the giant list, tier by tier (mirrored)

Team (both games; species common to both versions): **Infernape** (Monferno ✓), **Staraptor**, **Luxray**,
**Gastrodon**, **Roserade**, **Bronzong** + HM helper **Bibarel**. Never catch a version exclusive.
Level targets: Gardenia 22 · Maylene 30 · Wake 30 · Fantina 36 · Byron 39 · Candice 42 · Volkner 49 ·
E4 entry 61–63 · Cynthia 60+.

### P-0 — Pre-mirror cleanup (est 0.5–1 h)

- [ ] Stop the two spare instances `:7070` (pid 78810) / `:8080` (pid 78811) — mirror pair only (2 JVMs).
- [ ] After R-1: finish the Jubilife Galactic Grunt double battle on diamond (read `target_select`, pick
      targets, play the turn out) — same choices on pearl.
- [ ] Resync: heal both at Jubilife PC to full HP; equalise the Monferno levels (pearl ahead: L18 vs L16 —
      train diamond's mon); align map/x/y/facing.
- [ ] Start `docs/action-log.jsonl` (baseline record) + write `diamond-state.md` / `pearl-state.md`.
- [ ] Run cross-talk check (V-6) on the pair; write the verification record stub (V-8).

### P-1 — Tier 1: Jubilife → Floaroma → Eterna / Forest badge → Galactic Eterna Building (est 2–4 h)

- [ ] **Pokétch**: 3 Jubilife clowns (right answers) → 3 Coupons → Pokétch Co. President → Pokétch key item
      (bag only has Journal, Town Map → still open).
- [ ] Heal at Jubilife PC; stock Potions / Poké Balls within budget.
- [ ] **Route 204**: catch **Budew** (day) for the Roserade line.
- [ ] **Ravaged Path**: Rock Smash boulder (HM06 + Coal) → pass through to Floaroma.
- [ ] **Floaroma**: PC heal/save; check shop.
- [ ] **Floaroma Meadow**: Honey Man → beat 2 Galactic Grunts → **Works Key**.
- [ ] **Valley Windworks**: door grunt → unlock; grunts → **Commander Mars** (Zubat 14 / Purugly 16) → event.
- [ ] **Route 205 SW**: catch **Shellos** (West Sea — both games).
- [ ] **Eterna Forest with Cheryl**: partner double battles (she heals) → exit → Eterna City.
- [ ] **Eterna City**: Cynthia → **HM01 Cut**; heal; teach Cut (Bidoof/Bibarel or Monferno).
- [ ] **Gardenia gym**: 4 hidden trainers in order (Lass Caroline → Aroma Lady Jenna → Aroma Lady Angela →
      Beauty Lindsay) → Gardenia (Cherubi 19 / Turtwig 19 / Roserade 22) → **Forest badge + TM86**.
- [ ] **Galactic Eterna Building**: Cut the trees → grunts → **Jupiter** (Zubat 18 / Skuntank 20) → rescue
      Rad → **Bicycle**.
- [ ] Checkpoint: Eterna PC heal, save both, per-game badge screenshot, state files, log; level 22.

### P-2 — Tier 2: Cycling Road → Hearthome 1st visit → R209 → Solaceon → Veilstone / Cobble → Fly (est 2–3 h)

- [ ] **R206 Cycling Road** on the Bicycle; catch **Bronzor** (R206) → Bronzong Lv33 later.
- [ ] **R207**: Vs. Seeker from Dawn/Lucas (optional).
- [ ] **R208 → Hearthome 1st visit**: talk Fantina outside the Super Contest Hall **and enter the hall**;
      talk Barry; leave (gym still closed).
- [ ] **R209**: Lost Tower 5F → **HM04 Strength** (held; usable after Mine badge).
- [ ] Solaceon → R210S / R215 → Veilstone. Shop: Ultra Balls, Potions, Max Repel (TM13 is NOT sold here;
      Full Restore only after 8 badges).
- [ ] **Maylene gym**: sliding wall panels → Maylene (Meditite 27 / Machoke 27 / Lucario 30) →
      **Cobble badge + TM60**; Fly usable.
- [ ] **Galactic Warehouse**: 2 grunts → **HM02 Fly** → teach **Staraptor** Fly.
- [ ] Checkpoint (Veilstone PC); level 30.

### P-3 — Tier 3: R214 → Valor Lakefront → R213 → Pastoria / Fen → Barry 3 (est 1.5–3 h)

- [ ] R214 → Valor Lakefront (hotel rest) → R213 → Pastoria (R222 still blocked pre-Spear Pillar).
- [ ] Great Marsh man → **HM05 Defog**; teach **Staraptor**; leave the marsh (no safari loop).
- [ ] **Barry 3** on the Pastoria approach (Starly 26 / Roselia 25 / Ponyta 25 / Prinplup 28).
- [ ] **Pastoria Gym**: water switches yellow→green→blue→green→yellow→blue → **Wake** (Gyarados 27 /
      Quagsire 27 / Floatzel 30) → **Fen badge + TM55**; Defog usable.
- [ ] Checkpoint; level 30.

### P-4 — Tier 4: Celestic (Surf) → Hearthome / Relic → Barry 2 (est 2–3 h)

- [ ] Eterna → **Route 211 east** → Celestic (do NOT use R210 north pre-lake); ruins grunt + mural.
- [ ] R210: cure Psyduck (Secret Medicine) → **Old Charm** from Cynthia → show Celestic grandmother →
      **HM03 Surf**; teach **Gastrodon**.
- [ ] Hearthome: gym open → **Barry 2** (Starly 19 / Roselia 20 / Ponyta 20 / Prinplup 21) → Fantina
      doors right/middle/left/right = 15/40/39/15 → **Fantina** (Drifblim 32 / Gengar 34 / Mismagius 36) →
      **Relic badge + TM65**; Surf usable.
- [ ] Checkpoint; level 36.

### P-5 — Tier 5: Canalave / Mine → Barry 4 → Library event (est 2–3 h)

- [ ] Fly Jubilife → R218 (Surf) → Canalave; PC heal.
- [ ] **Barry 4** on the drawbridge (Staravia 31 / Roselia 32 / Heracross 30 / Ponyta 32 / Prinplup 35).
- [ ] **Byron gym**: lifts + moving platforms (13 rides) → **Byron** (Bronzor 36 / Steelix 36 /
      Bastiodon 39) → **Mine badge + TM91**; Strength usable.
- [ ] **Canalave Library** top floor: Rowan / Barry / Dawn → lake assignment (triggers all lake events).
- [ ] Checkpoint; level 39.

### P-6 — Tier 6: R216 / R217 → Snowpoint / Icicle → TM13 (est 2–3 h)

- [ ] Canalave → R216 → R217: pick up **HM08 Rock Climb**.
- [ ] Snowpoint: heal → **Candice** ice-slide puzzle → Candice (Snover 38 / Sneasel 38 / Medicham 40 /
      Abomasnow 42) → **Icicle badge + TM72**; Rock Climb usable.
- [ ] Backtrack R216 with Rock Climb → **TM13 Ice Beam** east of Skier Andrea (fallback: Veilstone Game
      Corner 10,000 coins) → teach **Gastrodon**.
- [ ] Checkpoint; level 42.

### P-7 — Tier 7: Lakes → Galactic HQ → Spear Pillar (est 2–4 h)

- [ ] Lakes in order: **Valor** (Saturn) → **Verity** (Mars/Dawn) → **Acuity** (Jupiter).
- [ ] Veilstone: grunt outside HQ → **Storage Key**; Warehouse B2F grunts → **Galactic Key**; HQ → warp
      panels → **Cyrus** (4F office) → **Saturn** (4F lab) → free guardians → **Master Ball** (verify bag).
- [ ] Heal; stock Ultra Balls ×20 + Revives; save before Mt. Coronet.
- [ ] Mt. Coronet south → Spear Pillar (Surf / Strength / Rock Smash / Rock Climb): grunt double →
      **Mars & Jupiter** with Barry → **Cyrus** → **Dialga Lv47 (Diamond) / Palkia Lv47 (Pearl)** — the one
      forced split, then resync.
- [ ] Checkpoints: pre-pillar save; post-pillar save + screenshots. Level 44–47.

### P-8 — Tier 8: Sunyshore / Beacon → Victory Road → Barry 5 → E4 → Cynthia → HOF (est 3–5 h)

- [ ] R222 → Sunyshore. Talk Flint outside gym → Vista Lighthouse elevator → observation deck → talk
      Volkner → return (gym opens).
- [ ] **Volkner gym**: gear puzzle (blue 90° CW / green 90° CCW / red 180°) → **Volkner** (Raichu 46 /
      Ambipom 47 / Octillery 47 / Luxray 49) → **Beacon badge + TM57**.
- [ ] Jasmine on the north beach → **HM07 Waterfall**; teach **Gastrodon**.
- [ ] R223 (Surf + Waterfall) → League South → **Victory Road** (Surf, Strength, Rock Smash, Waterfall,
      Rock Climb, Bicycle).
- [ ] **Barry 5** at the League (Staraptor 48 / Roserade 49 / Heracross 50 / Rapidash 49 / Snorlax 51 /
      Empoleon 53).
- [ ] League PC: heal, stock 15+ Hyper/Full Restore, 10 Revives, Full Heal, Antidote, Max Repel; save.
- [ ] Train to **Lv 61–63** (Victory Road) before the E4.
- [ ] **E4**: Aaron → Bertha → Flint → Lucian (no heal between; items allowed).
- [ ] **Cynthia** (Spiritomb 61 / Roserade 60 / Gastrodon 60 / Lucario 63 / Milotic 63 / Garchomp 66).
- [ ] **Hall of Fame → credits rolled**; final save both; per-game screenshots (badges ×8, E4 wins,
      Cynthia, HoF, credits).

### P-9 — Publish (after both credits)

- [ ] Export final saves per game to `evidence/<game>/<UTC>/` (+ state snapshot + manifest).
- [ ] Shared action log complete; both state files final; verification record; this plan.
- [ ] **STOP** — no post-game (Battle Tower, Pal Park, Stark Mountain, rematches, Route 224, contests,
      Underground, honey trees, Drifloon Friday).

---

## E. Per-block standard checklist (repeat for every block)

- [ ] Read both states; assert IN_SYNC (or make a correction first).
- [ ] Log "block start": team / HP / location / goal for both (in each state file + log note).
- [ ] Perform the block: broadcast typed actions only (targets from `state.actions`); battle choices per
      policy; no blind presses.
- [ ] Compare sync keys; correct the behind game if needed (log correction + reason).
- [ ] PC heal if the block ends at a town; `save_game` both at the checkpoint; screenshot milestones.
- [ ] Update `diamond-state.md`, `pearl-state.md` (each from its own reads); append log record(s).

## F. HM / TM / key item checklist (both games)

- [x] HM06 Rock Smash (Oreburgh Gate) — taught.
- [ ] HM01 Cut — Eterna City (Cynthia), usable after Forest badge.
- [ ] HM04 Strength — Lost Tower 5F (R209); usable after Mine badge.
- [ ] HM02 Fly — Galactic Warehouse (Veilstone); usable after Cobble badge (Staraptor).
- [ ] HM05 Defog — Great Marsh (Pastoria); usable after Fen badge (Staraptor).
- [ ] HM03 Surf — Celestic Town (Old Charm); usable after Relic badge (Gastrodon).
- [ ] HM08 Rock Climb — R217; usable after Icicle badge.
- [ ] HM07 Waterfall — Sunyshore beach (Jasmine); usable after Beacon badge (Gastrodon).
- [ ] TM13 Ice Beam — R216 (Rock Climb) or Veilstone Game Corner 10,000 coins → Gastrodon.
- [ ] TM26 Earthquake (or Muddy Water) → Gastrodon.
- [ ] Bicycle — Galactic Eterna Building (Jupiter).
- [ ] Works Key, Old Charm, Storage Key, Galactic Key, Master Ball — track in `bag[]`.
- [ ] Vs. Seeker (optional), Pokétch (Jubilife).

## G. Catches (team + HM helper, both games)

- [x] Chimchar → Monferno → Infernape (starter).
- [ ] Starly (R201/202) → Staravia → Staraptor (Lv14/34).
- [ ] Bidoof (R201/202) → Bibarel Lv15 (Rock Smash / Cut / Strength helper).
- [ ] Shinx (R203) → Luxio → Luxray (Lv15/30).
- [ ] Shellos (R205 West Sea) → Gastrodon (Lv30).
- [ ] Budew (R204 day) → Roselia → Roserade (friendship + Shiny Stone) or Roselia (R212).
- [ ] Bronzor (R206 / Wayward Cave) → Bronzong (Lv33).
- [ ] Never catch a version exclusive (no Diamond-only or Pearl-only species).
