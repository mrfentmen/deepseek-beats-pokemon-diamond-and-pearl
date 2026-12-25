# DP Dual-Play — Progress Tracker & Evidence Log (template)

Copy this file's blocks into a run log (e.g. `evidence/RUN_LOG.md`) at session start. Update at **every checkpoint** before switching games. `UNVERIFIED-LIVE` means "not yet observed against the running typed harness" — clear it by writing the observed value and a screenshot slot. Never record a guessed value as fact.

Source for goals/checkpoints: `docs/DUAL_PLAY_PLAN.md §5`. Source for save paths: `docs/RUNBOOK.md §6` (re-check at first live save). Source for run ops: `docs/RUNBOOK.md`.

## Game identity (fill once)

| | Diamond | Pearl |
|---|---|---|
| ROM / code | `Pokemon - Diamond Version (USA) (Rev 5).nds` / `ADAE` | `Pokemon - Pearl Version (USA) (Rev 5).nds` / `APAE` |
| MCP URL | `http://127.0.0.1:3030/mcp` | `http://127.0.0.1:4040/mcp` |
| Data dir | `.harness/diamond-data` | `.harness/pearl-data` |
| Save path (verify live) | `.harness/diamond-data/saves/Pokemon - Diamond Version (USA) (Rev 5).dsv` | `.harness/pearl-data/saves/Pokemon - Pearl Version (USA) (Rev 5).dsv` |
| Evidence dir | `evidence/diamond/` | `evidence/pearl/` |
| Profile (from preflight) | `<pokemon-diamond>` | `<pokemon-pearl>` |
| Player / rival name | `<...>` | `<...>` |
| Preflight OK (date) | `<UNVERIFIED-LIVE>` | `<UNVERIFIED-LIVE>` |
| Options fast/off/set verified | `[ ]` | `[ ]` |
| Reader battler move strings carry id/type/power/pp | `[ ]` | `[ ]` |

## Tier tracker (one row per game per tier)

Legend: `not started` / `in progress` / `saved` / `done`. "saved" = overworld save + evidence copy + this row updated. Switch only when both games show `saved` for the same tier.

| Tier | Milestone / boss | Diamond status | Diamond badge # | Diamond party Lv (lead→) | Diamond save tag | Pearl status | Pearl badge # | Pearl party Lv (lead→) | Pearl save tag | Notes / fallback used |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Roark / Coal | not started | 0/8 | — | — | not started | 0/8 | — | — | |
| 1 | Gardenia / Forest + Bicycle | not started | 0/8 | — | — | not started | 0/8 | — | — | |
| 2 | Maylene / Cobble + Fly + Vs. Seeker | not started | 0/8 | — | — | not started | 0/8 | — | — | |
| 3 | Wake / Fen + Defog | not started | 0/8 | — | — | not started | 0/8 | — | — | |
| 4 | Fantina / Relic + Surf + Barry 2 | not started | 0/8 | — | — | not started | 0/8 | — | — | |
| 5 | Byron / Mine + Library event + Barry 4 | not started | 0/8 | — | — | not started | 0/8 | — | — | |
| 6 | Candice / Icicle + Rock Climb + TM13 | not started | 0/8 | — | — | not started | 0/8 | — | — | |
| 7 | Lakes → HQ → Spear Pillar + Cyrus | not started | 0/8 | — | — | not started | 0/8 | — | — | |
| 8 | Volkner / Beacon → Victory Road → Barry 5 → E4 → Cynthia → HoF | not started | 0/8 | — | — | not started | 0/8 | — | — | |

Current tier: `<0-8>` · Last checkpoint, Diamond: `<step + save tag>` · Last checkpoint, Pearl: `<step + save tag>` · Next switch target: `<tier/boss>`.

## Per-tier evidence log

Repeat this block for each tier. Checkbox fields are per game; write the observed value, not the plan's target.

### Tier N — `<milestone>` — status: `<not started/in progress/saved/done>`

#### Diamond (3030)
- [ ] Objective read from `DUAL_PLAY_PLAN.md §5 Tier N`
- [ ] Pre-step: `get_state` sane (`overworld`, position, badges, team, bag, actions)
- [ ] Route steps completed: `<list the shared checklist steps done, with order>`
- [ ] Catches this tier: `<species, level, route>`
- [ ] Trainers beaten: `<names/indices + levels>`
- [ ] Level target met: target `<Lv>` → observed lead `<Lv>`, team `<Lv/Lv/...>`
- [ ] HM/TM checklist: `<HM/TM, taught to whom, move slot cost, confirmed in team[]>`
- [ ] Items/shopping: `<item, qty, price, where bought>`
- [ ] Boss counter used: `<boss, mon order, move used, result>`
- [ ] Boss result: badge `<name>` / badge count `<n>/8` / TM prize `<TM>`
- [ ] Healed at PC after boss: `[ ]`
- [ ] `save_game` on overworld: `[ ]` → save path: `<paste>`
- [ ] Evidence copy: `evidence/diamond/<tag>.dsv` (tag = `tierN_<boss>`), timestamp `<...>`
- [ ] Screenshot log slots filled (below)
- [ ] Fallback used (if any): `<STUCK / puzzle screenshot / manual route / none>`
- [ ] LIVE STATUS: `UNVERIFIED-LIVE` → `<observed value + screenshot slot>` when done

