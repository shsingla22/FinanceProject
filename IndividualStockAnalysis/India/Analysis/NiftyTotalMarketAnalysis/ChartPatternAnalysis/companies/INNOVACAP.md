# INNOVACAP — INNOVA CAPTAB LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 51 sessions; pivot ₹1,180.30 is 17.3% above the last close ₹1,005.90.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/INNOVACAP.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 691). Its size segment is the Nifty Microcap 250. Over the last year: the stock +40.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,005.90 | ₹1,353.50 | ₹622.00 | 25.7% | ₹1,035.27 | ₹1,022.08 | 129,304 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,353.50 | 2026-09-23 | ₹1,353.50 |
| 1st bottom | 2026-10-22 | ₹952.00 |
| middle of the W | 2026-11-13 | ₹1,180.30 |
| 2nd bottom +0.1% | 2026-11-23 | ₹952.70 |
| Pivot | 2026-11-13 | ₹1,180.30 |
| Last close | 2026-12-07 | ₹1,005.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 117.6% from ₹622.00 (2026-03-02) to ₹1,353.50 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 3 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 3.9%, 6.5%, 1.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 30.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 29.7% from the peak ₹1,353.50 (2026-09-23) to the low ₹952.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.7% against the Nifty 500's 5.8% over the same weeks: 5.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.5 months, 2026-09-23 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹952.70 (2026-11-23) is +0.1% against the first ₹952.00 (2026-10-22) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,180.30 (2026-11-13) is 12.8% below the peak ₹1,353.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,180.30 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 16 sessions; pivot ₹1,180.30 is 17.3% above the last close ₹1,005.90 | no | clear uptrend, flat length, flat depth |
| Base on top of base | 2026-09-04 | Breakout on 2026-09-23 over the pivot ₹1,237.90 on volume +449.6% vs normal; last close ₹1,005.90, -18.7% from the pivot — since fallen below the base's last low | no | second length |
| Base on top of base | 2026-08-11 | Breakout on 2026-09-04 over the pivot ₹1,155.80 on volume +335.0% vs normal; last close ₹1,005.90, -13.0% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows |
| Double bottom | 2026-07-15 | Breakout on 2026-08-11 over the pivot ₹983.15 on volume +207.5% vs normal; last close ₹1,005.90, +2.3% from the pivot | no | depth, vs market, base length |
| Base on top of base | 2026-06-11 | Breakout on 2026-06-29 over the pivot ₹980.00 on volume -4.5% vs normal; last close ₹1,005.90, +2.6% from the pivot | no | clear uptrend, second length, market new lows, breakout volume |
| Base on top of base | 2026-05-05 | Breakout on 2026-06-11 over the pivot ₹942.00 on volume +343.8% vs normal; last close ₹1,005.90, +6.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Flat base | 2025-12-09 | Breakout on 2026-05-04 over the pivot ₹776.90 on volume +1489.9% vs normal; last close ₹1,005.90, +29.5% from the pivot | no | clear uptrend, prior uptrend, flat depth |
| Base on top of base | 2026-04-15 | Breakout on 2026-05-04 over the pivot ₹763.40 on volume +1489.9% vs normal; last close ₹1,005.90, +31.8% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-03-13 | Breakout on 2026-04-15 over the pivot ₹722.85 on volume +148.1% vs normal; last close ₹1,005.90, +39.2% from the pivot | no | clear uptrend, prior uptrend, depth, rounded, base length, shakeout, upper half, above 10wk |
| Double bottom | 2026-03-13 | Breakout on 2026-04-15 over the pivot ₹722.85 on volume +148.1% vs normal; last close ₹1,005.90, +39.2% from the pivot (2 other bases of the same kind, from 2025-12-09, 2026-01-23, broke out the same day) | no | clear uptrend, prior uptrend, depth, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
