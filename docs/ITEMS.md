# Pokémon Diamond / Pearl — Item Verification (B4)

Scope: verify item claims used by `GAME_INFO.md`, `BEAT_PLAN.md`, `DUAL_PLAY_PLAN.md`. One-file report; no shared docs edited.

## 0. Source legend (read this first)

| Tag | Meaning |
|---|---|
| `DECOMP` | Verified in `tools/pokediamond/` source or extracted JSON. Exact file/line given. |
| `WEB` | Verified only from a public guide. URL given. **Not** decomp-verified. |
| `ROM-BINARY-ATTEMPT` | Data lives in binary NARC script/event files; parser attempted but not completed. Do not treat as confirmation. |
| `UNVERIFIED` | Tried parseable sources; no confirmation. Stated explicitly. |

Rule applied: a web guide is never treated as decomp confirmation. Location data (who gives an item, which tile holds a TM) is in binary event/script NARCs (`files/fielddata/eventdata/zone_event_release/`, `files/fielddata/script/scr_seq_release/`); the decomp ships no parser for those, so those rows are tagged `WEB` even when a guide agrees with the docs.

---

## 1. CRITICAL — TM13 Ice Beam placement

**Verdict: the docs' claim is CORRECT, but only partly decomp-verifiable. Fix the wording as shown.**

