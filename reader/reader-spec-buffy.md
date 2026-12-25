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
7. Soak check. One hour alternating blocks between games with no reader
   crash, no stale read, and no unlabeled log line.

Record every verification result, pass or fail, in the repo. A field is
trusted only after its check passes in that game.

## Play pattern once verified

- Alternate in blocks: a route, a gym, or a story beat in one game, then
  a block in the other. Do not switch every single move.
- Before each block, re-read state for that game and restate team, HP,
  location, and goal in the log. This is the guard against mixing games.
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
