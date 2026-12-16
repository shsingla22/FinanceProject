# RUSTOMJEE — KEYSTONE REALTORS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 214 sessions; pivot ₹446.15 is 20.3% above the last close ₹371.00.** Does not qualify — fails clear uptrend, prior uptrend, base length, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/RUSTOMJEE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 873). It ranks 873 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -31.4%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-11-24 (4.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.46x the average day of the 10 weeks before them — lighter — week by week 0.65x → 0.41x → 0.14x (falling), while the price went -3.9%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (91,661 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 59,668 | 0.65x | +1.0% |
| 2026-12-11 | 5 | 37,451 | 0.41x | -3.0% |
| 2026-12-15 (in progress) | 2 | 12,595 | 0.14x | -1.9% |
| **The 3 weeks** | 12 | 42,565 | **0.46x** | **-3.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹371.00 | ₹549.95 | ₹327.05 | 32.5% | ₹362.03 | ₹376.94 | 77,421 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹514.90 | 2026-02-03 | ₹514.90 |
| 1st bottom | 2026-03-23 | ₹358.80 |
| middle of the W | 2026-06-30 | ₹446.15 |
| 2nd bottom +2.3% | 2026-08-11 | ₹367.00 |
| Pivot | 2026-06-30 | ₹446.15 |
| Last close | 2026-12-15 | ₹371.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.1% under the year's high ₹697.00 (2025-07-02) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 12.8% from ₹456.55 (2026-01-29) to ₹514.90 (2026-02-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 5.5%, 4.9%, 8.9%, 5.9%, 7.3%, 5.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 8.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-08, 2026-07-03, 2026-10-30, 2026-11-08); 1 such down week(s) (2026-08-07) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 30.3% from the peak ₹514.90 (2026-02-03) to the low ₹358.80 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.3% against the Nifty 500's 13.1% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 10.3 months, 2026-02-03 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹367.00 (2026-08-11) is +2.3% against the first ₹358.80 (2026-03-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹446.15 (2026-06-30) is 13.4% below the peak ₹514.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹446.15 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 30.3% down from the top, 6.2 months from the start (2026-02-03) to the second bottom (2026-08-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 42.8 weeks, 2026-02-03 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 4 down week(s) on 2x+ the 10-week average volume (2026-02-20, 2026-02-27, 2026-03-13, 2026-08-07); 4 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-03-06), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 86 (first third = 100); -22.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 33.6% over 44 weeks (2026-01-02 → 2026-11-08) and has improved for 6 weeks since; still 31.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -7.4%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-30 | Second base forming for 12 sessions; pivot ₹404.95 is 9.2% above the last close ₹371.00 | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-10-08 | Breakout on 2026-11-30 over the pivot ₹393.90 on volume +94.9% vs normal; last close ₹371.00, -5.8% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Cup with handle | 2026-10-08 | Breakout on 2026-11-26 over the pivot ₹382.00 on volume -14.4% vs normal; last close ₹371.00, -2.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, no wedge, breakout volume, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-08-04 | Breakout on 2026-11-26 over the pivot ₹382.00 on volume -14.4% vs normal; last close ₹371.00, -2.9% from the pivot | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, no wedge, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2026-05-07 | Breakout on 2026-06-29 over the pivot ₹413.00 on volume +9922.6% vs normal; last close ₹371.00, -10.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Flat base | 2026-04-10 | Breakout on 2026-05-07 over the pivot ₹414.75 on volume +546.8% vs normal; last close ₹371.00, -10.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
