# DP Dual-Play — Progress Tracker: Pearl (APAE)

Run log for Pearl only. Source template: `docs/PROGRESS_TEMPLATE.md`. Goals/checkpoints:
`docs/DUAL_PLAY_PLAN.md §5`. Save paths: `docs/RUNBOOK.md §6`, re-check at first live save.
Run ops: `docs/RUNBOOK.md`. Evidence copy convention: `evidence/pearl/README.md`.

**Status: tier 0 — not started. All rows below are UNVERIFIED-LIVE.** No MCP drive has been
performed. **Blocked until Agent A's phase-2 gate is green**:
the phase-2 harness report and A11–A16 do not exist yet; ports
3030/4040 are free. A10 phase-1 proved only intro/launch/stop/preflight at the MCP level and
intro→naming→overworld at **library** level; `set_options`, `save_game`, `go_to`, `interact`,
battle/`attack`, `choose_starter`, `vs_seeker` remain FAIL-CLOSED (A10 §2–§3). Do not tick a
box from a plan target — write the observed `get_state` value and a screenshot slot.

## Game identity (fill once)

| Field | Value |
|---|---|
| ROM / code | `Pokemon - Pearl Version (USA) (Rev 5).nds` / `APAE` |
| MCP URL | `http://127.0.0.1:4040/mcp` |
| Session file | `tools/.mcp_session.pearl` |
| Data dir | `.harness/pearl-data` |
| Save path (verify live) | `.harness/pearl-data/saves/Pokemon - Pearl Version (USA) (Rev 5).dsv` (+ `.sav`) |
| Evidence dir | `evidence/pearl/` |
| Profile (from preflight) | `<pokemon-pearl>` |
| Player / rival name | `<UNVERIFIED-LIVE>` (library probe used Ash / Barry) |
| Preflight OK (date) | `<proven at intro A10 §1.6; re-run this session>` |
| Options fast/off/set verified | `[ ]` |
| Reader battler move strings carry id/type/power/pp | `[ ]` |

## Tier tracker

Legend: `not started` / `in progress` / `saved` / `done`. `saved` = overworld save + evidence
copy + this row updated. Switch only when both games show `saved` for the same tier.

| Tier | Milestone / boss | Status | Badge # | Party Lv (lead→) | Save tag / UTC folder | Notes / fallback used |
|---|---|---|---|---|---|---|
| 0 | Roark / Coal | not started | 0/8 | — | — | |
| 1 | Gardenia / Forest + Bicycle | not started | 0/8 | — | — | |
| 2 | Maylene / Cobble + Fly + Vs. Seeker | not started | 0/8 | — | — | |
| 3 | Wake / Fen + Defog | not started | 0/8 | — | — | |
| 4 | Fantina / Relic + Surf + Barry 2 | not started | 0/8 | — | — | |
| 5 | Byron / Mine + Library event + Barry 4 | not started | 0/8 | — | — | |
| 6 | Candice / Icicle + Rock Climb + TM13 | not started | 0/8 | — | — | |
| 7 | Lakes → HQ → Spear Pillar + Cyrus | not started | 0/8 | — | — | |
| 8 | Volkner / Beacon → Victory Road → Barry 5 → E4 → Cynthia → HoF | not started | 0/8 | — | — | |

Current tier: `0` · Last checkpoint: `<none>` · Next switch target: `<tier 0 Roark>`.

## Proven commands per checkpoint (record these exact fields/actions)

From `pokemon-diamond/`. One client per game; no cross streams. Do not invent values.

```bash
# preflight — PROVEN-INTRO-SMOKE (A10 §1.6), re-run each session
python3 tools/agent/dp_dual_preflight.py --games pearl

# read state at every step and checkpoint
MCP_URL=http://127.0.0.1:4040/mcp MCP_SESSION_FILE=tools/.mcp_session.pearl \
  python3 tools/agent/mcp_client.py state

# bounded dry-run checkpoint turn (READ only, sends nothing)
python3 tools/agent/dp_dual_orchestrator.py --stage "tier0 Roark saved" --dry-run

# real checkpoint turn (UNVERIFIED-LIVE for gameplay; saves before switch)
python3 tools/agent/dp_dual_orchestrator.py --games diamond,pearl --stage "tier0 Roark saved"
```

At every checkpoint write down, from the `get_state` JSON: `screen.kind` (must be exact
`overworld` before any `save_game`/switch), `position` (map + x/y/facing), `badges` (count),
`team[]` (name/level/hp cur-max/types/moves), `bag[]`, `money`, `options` (`text_speed=fast`,
`battle_scene=off`, `battle_style=set` and the `set_options` action `= now`), `actions[]`
(the typed targets actually used), and for battles `battle.battlers[].moves` with
`move:<id> Name (Type, category, power N, ...) pp/max` — absent type/power means
`BATTLE_DATA_MISSING`, a hard stop. Record the act result (`ok`/`saved` or typed error) and
the evidence folder from `evidence/pearl/README.md`.

Tier-specific must-observe values:

