# Buffy: Diamond + Pearl RAM reader spec

Dec 20, 2026. For Buffy, one chat driving two harnesses.
Internal. Private until Del says go. Nothing here is announced.

## Mission

Build one RAM reader that runs as two labeled instances, `diamond` and
`pearl`, so one agent in one chat can play Pokemon Diamond and Pokemon
Pearl at the same time. The reader reads game state only. It never writes
memory, never edits a save, never rewinds. Actions go through typed
inputs in the game's own menus.

Start from the existing reader. Diamond and Pearl are the
same generation but came first, so addresses will differ. Assume every
offset is wrong until verified in Diamond and Pearl themselves. Do not
invent an offset. Find it, prove it, then use it.

## Hard rules

1. Read-only. No RAM writes, no save edits, no cheats, no save-state
   rewinds, no trades between Diamond and Pearl or with any finished run.
2. Every tool and every log line carries its game label, `diamond` or
   `pearl`. An unlabeled action is a bug. Stop and fix it.
3. Two state files, never one: `diamond-state.md` and `pearl-state.md`.
   Team, badges, location, and open goals per game. Never copy a fact
   from one file into the other.
4. One shared action log, append-only, timestamped, game-tagged. This log
   is the proof that one session drove both games. It starts before the
   first move of either game and never gets rewritten.
5. If a read disagrees with the screen, the screen wins and the read is
   marked broken until re-verified. Never play on a broken read.

## What the reader must report, per game

Identity and progress:
- Trainer name, trainer ID, play time, money
- Badges held, by name, from badge flags, not from memory of the run
- Current map ID and map name, player x/y, facing direction
- Story flags that gate progress, at minimum gym, Elite Four, and
  Champion completion

Party, decoded from the encrypted party data, per slot:
- Species, nickname, level, current HP and max HP, status condition
- Moves and PP per move
- Held item
- Experience and experience to next level

Bag:
- Key items held
- Healing items and balls, counts

Battle, when in battle:
- In battle or not, wild or trainer, trainer name if trainer
- Enemy species, level, HP percentage or value as available, status
- Active own Pokemon and its HP
- Menu state if readable: fight, bag, Pokemon, run, move select

World:
- Nearby interactable or NPC positions if the reader already
  exposes them and they verify in Diamond/Pearl
- Dialogue box open or closed, if readable

If a field cannot be read reliably, report it as unavailable. A missing
field is fine. A wrong field is not.

## Verification protocol, before the run starts

For each game separately, then both together:

1. Known-value check. Start a fresh save, set a known trainer name, and
   confirm the reader reports that name, zero badges, starting map, and
   correct coordinates. Move one step in each direction and confirm x/y
   and facing change exactly as expected.
2. Party check. After the starter is chosen, confirm species, level, HP,
   and moves match the summary screen exactly. Take damage in a battle
   and confirm HP drops by the amount shown. Heal and confirm it returns.
3. Badge check. The first badge must flip exactly one badge flag, the
   right one, and the state file and screenshot must agree.
4. Money and bag check. Buy one item and confirm money and item count
   change by the right amounts.
5. Battle check. Enter a wild battle and confirm enemy species and level
   match the screen. Run or finish and confirm battle state clears.
6. Cross-talk check. With both instances live, act only in Diamond for
   ten actions. Pearl state, Pearl log lines, and Pearl screen must not
   change. Then reverse it. Any cross-talk stops the build.
7. Soak check. One hour in mirror mode (see below), including at least
   one forced correction block, with no reader crash, no stale read, and
   no unlabeled log line.

Record every verification result, pass or fail, in the repo. A field is
trusted only after its check passes in that game.

## Play pattern once verified

Mirror mode below is the play pattern. It replaces alternating blocks:
decide once, broadcast the same action to both games. Single-game blocks
happen only as logged correction blocks when the games desync, and at
the Spear Pillar legendary split.

- Before each segment, re-read both states and restate team, HP,
  location, and goal per game in the log. This is the guard against
  mixing games.
