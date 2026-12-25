# Agent A phase-2 — typed blockers carried into Agent B's live run

Status: **offline pre-staging**. Every item below was observed by **Agent A**, not by Agent B;
no live run by Agent B has happened yet. Nothing here is a permission to press past a typed
refusal. If B14–B16 hit one of these live, re-read `get_state.actions` + screenshot, append the
exact excerpt with timestamp and game, and stop.

Gate status (2026-12-20 check): A's phase-2 report is now **FINAL**, but its gate table has
**RED rows 11 (live starter) and 12 (live battle)**. Green: launch/preflight, intro → overworld both
ROMs, `set_options`, `save_game`, clean stop. `dp_acceptance_readiness.py` exits 1 on those two RED
rows, so B14–B16 stay blocked. The blocker below is the final-report version.

Final report row 11 (verbatim key line): `A14 starter10 ... ended EXIT=1 pinned at the Twinleaf
(110,867) trigger (Interrupted(by=SCRIPT ... stepped on a scene trigger at 110,867), bypass west
walked 6 tile(s) west, now at 104,868 then re-crossed to (110,868))`. Cause per S-github-decomp:
the guitarist script never clears its gate var. Needs pathfinding/scene handling, not more presses.
Row 12: no party at bedroom overworld → no live battle transcript.

## 1. Starter / briefcase (A14, library-probe transport, not MCP)

`.harness/agent-reports/A14.md` §2: live drive reached `field=411(Twinleaf) x=116 y=886` and was
pinned on the mom doorstep trigger; the interruption refired **19 times in run 9**. Bypasses west,
north and east all re-crossed or slid back. Briefcase was never reached. `choose_starter` over MCP
was **not** claimed (shipped jar predates the decoder → Hidden).

Verbatim blocker from A14 §"Blockers":
> 2. Starter walk (Task 2): Twinleaf mom trigger (110,867) refires after full dialogue advance;
>    west/north/east bypasses all re-cross or slide back to the doorstep. A11/A4 script-trigger work.

## 2. `go_to` after the first warp (A15, library-probe transport, not MCP)

`.harness/agent-reports/A15.md` §"Live attempt", Diamond Rev 5, isolated dir
`.harness/probe-data-diamond-a15`, exit 1 by design:

> STOP action go_to(Lake Verity) failed at frame 48294: Interrupted(by=UNKNOWN_SCREEN, performed=10 step(s) (took warp:0 at 8,4 (Twinleaf Town (Twinleaf Rival House 2F)) → Twinleaf Town (Twinleaf Rival House 1F) (59,76)))

Intro/naming/TV drove clean with `unknowns=0` before this. A15 stopped, no blind retry.

## 3. Live battle drive stopped by paused app window (A13, MCP transport)

`.harness/agent-reports/A13.md` §4: Diamond driven over MCP from intro to Twinleaf Town outdoor
(116,885) with typed actions. The app window was then paused by the human observer (`PAUSED` /
`HUMAN_DRIVING` on every act), so Route 201 / Lake Verity / Starly battle was not reached.
Three `press(a)` probes returned the same `PAUSED` error; instance was stopped clean instead.
Battle cursors and prompts were decoded/fixture-tested, but a full live battle is **not** claimed.

## 4. Field menus and driver gaps still listed fail-closed by A16 draft

the phase-2 harness report (PREP-DRAFT) §3 lists, pending final:
`partyRead=false` → field moves `NotSupported`; DP bag pocket labels vs common ids until renamed;
move-learn/level-up/evolution/post-battle `Battle(ANIMATION)`; `vs_seeker` absent (driver fails
closed with `RuntimeError`); signposts `Animation(CUTSCENE)`; `hiddenItemFlagBase=-1`;
`fnMapTransitionTasks=emptySet()`. Treat each as fail-closed until A's final report retests it.

## 5. Rules when any of these recur in B14–B16

1. Do not press blindly. Read `screen.kind`, `state.actions`, screenshot.
2. Record game, timestamp, exact screen excerpt and the exact refused action here.
3. Stop that tier; report to Agent A. Continue only with A's typed fix or an approved manual
   screenshot fallback that does not forge state.
4. Never mark a tier `[LIVE]` on a refusal, a fixture, or a library-level probe.
