# ELGIEQUIP — Elgi Equipments Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 15 sessions; pivot ₹597.10 is 7.5% above the last close ₹555.60.** Does not qualify — fails flat length, consolidation, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ELGIEQUIP.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +9.8%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-11-22 (31.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.84x the average day of the 10 weeks before them — about the same — week by week 1.35x → 0.64x → 0.29x (falling), while the price went -0.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (363,122 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 491,263 | 1.35x | +0.3% |
| 2026-12-04 | 5 | 232,887 | 0.64x | +1.9% |
| 2026-12-08 (in progress) | 2 | 105,574 | 0.29x | -2.3% |
| **The 3 weeks** | 11 | 303,694 | **0.84x** | **-0.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹555.60 | ₹653.40 | ₹408.25 | 15.0% | ₹556.27 | ₹584.30 | 343,237 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹597.10 | 2026-11-17 | ₹597.10 |
| low −10% | 2026-11-23 | ₹536.50 |
| Pivot | 2026-11-17 | ₹597.10 |
| Last close | 2026-12-08 | ₹555.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.6% under the year's high ₹653.40 (2026-09-07); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 46.3% from ₹408.25 (2026-01-21) to ₹597.10 (2026-11-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 7.6%, 4.7%, 3.9%, 3.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 96.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-17 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.1% from the base's high ₹597.10 to its low ₹536.50 (2026-11-23) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -1.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -1.6% from the double bottom pivot ₹607.00 (breakout 2026-08-14) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.1% down from the top, 0.2 months from the start (2026-11-17) to the low (2026-11-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-11-17 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 99 (first third = 100); -1.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.2% over 14 weeks (2026-09-04 → 2026-12-08) and has improved for 0 weeks since; still 17.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -6.9%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-27 | Breakout on 2026-08-19 over the pivot ₹633.85 on volume +222.4% vs normal; last close ₹555.60, -12.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, three bottoms |
| Double bottom | 2026-05-29 | Breakout on 2026-08-14 over the pivot ₹607.00 on volume +1297.9% vs normal; last close ₹555.60, -8.5% from the pivot — since fallen below the base's last low | no | depth, vs market, base length, upper half, above 10wk, rs in base |
| Base on top of base | 2026-02-23 | Breakout on 2026-05-27 over the pivot ₹574.95 on volume +161.1% vs normal; last close ₹555.60, -3.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top |
| Ascending base | 2025-11-28 | Breakout on 2026-04-22 over the pivot ₹552.50 on volume +79.1% vs normal; last close ₹555.60, +0.6% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks, rs recovery |
| Double bottom | 2025-11-17 | Breakout on 2026-02-18 over the pivot ₹520.80 on volume +203.4% vs normal; last close ₹555.60, +6.7% from the pivot (another base of the same kind, from 2025-07-24, broke out the same day) | no | clear uptrend, vs market, second bottom, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