| Part of claim | Verdict | Evidence |
|---|---|---|
| "10,000 coins at Veilstone Game Corner" | **DECOMP** | `arm9/src/scrcmd_prizes.c:7-27`, table `gGameCornerPrizes[19][2]`; line 23 is `{ ITEM_TM13, 10000 }`. `include/constants/items.h:565` = `ITEM_TM13 340`. |
| "NOT in Veilstone Department Store" | **DECOMP** | `arm9/src/scrcmd_mart.c`: the only two TM-shop arrays are `UNK_020F4134` (lines 131-139: TM38/25/14/22/52/15) and `UNK_020F4182` (lines 196-205: TM83/17/54/20/33/16/70), both referenced by `sSpecialMartPointers` (lines 317-337). `ITEM_TM13` appears in neither. No other TM array exists in the file. |
| "field item on Route 216, east of Skier Andrea, needs Rock Climb" | **WEB** (not decomp) | Bulbapedia, *List of TM and HM locations in Generation IV*: TM13 → "Route 216, Veilstone Game Corner" (https://bulbapedia.bulbagarden.net/wiki/List_of_TM_and_HM_locations_in_Generation_IV); *Sinnoh Route 216* item table: "TM13 (Ice Beam) — East of Skier Andrea (requires Rock Climb) — D P" (https://bulbapedia.bulbagarden.net/wiki/Sinnoh_Route_216); *DP Walkthrough Part 16*: "TM13 (Ice Beam) — Uppermost level, east of the easternmost tree (requires Rock Climb) — D P" (https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_Diamond_and_Pearl/Part_16). |

**ROM-BINARY-ATTEMPT for Route 216:** `arm9/src/map_header.c:467` maps `MAP_ROUTE_216` → `NARC_zone_event_release_narc_0368_bin` → `files/fielddata/eventdata/zone_event_release/narc_0368.bin` (540 bytes). The file is a binary event stream with no accompanying struct/parser in `include/` or `arm9/src/`; I inspected the bytes but could not safely decode an item-placement record. So the tile is **WEB**, not decomp-verified. Also note a caution: Bulbapedia's *Veilstone Department Store* page shows "TM13 (Ice Beam) $3,000" in a later-generation remake cashier block; that is **not** Diamond/Pearl. The Gen IV TM Corner lists are the two arrays above and contain no TM13.

**Wording fix (for lead):** current DUAL_PLAY_PLAN.md line 86-88 says "TM13 Ice Beam is **not** in the Veilstone Department Store. It is on Route 216 northeast, east of Skier Andrea (needs Rock Climb, so after badge 7), or 10,000 coins at the Veilstone Game Corner." → Keep it, but tag precisely: "**DECOMP** for not-in-Dept-Store and 10,000-coin Game Corner price (`scrcmd_prizes.c:23`, `scrcmd_mart.c:131-139,196-205`); **WEB** for Route 216 tile east of Skier Andrea requiring Rock Climb". Remove any implication that the Route 216 tile is decomp-confirmed.

**Bonus DECOMP:** `Gastrodon` can learn TM13 (`files/poketool/personal/personal.json` idx 423, `tms[]` contains `13`), so the "teach to Gastrodon before League" plan is valid.

---

## 2. HMs — acquisition + badge gates

Badge gates are fully **DECOMP** from `arm9/src/field_move.c` (each `FieldMove_Check*` function calls `PlayerProfile_TestBadgeFlag` with the badge shown). Badge indices from `include/constants/badge.h`. Givers/locations are **WEB**.

| HM | Move | Giver / location (source) | Badge to USE (DECOMP) | Gate proof |
|---|---|---|---|---|
| HM06 | Rock Smash | Hiker, Oreburgh Gate (WEB: Bulbapedia HM list) | Coal | `field_move.c:367` `BADGE_COAL` |
| HM01 | Cut | Cynthia, in front of Galactic Eterna Building (WEB: DP Walkthrough Part 6) | Forest | `field_move.c:200` `BADGE_FOREST` |
| HM02 | Fly | Inside Team Galactic Warehouse, Veilstone, after tag battle with grunts (WEB: https://wiki.pkmn.sh/guides/sinnoh/22-galactic-warehouse) | Cobble | `field_move.c:232` `BADGE_COBBLE` |
| HM05 | Defog | Man inside Great Marsh, Pastoria (WEB: Bulbapedia HM list) | Fen | `field_move.c:335` `BADGE_FEN` |
| HM03 | Surf | Cynthia's grandmother, Celestic Town, after ruins grunt + Old Charm delivery (WEB: Bulbapedia HM list; Old Charm page) | Relic | `field_move.c:265` `BADGE_RELIC` |
| HM04 | Strength | Top floor, Lost Tower, Route 209 (WEB: Bulbapedia HM list) | Mine | `field_move.c:303` `BADGE_MINE` |
| HM08 | Rock Climb | Field item, Route 217 snowfield (WEB: Bulbapedia HM list — "Route 217", **not** Route 216) | Icicle | `field_move.c:431` `BADGE_ICICLE` |
| HM07 | Waterfall | Jasmine, north beach, Sunyshore, **after defeating Volkner** (WEB: Bulbapedia Jasmine / Sunyshore City / HM07) | Beacon | `field_move.c:399` `BADGE_BEACON` |

HM IDs **DECOMP**: `include/constants/items.h:645-652` (`ITEM_HM01 420` … `ITEM_HM08 427`). HM IDs in `personal.json` `hms[]` are 1-based HM numbers.

**Correction to GAME_INFO.md §4 line 69 / DUAL_PLAY_PLAN.md §3 line 83 / BEAT_PLAN.md §6 line 82:** "HM08 Rock Climb — Route 217 snowfield item" is right; keep. (Bulbapedia also says Route 217, not 216.)

---

## 3. Gym-leader TM prizes

Prize identity is **WEB** (three independent guides agree); gate badge is **DECOMP** (§2). The prize assignment itself is stored in binary trainer/script data and is **UNVERIFIED from decomp**.

| Badge / Leader | TM | Move | Location | Source |
|---|---|---|---|---|
| Coal / Roark | TM76 | Stealth Rock | Oreburgh Gym | WEB: Smogon DP TM guide https://www.smogon.com/ingame/guides/dp-tms; PokemonDB https://pokemondb.net/diamond-pearl/tms |
| Forest / Gardenia | TM86 | Grass Knot | Eterna Gym | WEB (same URLs) |
| Cobble / Maylene | TM60 | Drain Punch | Veilstone Gym | WEB (same URLs) |
| Fen / Wake | TM55 | Brine | Pastoria Gym | WEB (same URLs) |
| Relic / Fantina | TM65 | Shadow Claw | Hearthome Gym | WEB (same URLs) |
| Mine / Byron | TM91 | Flash Cannon | Canalave Gym | WEB (same URLs) |
| Icicle / Candice | TM72 | Avalanche | Snowpoint Gym | WEB (same URLs) |
| Beacon / Volkner | TM57 | Charge Beam | Sunyshore Gym | WEB (same URLs + Bulbapedia DP Walkthrough Part 19) |

TM IDs **DECOMP** (`include/constants/items.h`): TM13 340 (:565), TM57 384 (:609), TM65 392 (:617), TM86 413 (:638), TM91 418 (:643).

**Compatibility trap (DECOMP, `files/poketool/personal/personal.json`):** `LUXRAY` idx 405 `tms[]` does **not** contain `65`. TM65 Shadow Claw cannot be taught to Luxray. Level-up Dark coverage is fine: `files/poketool/personal/wotbl.json` idx LUXRAY has `BITE` Lv13 and `CRUNCH` Lv35. Keep Bite/Crunch as the Fantina answer; do not plan "teach TM65 to Luxray".

---

## 4. TM / HM compatibility of planned team (DECOMP)

Source: `tools/pokediamond/files/poketool/personal/personal.json` (`tms[]`, `hms[]`), species indices as shown. `hms[]` value N = HM0N.

| Mon (idx) | Key TMs | HMs it can learn | Notes |
|---|---|---|---|
| Infernape (392) | TM13 no; TM76 yes; TM86 yes; TM65 yes | 1 Cut, 4 Strength, 6 Rock Smash, 8 Rock Climb | No Surf/Waterfall/Defog/Fly. |
| Staraptor (398) | TM40 Aerial Ace yes; TM13 no; TM86 no | **2 Fly, 5 Defog** | Only planned team member that can learn HM05 Defog. |
| Luxray (405) | TM57 Charge Beam yes; TM24 Thunderbolt yes; **TM65 no** | 4 Strength only | Bite Lv13 / Crunch Lv35 from `wotbl.json`. |
| Gastrodon (423) | **TM13 Ice Beam yes**; TM55 Brine yes; TM26 Earthquake yes | 3 Surf, 4 Strength, 6 Rock Smash, 7 Waterfall | No Defog. Ice Beam-on-Gastrodon plan is valid. |
| Roserade (407) | TM86 Grass Knot yes; TM53 Energy Ball yes | 1 Cut only | Earth Power plan n/a (see §10). |
| Bronzong (437) | TM91 Flash Cannon yes; TM74 Gyro Ball yes | 4 Strength, 6 Rock Smash | Good HM helper. |
| Bibarel (400) | TM13 yes | 1 Cut, 3 Surf, 4 Strength, 6 Rock Smash, 7 Waterfall, 8 Rock Climb | **No HM05 Defog.** |

**Correction (DECOMP):** GAME_INFO.md §5 line 84, BEAT_PLAN.md stage rules line 19, and DUAL_PLAY_PLAN.md §3 line 66 all say Bibarel carries "Defog". False — Bibarel `hms[] = [1,3,4,6,7,8]`. Defog must go on Staraptor (`hms[] = [2,5]`). Unless a different Defog carrier is caught, route plan needs Staraptor to hold both Fly and Defog.

Other level-up values in docs, checked against `wotbl.json`: Infernape Close Combat is **Lv41**, not Lv36 (GAME_INFO.md line 78); Staraptor Close Combat is **Lv34**, not Lv53 (line 79); Infernape Flare Blitz Lv57 ✓; Staraptor Brave Bird Lv49 ✓; Luxray Bite Lv13 / Crunch Lv35 ✓. Gastrodon has **no Earth Power** level-up move; use TM26 Earthquake (in `tms[]`) for the Byron/Volkner ground answer.

---

## 5. Poké Mart stock and prices

Prices **DECOMP** from `files/itemtool/itemdata/item_data.json` (441 items; fields `name`, `price`, `pocket`). Availability **DECOMP** from `arm9/src/scrcmd_mart.c:284-310` (`sNormalMartBadgeThresholds`) and `:349-397` (`ScrCmd_NormalMart`, badge count → param 1..6).

Normal Poké Mart: badge count → param: 0→1, 1-2→2, 3-4→3, 5-6→4, 7→5, 8→6. Item listed when `param >= threshold`.

| Item | Price | Pocket | Available from | Source |
|---|---|---|---|---|
| Poké Ball | 200 | Balls | 0 badges | DECOMP (scrcmd_mart.c:286; item_data.json) |
| Potion | 300 | Medicine | 0 badges | DECOMP (:290) |
| Antidote | 100 | Medicine | 0 badges | DECOMP (:298) |
| Paralyze Heal | 200 | Medicine | 0 badges | DECOMP (:299) |
| Super Potion | 700 | Medicine | 1 badge | DECOMP (:291) |
| Awakening / Burn Heal / Ice Heal | 250 each | Medicine | 1 badge | DECOMP (:300-302) |
| Escape Rope | 550 | Items | 1 badge | DECOMP (:305) |
| Repel | 350 | Items | 1 badge | DECOMP (:307) |
| Great Ball | 600 | Balls | 3 badges | DECOMP (:287) |
| Revive | 1500 | Medicine | 3 badges | DECOMP (:296) |
| Super Repel | 500 | Items | 3 badges | DECOMP (:308) |
| Ultra Ball | 1200 | Balls | 5 badges | DECOMP (:288) |
| Hyper Potion | 1200 | Medicine | 5 badges | DECOMP (:292) |
| Full Heal | 600 | Medicine | 5 badges | DECOMP (:303) |
| Max Repel | 700 | Items | 5 badges | DECOMP (:309) |
| Max Potion | 2500 | Medicine | 7 badges | DECOMP (:293) |
| Full Restore | 3000 | Medicine | 8 badges only | DECOMP (:294) |

Not sold in any mart: Master Ball (`price 0`, item_data.json). Secret Potion is key-item pocket (`price 0`).

**Veilstone Department Store** uses `ScrCmd_SpecialMart` arrays (not badge-gated), **DECOMP** `scrcmd_mart.c`:
- `UNK_020F41FE` (:268-282): Poké Ball, Great Ball, Ultra Ball, Escape Rope, Poké Doll, Repel, Super Repel, Max Repel, 4 mail types. So **Ultra Balls and Max Repel can be bought there before 5 badges** — useful correction to "wait for badge 5" (WEB cross-check: Bulbapedia Veilstone Department Store, Gen IV left cashier).
- `UNK_020F41E6` (:253-266): Potion → Max Potion, Revive, Antidote, Paralyze Heal, Burn Heal, Ice Heal, Awakening, Full Heal. **No Full Restore** in Dept Store either.
- `UNK_020F4182` (:196-205) and `UNK_020F4134` (:131-139): the 13 TM-Corner TMs listed in §1; no TM13.

---

## 6. Story / key items

IDs **DECOMP** (`include/constants/items.h`). Acquisition is **WEB** (binary script NARC, not parsed).

| Item | ID (DECOMP) | Acquisition (WEB source) | Need? |
|---|---|---|---|
| Works Key | `ITEM_WORKS_KEY 438` (:663) | Floaroma Meadow, from Honey Man after beating Galactic grunts (Bulbapedia https://bulbapedia.bulbagarden.net/wiki/Works_Key) | Yes — unlocks Valley Windworks |
| Bicycle | `ITEM_BICYCLE 450` (:675) | Eterna City, from Rad Rickshaw at cycle shop after rescuing him/Jupiter fight in Galactic Eterna Building (Bulbapedia Rad Rickshaw's Cycle Shop) | **Yes — mandatory for Route 206 Cycling Road** |
| Galactic Key | `ITEM_GALACTIC_KEY 440` (:665) | Galactic Warehouse Underpass, Veilstone, before HQ (Bulbapedia https://bulbapedia.bulbagarden.net/wiki/Galactic_Key) | Yes — Warehouse/HQ doors |
| Old Charm | `ITEM_OLD_CHARM 439` (:664) | Route 210, from Cynthia after curing Psyduck; delivered to grandmother at Celestic ruins (Bulbapedia https://bulbapedia.bulbagarden.net/wiki/Old_Charm) | Yes — Surf trigger |
| Coupons 1/2/3 → Pokétch | `ITEM_COUPON_1 460` (:685) | Three clowns in Jubilife (behind Poké Center; outside Pokétch Co.; in front of Jubilife TV), answer trivia "yes"; redeem with Pokétch Co. President. **Not from Rowan, not from TV station man.** (Bulbapedia Coupon / DP Walkthrough Part 3) | Yes (optional utility, but plan uses it) |
| Vs. Seeker | key item (binary script) | **Route 207, from Dawn/Lucas at end of Cycling Road / Route 206 junction (D P)** — NOT Jubilife TV station. (Bulbapedia https://bulbapedia.bulbagarden.net/wiki/Vs._Seeker; Sinnoh Route 207) | Yes for EXP grind |
| HM07 Waterfall | `ITEM_HM07 426` (:651) | Jasmine, north beach Sunyshore, after Beacon Badge (WEB: Jasmine / Sunyshore City) | Yes — Victory Road |
| Poké Ball | `ITEM_POKE_BALL` price 200 | DECOMP mart from badge 0; WEB: 5 given on Route 202 after Sandgem lab (Dawn/Lucas catching tutorial) | Yes |
| Repel / Max Repel | prices 350 / 700 | DECOMP mart: Repel 1 badge, Max Repel 5 badges; Dept Store sells both outright | Yes (Victory Road skip-grass) |

**Corrections:**
1. GAME_INFO.md §7 line 117 "Pokétch coupon → Pokétch Co.; Vs. Seeker from TV station man" → "3 coupons from 3 Jubilife clowns → Pokétch Co. President → Pokétch. Vs. Seeker from Dawn/Lucas on Route 207 (Cycling Road junction), after Forest badge + Bicycle. Jubilife TV gives Fashion Case (after grunt battle) and a starter mask (2F), not Vs. Seeker."
2. BEAT_PLAN.md Stage 0 line 27 "Route 201 north → Rowan gives Pokétch coupon (turn in Jubilife)" → "No coupon on Route 201. In Jubilife, answer 3 clowns' trivia (all 'yes') for 3 Coupons; redeem with Pokétch Co. President."
3. BEAT_PLAN.md Stage 0 line 29 "TV station (Vs. Seeker man)" → "Jubilife TV: Fashion Case / starter mask only. Vs. Seeker later on Route 207 from Dawn/Lucas."
4. BEAT_PLAN.md Stage 2 line 45 "Cycling Road Route 206: optional shortcut, skip if reader route via 205 store" → "Bicycle is required, not optional. Get it from Rad Rickshaw in Eterna after clearing the Galactic Eterna Building (Jupiter), then Route 206 is ride-only."
5. GAME_INFO.md §7 line 122 "Celestic Ruins: grunt + mural + Old Charm → Surf from Cynthia's grandmother" → "Old Charm comes from Cynthia on Route 210 after curing the Psyduck; deliver it after the Celestic ruins grunt/mural to get Surf from her grandmother."

---

## 7. Money sources (all WEB — decomp trdata.json has no prize-money field)

| Source | Payout | Notes / URL |
|---|---|---|
| Trainer battles | class × level | Standard; `trdata.json` stores party/items but no payout field (verified by inspection), so all figures below are web. |
| Vs. Seeker rematch — Gentleman Jeremy / Socialite Reina, Route 212 by Pokémon Mansion | Jeremy $6,200 / $8,000 / $12,000; Reina $8,000 / $12,000; doubled by Amulet Coin or Luck Incense | Bulbapedia Sinnoh Route 212: https://bulbapedia.bulbagarden.net/wiki/Sinnoh_Route_212 |
| Vs. Seeker rematch — Rich Boy Trey, Route 222 | $6,880 first; $8,800/$9,600 rematch, doubled with Amulet Coin | Bulbapedia Sinnoh Route 222: https://bulbapedia.bulbagarden.net/wiki/Sinnoh_Route_222. Route 222 only opens after Spear Pillar is resolved. |
| Seven Stars Restaurant, Valor Lakefront | random wealthy patrons | WEB: GameFAQs DP money Q&A https://gamefaqs.gamespot.com/ds/925602-pokemon-diamond-version/answers/1183-where-can-i-find-money |
| Pickup ability / selling items / Underground treasures | variable | Same GameFAQs URL. Underground/out-of-scope in this plan. |

**Vs. Seeker mechanics (WEB, Bulbapedia Vs. Seeker):** 100 steps to recharge; works on previously beaten outdoor Trainers only; does **not** work indoors, in forests, or caves. Plan's "rematch beside a PC" needs an outdoor route adjacent to a town (Route 212 near Hearthome, Route 222 near Sunyshore after story).

**UNVERIFIED:** Amulet Coin / Luck Incense acquisition location in DP (not checked against parseable source or an exact guide URL this pass). Do not rely on owning one in the plan until checked.

---

## 8. Optional items / medals explicitly NOT needed

Skip (no story gating, no item needed for the planned team): Fashion Case, starter masks, accessories, Poké Doll, mail, X-items/battle vitamins, berries, contests/Super Contests, Pokéathlon medals, Amity Square, honey trees, Drifloon-Friday, Underground treasures, Safari Zone balls, Riolu egg, Exp. Share, Dowsing Machine, Old Rod, bundle of "hundreds of TMs" from Dept Store (only the two key TMs matter), Battle Tower, Pal Park, Stark Mountain, Battle Park/Frontier TMs, Master Ball (not in bag — verify `bag[]` before any legendary catch). Sources: decomp item prices/consts + WEB scope notes above.

Note: Pokétch apps (Counter, Dowsing Machine, etc.) are optional rewards from the Pokétch Co. President by badge count (WEB: DP Walkthrough Part 3); the base Pokétch itself is the only pickup in the plan.

---

## 9. Stage-by-stage "key items a driver must pick up" checklist

Source column: D = decomp-verified part, W = web-sourced location, both = mixed.

| Stage | Pick up | Why | Source |
|---|---|---|---|
| 0 | Pokédex (Sandgem lab) | story | W |
| 0 | 5 Poké Balls (Route 202 tutorial) + buy more (200) | catches | W + D (price) |
| 0 | 3 Coupons → Pokétch (Jubilife clowns/President) | utility; no gating | W |
| 0 | Town Map (Barry at Trainer School) | optional | W |
| 0 | HM06 Rock Smash (Oreburgh Gate) | first field move, Coal gate | W + D (gate) |
| 1 | HM01 Cut (Cynthia, Eterna) | tree obstacles, Forest gate | W + D (gate) |
| 1 | Bicycle (Rad Rickshaw, Eterna, after Jupiter) | **required** for Route 206 | W |
| 1 | Works Key (Honey Man, Floaroma Meadow) | Valley Windworks | W |
| 0 | TM76 Stealth Rock (Roark prize) | optional spam | W |
| 2 | HM04 Strength (Lost Tower, Route 209) | held until Mine | W + D (gate) |
| 1 | TM86 Grass Knot (Gardenia prize) | Roserade | W + D (compat) |
| 2 | HM02 Fly (Galactic Warehouse, Veilstone) | travel, Cobble gate | W + D (gate) |
| 2 | Vs. Seeker (Dawn/Lucas, Route 207) | EXP loops from here on | W |
| 2 | Potions/Repels at mart or Veilstone Dept Store | stocking | D |
| 3 | HM05 Defog (Great Marsh man, Pastoria) → teach Staraptor | Route 210 fog, Fen gate | W + D (gate + compat) |
| 3 | TM55 Brine (Wake prize) | optional | W |
| 4 | Old Charm (Cynthia, Route 210) | Surf trigger | W |
| 4 | HM03 Surf (Cynthia's grandmother, Celestic) | water routes, Relic gate | W + D (gate) |
| 4 | TM65 Shadow Claw (Fantina prize) | **not for Luxray** (compat) | W + D (compat) |
| 5 | TM91 Flash Cannon (Byron prize) | Bronzong | W + D (compat) |
| 6 | HM08 Rock Climb (Route 217 field item) | Mt. Coronet/Spear Pillar approach | W + D (gate) |
| 6 | TM13 Ice Beam — Route 216 field item (Rock Climb needed) OR 10,000 coins at Game Corner | Garchomp answer | W (tile) + D (price, compat) |
| 7 | Galactic Key (Warehouse Underpass) | HQ doors | W |
| 7 | Ultra Balls ×20 + Revives (Dept Store or mart) | legendary | D (price) + W |
| 8 | TM57 Charge Beam (Volkner prize) | optional | W |
| 8 | HM07 Waterfall (Jasmine, Sunyshore beach, post-Volkner) | Victory Road, Beacon gate | W + D (gate) |
| 9 | 15+ Hyper/Full Restore, 10 Revive, Full Heal, Max Repel | League stock | D (prices + availability) |

---

## 10. Corrections list (current → corrected)

Lead: these are the exact shared-doc lines to change.

1. **GAME_INFO.md §5 line 84** (also BEAT_PLAN line 19, DUAL_PLAY_PLAN §3 line 66)
   - Current: "Rock Smash + Cut + Strength + Defog early so main team keeps move slots."
   - Corrected: "Rock Smash + Cut + Strength early (Bibarel `hms[] = [1,3,4,6,7,8]`, **no HM05 Defog**). Defog goes to Staraptor (`hms[] = [2,5]`). DECOMP: `files/poketool/personal/personal.json` idx 400 / 398."

2. **GAME_INFO.md §5 line 78**
   - Current: "Close Combat (Lv36)"
   - Corrected: "Close Combat (Lv41) — DECOMP `files/poketool/personal/wotbl.json`, INFERNAPE."

3. **GAME_INFO.md §5 line 79**
   - Current: "Close Combat (Lv53)"
   - Corrected: "Close Combat (Lv34) — DECOMP `wotbl.json`, STARAPTOR."

4. **GAME_INFO.md §5 line 81 / DUAL_PLAY_PLAN.md §3 line 63**
   - Current: "Earth Power (Lv39) for Byron/Volkner immunity"
   - Corrected: "Gastrodon has no Earth Power in `wotbl.json`; use TM26 Earthquake (in `tms[]`, idx 423) for the ground answer. DECOMP."

5. **GAME_INFO.md §7 line 117**
   - Current: "Pokétch coupon → Pokétch Co.; Vs. Seeker from TV station man (after early story); School optional skip."
   - Corrected: "3 Jubilife clowns → 3 Coupons → Pokétch Co. President → Pokétch; Jubilife TV gives Fashion Case/mask only. Vs. Seeker from Dawn/Lucas on **Route 207** (Cycling Road junction), after Forest badge + Bicycle. WEB: Bulbapedia Vs. Seeker, Coupon, DP Walkthrough Part 3."

6. **GAME_INFO.md §7 line 122**
   - Current: "Celestic Ruins: grunt + mural + Old Charm → Surf from Cynthia's grandmother."
   - Corrected: "Route 210: Cynthia gives Old Charm after curing Psyduck; Celestic ruins grunt + mural; deliver charm to her grandmother → HM03 Surf. WEB: Bulbapedia Old Charm."

7. **BEAT_PLAN.md Stage 0 line 27**
   - Current: "Route 201 north → Rowan gives Pokétch coupon (turn in Jubilife)."
   - Corrected: "No coupon on Route 201. Get 3 Coupons from 3 Jubilife clowns, redeem at Pokétch Co. President. WEB."

8. **BEAT_PLAN.md Stage 0 line 29**
   - Current: "TV station (Vs. Seeker man), Pokétch Co. redeem coupon → Pokétch."
   - Corrected: "Jubilife TV: Fashion Case / starter mask only. Pokétch Co.: redeem 3 clown coupons. Vs. Seeker later, Route 207 from Dawn/Lucas. WEB."

9. **BEAT_PLAN.md Stage 2 line 45**
   - Current: "Cycling Road Route 206: optional shortcut, skip if reader route via 205 store."
   - Corrected: "Bicycle mandatory; get it at Eterna cycle shop after clearing Galactic Eterna Building/Jupiter. Route 206 is ride-only. WEB."

10. **BEAT_PLAN.md Stage 2 line 50**
    - Current: "Dept. Store: buy repels/potions; note **TM13 Ice Beam** for Gastrodon later (buy now if money allows, teach before League)."
    - Corrected: "Dept. Store: buy repels/potions (and Ultra Balls/Max Repel; DECOMP `scrcmd_mart.c:268-282`). **TM13 Ice Beam is NOT sold here** (DECOMP `scrcmd_mart.c:131-139,196-205`); get it as the Route 216 field item (WEB, needs Rock Climb) or for 10,000 coins at the Game Corner (DECOMP `scrcmd_prizes.c:23`)."

11. **BEAT_PLAN.md Stage 3 line 59**
    - Current: "Teach Defog to Bibarel/Staraptor."
    - Corrected: "Teach Defog to Staraptor only; Bibarel cannot learn HM05 (DECOMP `personal.json` idx 400)."

12. **DUAL_PLAY_PLAN.md §3 line 86-88**
    - Current: "TM13 Ice Beam is **not** in the Veilstone Department Store. It is on Route 216 northeast, east of Skier Andrea (needs Rock Climb, so after badge 7), or 10,000 coins at the Veilstone Game Corner."
    - Corrected: same locations, but add source tags: "**DECOMP** for not-sold-in-Dept-Store and 10,000-coin Game Corner price; **WEB** (Bulbapedia Route 216 / DP Walkthrough Part 16) for the east-of-Skier-Andrea field tile. Route 216 tile not decomp-verified."

13. **DUAL_PLAY_PLAN.md §3 line 66**
    - Current: "Rock Smash, Cut, Strength, Defog early; deposit when the six are assembled."
    - Corrected: "Rock Smash, Cut, Strength early; **no Defog** (DECOMP idx 400). Staraptor carries Defog."

---

## 11. Remaining UNVERIFIED / limits

- Exact tile/coordinates and NPC identity for every HM field item and TM field item (including Route 216 TM13 and Route 217 HM08). Data lives in `files/fielddata/eventdata/zone_event_release/narc_0368.bin` / `narc_0370.bin` and `files/fielddata/script/scr_seq_release/`; no parser in decomp. I inspected bytes and the map→NARC mapping (`map_header.c:467-469`) but did not decode records. Tag `WEB` only.
- Gym TM prize assignment: not present in parseable `trdata.json` (it stores party/items, no prize field); prize identities are WEB, badge gates DECOMP.
- Trainer prize money amounts: `trdata.json` has no payout field; all money figures in §7 are WEB and several are community-forum answers, not primary documentation.
- Amulet Coin / Luck Incense acquisition in DP: not verified this pass.
- Dowsing Machine, Exp. Share, Fashion Case, masks, Pokétch app unlock conditions: noted WEB, not needed by plan.
- ROM identity/hashes: taken from `DUAL_PLAY_PLAN.md`; not re-hashed this pass.
- No emulator launched, no ports bound, no files written outside `docs/ITEMS.md`.
