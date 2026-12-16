# OIL — Oil India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 65 sessions; pivot ₹514.45 is 21.8% above the last close ₹422.50.** Does not qualify — fails flat depth, sideways, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/OIL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +5.1%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2009-09-30 (17.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.65x the average day of the 10 weeks before them — lighter — week by week 0.73x → 0.51x → 0.81x (mixed), while the price went -2.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,103,885 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,542,723 | 0.73x | -1.8% |
| 2026-12-11 | 5 | 1,077,326 | 0.51x | +0.3% |
| 2026-12-15 (in progress) | 2 | 1,711,352 | 0.81x | -1.1% |
| **The 3 weeks** | 12 | 1,376,912 | **0.65x** | **-2.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹422.50 | ₹531.00 | ₹395.60 | 20.4% | ₹437.35 | ₹448.40 | 1,977,826 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹514.45 | 2026-09-10 | ₹514.45 |
| low −19% | 2026-12-15 | ₹418.80 |
| Pivot | 2026-09-10 | ₹514.45 |
| Last close | 2026-12-15 | ₹422.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.1% under the year's high ₹531.00 (2026-05-14); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 31.9% from ₹390.00 (2025-09-10) to ₹514.45 (2026-09-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 3.4%, 4.7%, 3.4%, 5.5%, 3.4%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 35.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 65 sessions (13.0 weeks) from 2026-09-10 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 18.6% from the base's high ₹514.45 to its low ₹418.80 (2026-12-15) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -11.2% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +4.5% from the cup with handle pivot ₹492.50 (breakout 2026-04-28) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.6% down from the top, 3.2 months from the start (2026-09-10) to the low (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.0 weeks, 2026-09-10 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-08); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 86 (first third = 100); -18.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.1% over 31 weeks (2026-05-15 → 2026-12-15) and has improved for 0 weeks since; still 24.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +1.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-02-04 | Breakout on 2026-05-13 over the pivot ₹506.25 on volume +53.6% vs normal; last close ₹422.50, -16.5% from the pivot — since fallen below the base's last low | no | vs market, rounded, handle length, upper half, above 10wk |
| Base on top of base | 2026-04-28 | Breakout on 2026-05-13 over the pivot ₹504.30 on volume +53.6% vs normal; last close ₹422.50, -16.2% from the pivot — since fallen below the base's last low | no | second length, market new lows, consolidation |
| Cup with handle | 2026-03-04 | Breakout on 2026-04-28 over the pivot ₹492.50 on volume +68.1% vs normal; last close ₹422.50, -14.2% from the pivot — since fallen below the base's last low | no | depth, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-03-04 | Breakout on 2026-04-28 over the pivot ₹492.50 on volume +68.1% vs normal; last close ₹422.50, -14.2% from the pivot (another base of the same kind, from 2026-02-04, broke out the same day) | no | depth, base length |
| Saucer with handle | 2025-06-16 | Breakout on 2026-01-28 over the pivot ₹467.50 on volume +1180.9% vs normal; last close ₹422.50, -9.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, upper half, rs recovery |
| Base on top of base | 2025-10-30 | Breakout on 2026-01-14 over the pivot ₹449.90 on volume +522.2% vs normal; last close ₹422.50, -6.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs recovery |
| Cup with handle | 2025-11-12 | Breakout on 2026-01-13 over the pivot ₹432.45 on volume +607.9% vs normal; last close ₹422.50, -2.3% from the pivot | no | clear uptrend, depth, vs market, base length, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2025-06-16 | Breakout on 2026-01-13 over the pivot ₹432.45 on volume +607.9% vs normal; last close ₹422.50, -2.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-11-12 | Breakout on 2026-01-01 over the pivot ₹424.95 on volume -5.5% vs normal; last close ₹422.50, -0.6% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
