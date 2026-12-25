# Mirror mode — plan for Diamond + Pearl (one decision, two executions)

Dec 20, 2026 — Buffy. Source: `~/Downloads/buffy-diamond-pearl-reader-spec-dec20.md` (muse spec incl.
"Mirror mode, Del's realization") + Del's chat direction (Dec 20): **one reader for one game; make a plan
for the mirror**.

Status: **PLAN ONLY** — nothing live was touched for this doc. Giant task list: `docs/MIRROR_TASKS.md`.

## 1. The idea in one paragraph

Diamond and Pearl are the same game. We stop playing two games and play **one sequence of decisions**,
broadcast to both instances at once. One reader is built/verified (**Diamond-first**); Pearl runs the same
jar and gets the same typed inputs. After every segment the mirror compares the two states; while they match
we keep going; when randomness pulls them apart (damage rolls, crits, misses, level-up timing, wild-encounter
rolls) the game that is behind gets a **correction block** until the two match again. The shared action log
records each broadcast as **one decision with two executions** and each correction with its reason.

The tier ladder in `docs/DUAL_PLAY_PLAN.md §5` and the checklist in `docs/CHECKLIST.md` are reused as the
play script. The old "switch schedule" (`DUAL_PLAY_PLAN.md §4`, play tier in Diamond then tier in Pearl)
is superseded by the mirror: both play the same tier at the same time.

## 2. Scope decisions — what "reader for one game" means

1. **Reader = one game: Diamond.** All reader work — decoding, offsets, fixture tests, live verification,
   the 7-check protocol — is done on **Diamond only**: `:6060`, data `.harness/a24-verify-diamond`, session
   `.harness/a24-verify-diamond/session`. No separate reader/verification track for Pearl.
2. **Pearl = mirror of Diamond.** Pearl (`:4040`, data `.harness/a22-data-pearl`, session
   `.harness/a22-data-pearl/session-reader`) runs the identical jar (`ai-plays-online-screen-mcp.jar`) on
   the Pearl ROM and receives the same typed actions.
   The only Pearl reads the mirror relies on are the **sync keys** (map, x, y, facing, screen kind, party
   species/level/HP, badges, money) — same decoders, same jar. If a Pearl read visibly disagrees with the
   screen → the screen wins, the read is marked broken, we stop and report (same rule as the spec).
3. **One pair only.** Mirror pair = `:6060` (diamond) + `:4040` (pearl) on the shipped jar `8854ffad…`
   (19:06 build). The two copies `:7070` / `:8080` (staged jar `58589be7…`, Eterna Gym puzzle state) are
   stopped when the mirror starts — never 4 emulator JVMs. The staged change folds in at the next rebuild.
4. **Finish line unchanged** (muse spec): per game 8 badges → Elite Four → Cynthia → Hall of Fame → credits,
   both in the same session, no post-game. Spear Pillar legendary is the one forced split
   (Dialga Lv47 in Diamond / Palkia Lv47 in Pearl).
5. **Hard rules unchanged** (read-only, labels, two state files, shared append-only log, screen wins).

## 3. Where the games stand (last verified reads — 19:57, 2026-12-20)

| | diamond `:6060` | pearl `:4040` |
|---|---|---|
| Map / x,y / facing | Jubilife City 174,741 north | same |
| Screen | `battle` / awaiting `animation` (in truth: the double-battle target list — not decoded live, R-1) | same |
| Battle | trainer double, 2× Galactic Grunt (partner TURTWIG L13 37/37); foes ZUBAT L9 26/26, WURMPLE L9 27/27 | same, but ZUBAT 0/26, WURMPLE 17/27, TURTWIG 33/37 |
| Party | MONFERNO L16 51/51 · exp 3023 (next 97) | MONFERNO L17 (battle read L18 55/55) · exp 3784 (next 14) |
| Badges | Coal | Coal |
| Money | ₽4812 | ₽4564 |
| Bag | Potion ×1, Poké Ball ×6, TM76, HM06 | Potion ×2, Poké Ball ×7, TM76, HM06 |
| Version | 243 | 381 |

