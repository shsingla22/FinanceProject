# ELECON — Elecon Engineering Co. Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 154 sessions; pivot ₹509.60 is 18.4% above the last close ₹430.45.** Does not qualify — fails clear uptrend, vs market, base length, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ELECON.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -9.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-09-29 (20.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.36x the average day of the 10 weeks before them — lighter — week by week 0.21x → 0.59x → 0.16x (mixed), while the price went -2.4%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,118,097 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 435,349 | 0.21x | -0.4% |
| 2026-12-11 | 5 | 1,241,359 | 0.59x | -0.4% |
| 2026-12-15 (in progress) | 2 | 345,208 | 0.16x | -1.7% |
| **The 3 weeks** | 12 | 756,163 | **0.36x** | **-2.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹430.45 | ₹579.00 | ₹352.00 | 25.7% | ₹439.54 | ₹457.19 | 1,249,238 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹579.00 | 2026-05-06 | ₹579.00 |
| 1st bottom | 2026-09-16 | ₹402.40 |
| middle of the W | 2026-10-16 | ₹509.60 |
| 2nd bottom -0.3% | 2026-10-23 | ₹401.20 |
| Pivot | 2026-10-16 | ₹509.60 |
| Last close | 2026-12-15 | ₹430.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.2% under the year's high ₹716.25 (2025-06-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 64.5% from ₹352.00 (2026-03-30) to ₹579.00 (2026-05-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 7.6%, 5.4%, 5.2%, 6.1%, 10.8%, 4.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 12.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 30.7% from the peak ₹579.00 (2026-05-06) to the low ₹401.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.7% against the Nifty 500's 10.0% over the same weeks: 3.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.3 months, 2026-05-06 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹401.20 (2026-10-23) is -0.3% against the first ₹402.40 (2026-09-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹509.60 (2026-10-16) is 12.0% below the peak ₹579.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹509.60 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 30.7% down from the top, 5.6 months from the start (2026-05-06) to the second bottom (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 30.8 weeks, 2026-05-06 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-24), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 83 then 83 (first third = 100); -26.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.3% over 32 weeks (2026-05-08 → 2026-12-15) and has improved for 0 weeks since; still 26.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -23.2%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-28 | Second base forming for 54 sessions; pivot ₹509.60 is 18.4% above the last close ₹430.45 (the same base also meets the flat base rules) | no | clear uptrend, on top, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-06-16 | Breakout on 2026-10-15 over the pivot ₹489.50 on volume +207.3% vs normal; last close ₹430.45, -12.1% from the pivot | no | clear uptrend, vs market, second bottom, middle, rs recovery |
| Ascending base | 2026-08-24 | Breakout on 2026-10-15 over the pivot ₹489.50 on volume +207.3% vs normal; last close ₹430.45, -12.1% from the pivot | no | clear uptrend, higher lows, market pullbacks, rs recovery |
| Double bottom | 2026-08-24 | Breakout on 2026-09-23 over the pivot ₹457.00 on volume +5624.3% vs normal; last close ₹430.45, -5.8% from the pivot | no | clear uptrend, vs market, base length |
| Flat base | 2026-08-24 | Breakout on 2026-09-23 over the pivot ₹459.30 on volume +5624.3% vs normal; last close ₹430.45, -6.3% from the pivot | no | clear uptrend, flat length |
| Double bottom | 2026-01-08 | Breakout on 2026-04-22 over the pivot ₹494.00 on volume +257.8% vs normal; last close ₹430.45, -12.9% from the pivot | no | clear uptrend, vs market, second bottom, rs recovery, rs outperform |
| Cup with handle | 2026-02-10 | Breakout on 2026-04-20 over the pivot ₹435.50 on volume +176.1% vs normal; last close ₹430.45, -1.2% from the pivot | no | clear uptrend, base length, shakeout, upper half, above 10wk, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