#### Pearl (4040)
- [ ] Objective read from `DUAL_PLAY_PLAN.md §5 Tier N`
- [ ] Pre-step: `get_state` sane (`overworld`, position, badges, team, bag, actions)
- [ ] Route steps completed: `<list the shared checklist steps done, with order>`
- [ ] Catches this tier: `<species, level, route>`
- [ ] Trainers beaten: `<names/indices + levels>`
- [ ] Level target met: target `<Lv>` → observed lead `<Lv>`, team `<Lv/Lv/...>`
- [ ] HM/TM checklist: `<HM/TM, taught to whom, move slot cost, confirmed in team[]>`
- [ ] Items/shopping: `<item, qty, price, where bought>`
- [ ] Boss counter used: `<boss, mon order, move used, result>`
- [ ] Boss result: badge `<name>` / badge count `<n>/8` / TM prize `<TM>`
- [ ] Healed at PC after boss: `[ ]`
- [ ] `save_game` on overworld: `[ ]` → save path: `<paste>`
- [ ] Evidence copy: `evidence/pearl/<tag>.dsv` (tag = `tierN_<boss>`), timestamp `<...>`
- [ ] Screenshot log slots filled (below)
- [ ] Fallback used (if any): `<STUCK / puzzle screenshot / manual route / none>`
- [ ] LIVE STATUS: `UNVERIFIED-LIVE` → `<observed value + screenshot slot>` when done

#### D/P divergence this tier
`<none>` or `<Dialga vs Palkia @Tier 7; Shellos form; etc.>`

#### Switch record
- [ ] Diamond at checkpoint, saved + evidence + tracker updated → switch
- [ ] Pearl at same checkpoint, saved + evidence + tracker updated → switch
- [ ] Both at tier N `saved`; next tier may begin

## Screenshot log slots

One row per captured screenshot. Paths under `evidence/<game>/shots/` (create if absent).

| Slot | Game | Path (`evidence/<game>/shots/...`) | Tier / step | Why captured (save point / puzzle / boss / STUCK) | State summary (screen.kind, position, badges) |
|---|---|---|---|---|---|
| S001 | diamond | `<tier0_roark_saved.png>` | 0 / Roark save | checkpoint | `<...>` |
| S002 | pearl | `<tier0_roark_saved.png>` | 0 / Roark save | checkpoint | `<...>` |
| S003 | `<...>` | `<...>` | `<...>` | `<...>` | `<...>` |
| S004 | `<...>` | `<...>` | `<...>` | `<...>` | `<...>` |
| S005 | `<...>` | `<...>` | `<...>` | `<...>` | `<...>` |

## Boss battle log (one row per boss per game)

| Game | Tier | Boss (trdata idx) | Party order + levels (from `state.battle`) | Trainer items used by boss (from `docs/BOSSES.md`) | Our lead/counter | Result (win / blackout / retry) | Evidence screenshot |
|---|---|---|---|---|---|---|---|
| diamond | 0 | Roark (246) | `<...>` | POTION ×2 | `<...>` | `<...>` | `<S...>` |
| pearl | 0 | Roark (246) | `<...>` | POTION ×2 | `<...>` | `<...>` | `<S...>` |
| ... | | | | | | | |

Boss item reminders from `docs/BOSSES.md` (DECOMP `trdata[].items[]`): gym leaders use 1–2 Potions/Full Restores; **each E4 member has 2 Full Restores; Cynthia has 4**; Garchomp holds Sitrus Berry. Record what actually fired.

## Key-item / HM checklist (shared; tick per game)

| Item | Tier | Diamond `[ ]` | Pearl `[ ]` | Source tag |
|---|---|---|---|---|
| Pokétch (3 Jubilife clown Coupons → President) | 0 | `[ ]` | `[ ]` | WEB `ITEMS §6` |
| HM06 Rock Smash (Oreburgh Gate) | 0 | `[ ]` | `[ ]` | WEB + DECOMP gate |
| Works Key (Floaroma Meadow Honey Man) | 1 | `[ ]` | `[ ]` | WEB |
| HM01 Cut (Cynthia, Eterna) | 1 | `[ ]` | `[ ]` | WEB + DECOMP gate |
| Bicycle (Rad Rickshaw, after Jupiter) | 1 | `[ ]` | `[ ]` | WEB |
| HM04 Strength (Lost Tower, R209) | 2 | `[ ]` | `[ ]` | WEB + DECOMP gate |
| Vs. Seeker (Dawn/Lucas, R207) | 2 | `[ ]` | `[ ]` | WEB |
| HM02 Fly (Galactic Warehouse) | 2 | `[ ]` | `[ ]` | WEB + DECOMP gate |
| HM05 Defog (Great Marsh → **Staraptor**) | 3 | `[ ]` | `[ ]` | WEB + DECOMP gate/compat |
| Old Charm (Cynthia, R210) | 4 | `[ ]` | `[ ]` | WEB |
| HM03 Surf (Celestic grandmother) | 4 | `[ ]` | `[ ]` | WEB + DECOMP gate |
| HM08 Rock Climb (R217 field item) | 6 | `[ ]` | `[ ]` | WEB + DECOMP gate |
| TM13 Ice Beam (R216 tile **WEB** / Game Corner 10,000 coins **DECOMP**) | 6 | `[ ]` | `[ ]` | mixed — see `ITEMS §1` |
| Galactic Key (Warehouse Underpass) | 7 | `[ ]` | `[ ]` | WEB |
| Master Ball (Cyrus, after HQ — verify `bag[]`, never assume) | 7 | `[ ]` | `[ ]` | WEB |
| HM07 Waterfall (Jasmine, Sunyshore beach) | 8 | `[ ]` | `[ ]` | WEB + DECOMP gate |

## Stop condition (final)

- [ ] Diamond: 8/8 badges, Spear Pillar + Cyrus, Barry final, E4 + Cynthia, Hall of Fame + credits, final save in `evidence/diamond/`.
- [ ] Pearl: 8/8 badges, Spear Pillar + Cyrus, Barry final, E4 + Cynthia, Hall of Fame + credits, final save in `evidence/pearl/`.
- [ ] **16 badges total — STOP after both credits. No post-game.**