- **Both are stuck in the same Jubilife Galactic Grunt double battle.** The real screen is the double-battle
  target list (`WURMPLE / ZUBAT / TURTWIG / CANCEL`, screenshot
  `.harness/logs/muse-crosstalk-20261220-194425-pearl-observer-before.png`). The reader decodes it as
  `battle / animation`; the `Screen.TargetSelect` path exists in the source
  (`DiamondPartyBagBattle.kt:555-597 targetScreen()`, `BattleRecipes.kt:154`) but the live read does not
  reach it. `attack` on this screen spins until client timeout. **This is the one live blocker → R-1.**
- **The two games are already desynced**: 2 levels apart (16 vs 18), different HP/exp/money/potions/balls;
  Pearl's battle is one turn further along (ZUBAT fainted). Resync is a correction block → **P-0**.
- Both already: Coal badge, HM06 Rock Smash taught, TM76 + HM06 in bag.
- Also live: `:7070` / `:8080` fast-forward copies of the same data on the staged jar → stop when the
  mirror starts.

## 4. Architecture

```
             decision (typed action / short macro)
                          │
               ┌──────────┴──────────┐
               ▼                     ▼
       diamond :6060          pearl :4040
       act → get_state        act → get_state
               │                     │
               └──────────┬──────────┘
                          ▼
                   compare sync keys
                   ├── match    → record decision, next choice
                   └── mismatch → DESYNC: freeze the ahead game →
                                  correction block on the behind game →
                                  log correction → compare again
```

Components (new; python, under `.harness/a24-reader/`, names flexible):

1. **`mirror.py`** — one process for the whole run:
   - `read` → `get_state detail=full` on both (fast, read-only);
   - `compare(a, b)` → sync report: which keys match, classification (IN_SYNC / DESYNC / BLOCKED);
   - `broadcast(action)` → `act` on diamond then pearl with the same JSON action + `reasoning`;
     record both responses and both post-states → **one** decision record;
   - `correct(side, reason, action…)` → act on one game only; logged as a correction with its reason;
   - `state` → rewrite `diamond-state.md` / `pearl-state.md` from each game's own reads;
   - `shot(side, label)` → `screenshot` → `evidence/<game>/shots/<stamp>_<label>.png`.
2. **Shared action log** — `docs/action-log.jsonl`, append-only, one JSON object per line:
   ```json
   {"ts":"2026-12-20T20:00:00-05:00","seq":12,"game":"both","mode":"broadcast",
    "block":"T1-floaroma","decision":{"type":"go_to","target":"Floaroma Town"},
    "reason":"walk to Floaroma",
    "executions":{"diamond":{"ok":true,"performed":["go_to(...)"],"screen":"overworld"},
                  "pearl":{"ok":true,"performed":["go_to(...)"],"screen":"overworld"}},
    "sync":{"after":true,"mismatch":[]}}
   ```
   It starts before the first move of the mirror run and is never rewritten. Old history stays in
   `reader-progress.md` / `.harness/logs/*`.
3. **State files** — `diamond-state.md`, `pearl-state.md` (in `pokemon-diamond/`), each written **only**
   from that game's own `get_state`:

   ```md
   # diamond-state — updated <ISO ts> · version N · source: diamond :6060 get_state
   ## Team
   | # | species | level | HP | moves | exp |
   ## Badges
   Coal (1/8)
   ## Location
   Jubilife City 174,741 north — screen: battle (double) [target_select]
   ## Money / bag
   ₽4812 — Potion ×1, Poké Ball ×6, TM76, HM06
   ## Open goals (this game only)
   - finish Grunt double battle · Tier 1: Floaroma → Eterna
   ```
4. **Evidence** — screenshots `evidence/<game>/shots/`, save copies `evidence/<game>/<UTC>/` at each
   checkpoint (same storage the old plan uses).
5. **`docs/MIRROR_VERIFICATION.md`** — the 7 muse-spec checks, one row each: pass/fail + evidence path + date.

## 5. Sync rules — what "matching state" means

Compared after every broadcast segment:

