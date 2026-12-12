# BFINVEST — BF INVESTMENT LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹500.50 is 19.0% above the last close ₹420.55.** Does not qualify — fails clear uptrend, flat length, flat depth, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BFINVEST.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,248). It ranks 1,248 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -0.2%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2011-01-14 (15.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.90x the average day of the 10 weeks before them — about the same — week by week 1.09x → 1.08x → 0.55x (falling), while the price went -5.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (45,022 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 49,277 | 1.09x | -8.0% |
| 2026-12-04 | 5 | 48,612 | 1.08x | +2.6% |
| 2026-12-11 | 5 | 24,944 | 0.55x | -0.3% |
| **The 3 weeks** | 14 | 40,349 | **0.90x** | **-5.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹420.55 | ₹584.70 | ₹315.00 | 28.1% | ₹418.37 | ₹439.42 | 49,928 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹500.50 | 2026-11-19 | ₹500.50 |
| low −19% | 2026-11-27 | ₹405.30 |
| Pivot | 2026-11-19 | ₹500.50 |
| Last close | 2026-12-11 | ₹420.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.4% under the year's high ₹584.70 (2026-07-13) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.9% from ₹315.00 (2026-03-30) to ₹500.50 (2026-11-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 13.1%, 9.6%, 5.9%, 4.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 28.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-19 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 19.0% from the base's high ₹500.50 to its low ₹405.30 (2026-11-27) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +6.7% from the cup with handle pivot ₹468.90 (breakout 2026-07-10) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.0% down from the top, 0.3 months from the start (2026-11-19) to the low (2026-11-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-11-19 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 97 (first third = 100); -6.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.7% over 20 weeks (2026-07-10 → 2026-11-27) and has improved for 2 weeks since; still 16.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -0.8%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-29 | Breakout on 2026-07-10 over the pivot ₹468.90 on volume +6181.5% vs normal; last close ₹420.55, -10.3% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk, rs recovery |
| Saucer with handle | 2025-10-24 | Breakout on 2026-07-10 over the pivot ₹472.00 on volume +6181.5% vs normal; last close ₹420.55, -10.9% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, rounded, shakeout, no wedge, rs recovery |
| Double bottom | 2026-05-29 | Breakout on 2026-07-10 over the pivot ₹468.90 on volume +6181.5% vs normal; last close ₹420.55, -10.3% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, rs recovery |
| Base on top of base | 2026-05-07 | Breakout on 2026-07-10 over the pivot ₹472.00 on volume +6181.5% vs normal; last close ₹420.55, -10.9% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows, rs recovery |
| Cup with handle | 2026-02-13 | Breakout on 2026-05-06 over the pivot ₹437.00 on volume -86.1% vs normal; last close ₹420.55, -3.8% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, shakeout, no wedge, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