- Screenshot every badge, Elite Four win, Cynthia win, Hall of Fame, and
  credits, per game, labeled.
- Save files exported at finish per game, plus the shared action log,
  both state files, and this spec, published together when Del says go.

## Finish line, set in advance

Per game: 8 badges, Elite Four, Cynthia, Hall of Fame, credits rolled.
Both games finished by the same Buffy session counts as the win. One
game finishing early does not end the run; Buffy keeps driving the other
until it finishes too, and the log shows it.

## Stop conditions

Stop and report to Del instead of improvising if:
- An offset cannot be verified against the screen
- The two instances cross-talk
- A read is needed that would require writing memory
- Either game soft-locks or a save corrupts

## Mirror mode, Del's realization Dec 20, 2026

Diamond and Pearl are near-identical: same intro, story, map, trainers,
gym leaders, badge order, Elite Four, and Cynthia. Differences are the
version-exclusive species (20 each) and the cover legendary, Dialga in
Diamond and Palkia in Pearl, both level 47 at Spear Pillar.

So Buffy does not decide twice. She decides once and broadcasts the same
action to both harnesses at the same time. One decision, two executions.

Mirror rules:
- Same trainer gender and name, same starter, same team built only from
  species available in both games. Never catch or rely on a version
  exclusive. Set both emulator clocks to the same time before starting:
  time-of-day encounters differ if the clocks differ.
- Broadcast inputs for walking, menus, dialogue, and battle moves.
- The reader compares both states after every segment: map, coordinates,
  story flags, badges, menu/dialogue state. Those must match to keep
  mirroring. Party HP, exact stats, IVs, and natures will never match
  exactly and do not need to. Do not chase identical HP or levels.
- Expect desync from randomness: wild encounters (the same grass can
  roll a different species in each version), critical hits, misses,
  status, damage rolls, catch rolls, enemy choices, and different
  starter stats. Desync is normal, not failure.
- On desync, pause the ahead game and run a correction block on the
  behind game only, logged as a correction, until map, coordinates,
  story flags, badges, and menu state match again. That is resync.
  Then resume broadcast.
- Sync checkpoints: compare states at every gym door, badge, route
  change, and story beat, and log match or correction at each one.
- The Spear Pillar legendary fight is the one forced split: Dialga and
  Palkia are different fights. Play each separately, then resync.
- Log every broadcast as one decision with two executions, and every
  correction block with its reason. The log must show mirroring was the
  method, not two separate playthroughs edited together.

## Parallel builder, Del's setup Dec 20, 2026

Buffy plays now on the reader as it stands. She does not wait for a
perfect reader. A separate OpenCode agent builds the remaining reader
pieces in parallel, using its own sub-agents to hunt offsets and verify
fields in separate lanes.

Rules that keep the run clean:
- Freeze the reader version Buffy plays on. Name it in the action log.
- The builder works in a separate copy. It never touches Buffy's saves,
  state files, or action log, and never plays either game.
- One integrator owns merging builder output. Sub-agents propose,
  the integrator verifies against the screen, then merges.
- A new or fixed read swaps in only at a clean stopping point, never
  mid-battle, and the swap is logged with the new version name.
- If a swapped-in read disagrees with the screen, revert to the frozen
  version and log the failure. The run never depends on an unverified
  read.

## Farming while waiting, clarified Dec 20, 2026

Buffy farms on her own Diamond and Pearl saves while the reader is
finished. Farming is hers: levels, items, and money on the run saves
come from Buffy playing, in mirror mode, logged like everything else.

The OpenCode sub-agents play only scout saves. They map routes and
trainers and gather reader information, then pass that information to
Buffy. They never play, farm, or progress Buffy's run saves. That line
is what keeps the claim true: one agent, Buffy, beat both games.
Tool building and scouting are declared method. Playing her saves
would not be.

Once the reader is fully built and verified, Buffy stops farming and
runs the badges and the ending on the finished reader.