| Key | Rule |
|---|---|
| `position.map`, `x`, `y`, `facing` | must be equal |
| `screen.kind` | must be equal (one in a transient the other isn't ⇒ not synced) |
| `badges` | equal set |
| `team` species order + level (per slot) | equal (strict) |
| party HP | equal, or both full after heal; allowed to differ inside a battle |
| money | tracked; allowed to differ; never blocks broadcast |
| bag counts, exp, PP | tracked; allowed to differ |
| max stats (nature/IV) | allowed to differ forever (starter stats differ between the two roms) |

**Classification** after a segment:

- `IN_SYNC` — all strict keys match → keep broadcasting.
- `DESYNC` — a strict key differs → **freeze the ahead game** (no actions sent), run a correction block
  on the behind game, re-compare; resume when IN_SYNC.
- `BLOCKED` — one game is on a screen the other cannot be on at the same point (e.g. only one got a wild
  encounter): resolve on that game (finish the battle / run), correct the other, resume.

Normalisation note: max HP/stats differ by nature/IVs (Pearl's Monferno reads 55 HP at L17, Diamond's 51 at
L16 — also different levels). Corrections aim for: **same level, both full HP (heal at PC), same
map / x / y / facing**. Exact-stat equality is not a sync requirement.

## 6. What is broadcast, what is corrected

**Broadcast** (same typed action to both — deterministic): `go_to`, `step`, `interact`, `choose`,
`advance_dialogue`, `enter_text`, `set_options`, `save_game`, `teach`, `use_item`, `buy`, `heal`, `wait`;
and battle choices while both are on the same battle screen: `attack move:N` (+`target:` in doubles),
`choose`, `run`, `switch`, …

**Never broadcast blindly when screens differ**: the driver checks `screen.kind` (and the cursor of
Selectable screens) on both before broadcasting; if they differ it is a DESYNC, not a broadcast.

**In battle** the two drift apart (RNG):
- while screen + battle structure match (same actor, same options) → broadcast the choice;
- when they don't (one a turn ahead, one fainted, one has the target screen) → each game continues its own
  battle with the same *policy* (same move-preference list from `MIRROR_TASKS`), then resync after the
  battle with a correction block (heal, level, same tile).

**Wild encounters**: one game gets the encounter, the other doesn't (different RNG). The one in battle
resolves it (win/run per policy); the other waits (no action, no movement); then they continue and the
lagging side gets a correction (retry the route step → may hit its own encounter → resolve). Paths/positions
re-align before the next broadcast.

**Correction block format** (must appear in the log): `mode:"correction"`, `game:"pearl"` (only the behind
one), `reason:"pearl is L17, diamond L16 after the grunt double battle"`, actions, result, `sync.after`.

## 7. Phases

**Phase 0 — freeze + decide (this document).** No actions. Decisions: pair `:6060`+`:4040`; stop
`:7070`/`:8080`; reader Diamond-first; mirror pair = 6060/4040.

**Phase 1 — unblock + tooling (parallel lanes).**
- R-1: fix the DP doubles target-select live read (Diamond first): the screen must read `target_select`
  with entries (`WURMPLE/ZUBAT/TURTWIG/CANCEL`) and `attack target:…` must complete → rebuild → relaunch
  pair → live proof on Diamond (+ mirror reads on Pearl).
- M-1…M-3: write `mirror.py` (read/compare/broadcast/correct/log), the action-log writer, the state files.
- Exit: on Diamond the double battle reads `target_select`; the driver can read both states and compare.

**Phase 2 — start the mirror for real.**
- Finish the Jubilife double battle on both (behind R-1); then **resync**: Pearl ahead (L18, ZUBAT fainted)
  → play the battle on Diamond; corrections: heal both to full at the Jubilife PC; train the lagging
  Monferno to the same level; align map/x/y/facing. Log starts here: baseline record, then the first
  broadcast record.
- Run the 6th muse check (cross-talk) on the final pair; write `docs/MIRROR_VERIFICATION.md` (checks 1–5
  evidence exists — see §8; 6 after this; 7 soak during Tier 1).

**Phase 3 — play, mirrored.** Tier 1 → Tier 8 exactly as `docs/MIRROR_TASKS.md §D`, in blocks (a route, a
gym, a story beat):
- before each block: re-read both states; write team/HP/location/goal into both state files + log note;
- after each block: compare, correct, PC heal, save both at a checkpoint, screenshot per game;
- the forced split at Spear Pillar: Dialga (Diamond) / Palkia (Pearl) are separate fights, then resync;
- E4 + Cynthia: same policy both games; HOF + credits screenshots per game.

**Phase 4 — finish and publish.** Final saves per game, shared action log, both state files, this plan,
verification record. STOP after both Halls of Fame.

## 8. Muse-spec verification status (what exists on disk today)

| # | Check | Status | Evidence |
|---|---|---|---|
| 1 | Known-value (name, 0 badges, start map, coords, step each way) | PASS (diamond, partial record) | `a24-verify-diamond.md` rows 1/4/5: name ASH, Twinleaf 4,6, money 3000, badges []; a single "one step each direction" row is not recorded — cheap re-check with the pair |
| 2 | Party (starter species/level/HP/moves; damage drops HP; heal returns) | PASS (diamond + pearl) | `a24-verify-diamond.md` rows 2/3; `reader-heal-diamond-run2.log` (19/20→20/20); `reader-heal-pearl-run2.log` (17/20→20/20); `a24-verify-pearl.md` row 2 |
| 3 | Badge (first badge flips the right flag; state + screenshot agree) | PARTIAL — Coal in both `badges:['Coal']`; labeled screenshot per game to add | state reads 19:57; ledger 19:06; screenshot pending |
| 4 | Money & bag (buy one item; money + count change) | PASS (diamond + pearl) | `reader-buy-diamond.jsonl`, `reader-buy-pearl.jsonl` + before/after JSON |
| 5 | Battle (wild species+level matches screen; run clears) | PASS (diamond + pearl) | `a24-verify-diamond-battle-state.json` (STARLY L2 13/13); `a24-verify-pearl-battle-state.json`; run logs |
| 6 | Cross-talk (10 actions one side; other side unchanged; reverse) | **NOT PASSED YET** — `muse_crosstalk.py` written; first run died on a client timeout (19:45); blocked by R-1 (acts on the battle screen) | `.harness/logs/muse-crosstalk-run.log` |
| 7 | Soak (1 h alternating blocks; no crash, stale read, unlabeled line) | TODO — run during Tier 1 play | — |

Also missing from `get_state` vs the spec's field list (R-10, not blocking the play): trainer name, trainer
ID, play time, party held item, status condition, story flags (gym / E4 / champion).

## 9. Estimate — how much longer

Assumes one reader-fix lane runs in parallel with the mirror play lane.

| Work | Estimate |
|---|---|
| R-1 doubles target-select live fix (diagnose, fixture, build, relaunch) | 1–3 h |
| Mirror driver + log + state files | 1–2 h |
| Resync after the grunt battle + cross-talk check | 1–2 h |
| Tiers 1–8 play (mirror + corrections + checkpoints) | 12–24 h |
| Reader gaps met on the way (catch flow, PC storage, gym puzzles, HOF decode) | 1–3 h each, parallel lane |
| **Critical path** | **~2–4 days** |

With 2–3 extra agents (one per open reader gap) the reader lane stops being the bottleneck and the play
lane (~1.5–2.5 days of driving) is the critical path. Without extra agents and with Opencode on fixes,
expect ~3–4 days to both Halls of Fame, subject to new blockers.

## 10. Division of labour

| Who | Jobs |
|---|---|
| Buffy (this chat) | Mirror driver + decisions + play (broadcast / corrections) + state files + log + evidence |
| Opencode | Reader fixes (Vibe lane): R-1 first, then R-3 catch, R-4 battle paths, R-6 PC, R-8 puzzles, R-9 HOF. Each: test → build → stage jar sha → tell Buffy to relaunch |
| Extra agents (optional) | parallel reader gaps (one each): catch flow / PC storage / gym puzzles / HOF+credits; a verification lane for checks 6–7 (cross-talk + soak) |
| Del | decisions only: pair choice, jar swap windows, Go for publish |

## 11. Hard rules / stop conditions (muse spec — unchanged)

Read-only; no RAM writes, no save edits, no cheats, no save-state rewind, no trades. Every log line / tool
call carries its game label (`diamond`/`pearl`); shared log append-only, timestamped, game-tagged; two state
files never merged; screen beats read (mark read broken, stop). Stop and report on: unverifiable offset,
cross-talk, a read that needs writing memory, soft-lock, save corruption.

## 12. Open decisions for Del

1. Confirm the mirror pair (`:6060` Diamond + `:4040` Pearl) and stopping `:7070`/`:8080` copies.
2. Confirm reader scope = Diamond only (Pearl reads only for mirror keys).
3. Extra agents: yes/no, and which lanes (proposal: 2 reader lanes + 1 verification lane).