| Checkpoint | `get_state` fields that must be observed |
|---|---|
| After naming / first overworld | `screen.kind=overworld`, `position.map=415` Twinleaf, x=4 y=6 (library probe); `options` if set_options landed; one transient `0x0204B0A0` Unknown is expected on field load |
| After starter | `team[]` contains Chimchar/Infernape line (level ≥5); `bag[]` present; `actions[]` from state only |
| T0 Coal | `badges` count = 1 (Coal), `bag[]` has HM06 Rock Smash + TM76, Rock Smash in a team move, Starly/Bidoof/Shinx in `team[]`/caught log |
| T1 Forest + Bicycle | `badges` count = 2, `bag[]` has HM01 Cut + Bicycle + Works Key + Pokétch, Cut in team moves |
| T2 Cobble + Fly | `badges` = 3, `bag[]` has HM02 Fly + HM04 Strength + Vs. Seeker, Fly in Staraptor moves |
| T3 Fen + Defog | `badges` = 4, `bag[]` has HM05 Defog, Defog on Staraptor |
| T4 Relic + Surf | `badges` = 5, `bag[]` has HM03 Surf + Old Charm, Surf in Gastrodon moves; `go_to` surf route succeeds |
| T5 Mine + Library | `badges` = 6, Strength used, Library event flag from on-screen state |
| T6 Icicle + TM13 | `badges` = 7, `bag[]` has HM08 Rock Climb, TM13 Ice Beam in Gastrodon `team[].moves` |
| T7a pre-pillar / T7b post-pillar | T7a: overworld save before pillar; T7b: story flag + `badges` unchanged; **Palkia Lv47** (Pearl) in `state.battle` |
| T8 Beacon / League PC / HoF | `badges` = 8, `bag[]` has HM07 Waterfall, League PC stock, HoF + credits; final save copied |

## Per-tier evidence log — Tier 0 — status: not started

### Pearl (4040)
- [ ] Objective read from `DUAL_PLAY_PLAN.md §5 Tier 0`
- [ ] Pre-step: `get_state` sane (`overworld`, position, badges, team, bag, actions)
- [ ] Route steps completed: `<...>`
- [ ] Catches this tier: `<...>`
- [ ] Trainers beaten: `<...>`
- [ ] Level target met: target Lv14 → observed lead `<...>`, team `<...>`
- [ ] HM/TM checklist: `<...>`
- [ ] Items/shopping: `<...>`
- [ ] Boss counter used / result: `<Roark idx246>` → badge `<Coal>` count `<n>/8`, TM76
- [ ] Healed at PC after boss: `[ ]`
- [ ] `save_game` on overworld: `[ ]` → save path `<...>` (FAIL-CLOSED until A's gate green)
- [ ] Evidence copy: `evidence/pearl/<UTC>/` with `<ROM basename>.sav`/`.dsv` + get_state.txt + manifest.md
- [ ] Screenshot log slots filled
- [ ] Fallback used: `<STUCK / puzzle screenshot / manual route / none>`
- [ ] LIVE STATUS: `UNVERIFIED-LIVE` → `<observed value + screenshot slot>` only after a real MCP drive

### D/P divergence this tier
`<none>` (only hard split is T7: Palkia in Pearl, Dialga in Diamond)

### Switch record
- [ ] Diamond at checkpoint, saved + evidence + tracker updated → switch
- [ ] Pearl at same checkpoint, saved + evidence + tracker updated → switch
- [ ] Both at tier 0 `saved`; next tier may begin

(Tiers 1–8: copy the Tier 0 block from `docs/PROGRESS_TEMPLATE.md §Per-tier evidence log` when
that tier starts; do not pre-fill observations.)

## Screenshot log slots

| Slot | Game | Path | Tier / step | Why captured | State summary |
|---|---|---|---|---|---|
| S001 | pearl | `evidence/pearl/shots/<UTC>_tier0_roark_saved.png` | 0 / Roark save | checkpoint | `<UNVERIFIED-LIVE>` |
| S002 | pearl | `<...>` | `<...>` | `<...>` | `<...>` |

## Boss battle log

| Game | Tier | Boss (trdata idx) | Party order + levels (from `state.battle`) | Trainer items | Our counter | Result | Evidence screenshot |
|---|---|---|---|---|---|---|---|
| pearl | 0 | Roark (246) | `<UNVERIFIED-LIVE>` | POTION ×2 (docs/BOSSES.md) | `<...>` | `<...>` | `<S001>` |

## Key-item / HM checklist (Pearl)

| Item | Tier | `[ ]` | Source tag |
|---|---|---|---|
| Pokétch (3 Jubilife clown Coupons → President) | 0 | `[ ]` | WEB `ITEMS §6` |
| HM06 Rock Smash (Oreburgh Gate) | 0 | `[ ]` | WEB + DECOMP gate |
| Works Key / HM01 Cut / Bicycle | 1 | `[ ]` | WEB + DECOMP gate |
| HM04 Strength / Vs. Seeker / HM02 Fly | 2 | `[ ]` | WEB + DECOMP gate |
| HM05 Defog → Staraptor | 3 | `[ ]` | WEB + DECOMP gate/compat |
| Old Charm / HM03 Surf | 4 | `[ ]` | WEB + DECOMP gate |
| HM08 Rock Climb / TM13 Ice Beam | 6 | `[ ]` | mixed — `ITEMS §1` |
| Galactic Key / Master Ball (verify `bag[]`) | 7 | `[ ]` | WEB |
| HM07 Waterfall | 8 | `[ ]` | WEB + DECOMP gate |

## Stop condition (final) — UNVERIFIED-LIVE

- [ ] Pearl: 8/8 badges, Spear Pillar + Cyrus, Barry final, E4 + Cynthia, Hall of Fame + credits, final save in `evidence/pearl/`.
- [ ] Diamond: same, final save in `evidence/diamond/`.
- [ ] **16 badges total — STOP after both credits. No post-game.**