## Parallel execution speed rules, Dec 21, 2026

Del corrected Buffy live: healing and saving were being done one game
at a time. That is waste. Mirror mode means parallel by default, serial
only when the games have actually diverged or the next decision depends
on different outcomes.

Rule: same intent, same input sequence, issued to both games before
waiting on either result, then join at a barrier and compare state.
Real mirror does not mean same frame. It means neither game waits for
the other to finish a deterministic task.

Always parallel, no excuse for serial:
- Reading both states, screenshots, log and state-file updates
- Pokemon Center healing, in-game saving, entering and exiting buildings
- Dialogue advance and cutscenes with the same prompt in both games
- Menu work from the same starting menu: bag, party reorder, bike,
  repel, fly destination, Poketch, town map
- Shopping the same list and quantities, selling the same items
- PC deposit, withdraw, and box moves when party and box slots match
- Teaching the same TM or HM to the same party slot
- Using the same outside-battle item on the same party slot
- Walking, running, cycling, doors, stairs, elevators, and gym puzzles
  on safe tiles with no encounter chance
- Talking to the same NPC for heal, shop, quest, or story dialogue
- Battle intro, sending out, and selecting the same move slot
- Copying and backing up save files after the in-game save completes

Broadcast in parallel, verify after:
- Every battle turn where the decision is the same. Issue both moves
  before reading either result. Do not wait for Diamond's damage roll
  to decide Pearl's identical move.
- Grass, cave, and water movement, with repel active and bike or
  running shoes on. Encounters will desync sometimes. That is normal.
- Catch attempts with the same ball, fishing, level-ups, evolutions,
  and move-learn prompts. Same input, then compare.
- Trainer battles with the same team and move plan, using high-accuracy
  moves so misses do not split the games.

Serial or correction only:
- One game in battle and the other not, one Pokemon fainted, statused,
  out of PP, or below the heal threshold while the other is fine
- Different enemy, different HP band, different item count, money,
  party order, box state, dialogue branch, or NPC position
- One catch succeeded and the other failed. Correct only the failed
  game. Never redo both.
- Version exclusives and the Dialga versus Palkia split
- Any prompt that appears in one game and not the other: egg hatch,
  poison faint while walking, PC box full, Pokedex entry, evolution

Speed architecture:
1. Batch every action as a pair in one tool block. Queue both games
   before polling either. Awaiting Diamond, then sending Pearl, is the
   serial bug Del corrected.
2. Run deterministic segments as macros, not step-by-step agent turns.
   One segment order, for example enter center, heal, exit, save, runs
   concurrently in both games and returns end state plus exceptions.
3. Join only at barriers: gym door, badge, route change, Pokemon
   Center, before a boss, after a battle. Compare map, coordinates,
   story flags, badges, and menu state there. Do not stop to verify
   after every step.
4. Exception-driven play. Keep mirroring until the reader flags a real
   mismatch in map, menu, battle state, party slot, faint, or status.
   Small HP, level, money, or item differences do not need resync if
   the next decision is still the same.
5. Use tolerance bands, not exact equality. Heal both when either game
   drops below the threshold. Buy both up to the same target stock.
   Farm both into the same level range, not the same exact level.
6. Standardize everything that can drift: same party order, same move
   order, same inventory targets, same game settings in both games
   (fast text, battle animations off, battle style Set), and reset the
   menu cursor to a known position at barriers by closing and
   reopening the menu.
7. Prevent desync where it is cheap: repel in grass, caves, and water;
   overlevel so trainer fights end in one hit; prefer 100 percent
   accuracy, high-PP moves with no recoil, confusion, or self-status;
   catch only shared species the team actually needs.
8. While animations and dialogue run in both games, plan the next
   segment. Planning, logging, screenshots, and save backups never
   wait for gameplay, and gameplay never waits for them.
9. One writer owns the shared action log. Parallel game actions are
   fine. Parallel writes to the same log file are not. Queue log lines
   and append them in order.
