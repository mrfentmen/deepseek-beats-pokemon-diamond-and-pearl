# Play rules — operator's standing orders (Buffy's live pair :6060 Diamond / :4040 Pearl)

Set by the operator on 2026-12-22, right after Pastoria Gym (4 badges each). They apply to every
play session on the live pair and to any agent that plays, edits or documents the DP play lane.

1. **Always ride the Bicycle.** Every `go_to` / `step` passes `"bike": true`
   (`{"type":"go_to","target":…,"bike":true}`, `{"type":"step","direction":…,"tiles":N,"bike":true}`).
   The Bicycle is in the bag (`item:450`); the harness mounts/dismounts it automatically and steps
   off on ice. Where cycling is forbidden the walker says so in the notes and walks.
2. **Always save the game.** `save_game` on both games after every heal, purchase, gym, story
   beat and before any long leg or risky action (overworld only — inside the Pokécenter also fine).
3. **Both games in sync — mirror everything.** Diamond and Pearl are the same run: one decision
   → the same action on both. Healing is mirrored (both `heal` at the same Pokécenter), buying is
   mirrored (same item, same count, both marts), battles and story mirrored. After a mirrored
   action verify position / money / team on both; a mismatch is fixed before going on.
4. **Level target: every Pokémon in both parties to level 70–80.** All six slots in both games.
   Lead the lowest-level alive Pokémon in wild/trainer fights; Infernape is the safety net.
5. **Money → Ultra Balls → higher-level captures.** Farm trainer battles for money; spend it on
   Ultra Balls (Master Balls when they can be got) and catch higher-level Pokémon with them.
6. **Use the `overthink` skill** for the whole session (bias to action, short deliberation),
   with `ponytail` (smallest complete change).
7. **No command longer than 15 / 30 / 45 / 60 seconds.** Every foreground shell command carries
   a timeout of at most 60 s (use 15, 30, 45 or 60). Longer jobs run in the BACKGROUND with a
   log under `.harness/logs/` and are polled.
