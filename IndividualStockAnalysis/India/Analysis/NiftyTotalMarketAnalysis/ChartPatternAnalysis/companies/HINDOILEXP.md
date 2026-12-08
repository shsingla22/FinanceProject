# HINDOILEXP — HINDUSTAN OIL EXPLORATION

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 13 sessions; pivot ₹235.00 is 6.9% above the last close ₹219.84.** Does not qualify — fails depth, vs market, base length.

![weekly chart with the general market](../charts/HINDOILEXP.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,125). It ranks 1,125 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +44.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹219.84 | ₹238.89 | ₹117.50 | 8.0% | ₹187.41 | ₹172.54 | 1,448,872 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹238.89 | 2026-11-18 | ₹238.89 |
| 1st bottom | 2026-11-19 | ₹212.10 |
| middle of the W | 2026-11-30 | ₹235.00 |
| 2nd bottom +0.8% | 2026-12-07 | ₹213.80 |
| Pivot | 2026-11-30 | ₹235.00 |
| Last close | 2026-12-07 | ₹219.84 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 103.3% from ₹117.50 (2026-03-30) to ₹238.89 (2026-11-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.5%; the stock's usual weekly range 7.6%); ranges 4.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 22.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 11.2% from the peak ₹238.89 (2026-11-18) to the low ₹212.10 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.2% while the Nifty 500 did not fall at all over the same weeks | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.6 months, 2026-11-18 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹213.80 (2026-12-07) is +0.8% against the first ₹212.10 (2026-11-19) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹235.00 (2026-11-30) is 1.6% below the peak ₹238.89 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹235.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-09 | Breakout on 2026-11-16 over the pivot ₹201.44 on volume +1187.7% vs normal; last close ₹219.84, +9.1% from the pivot | no | clear uptrend, on top |
| Base on top of base | 2026-06-09 | Breakout on 2026-09-09 over the pivot ₹194.99 on volume +190.2% vs normal; last close ₹219.84, +12.7% from the pivot | no | clear uptrend, on top, market new lows |
| Double bottom | 2026-06-09 | Breakout on 2026-09-03 over the pivot ₹169.50 on volume +5987.0% vs normal; last close ₹219.84, +29.7% from the pivot | no | clear uptrend, vs market |
| Flat base | 2026-07-23 | Breakout on 2026-09-03 over the pivot ₹174.99 on volume +5987.0% vs normal; last close ₹219.84, +25.6% from the pivot | no | clear uptrend |
| Double bottom | 2026-07-23 | Breakout on 2026-09-01 over the pivot ₹168.80 on volume +433.2% vs normal; last close ₹219.84, +30.2% from the pivot | no | clear uptrend, depth, vs market, base length |
| Flat base | 2026-04-17 | Breakout on 2026-06-09 over the pivot ₹181.60 on volume +42.2% vs normal; last close ₹219.84, +21.1% from the pivot | no | clear uptrend, flat depth, sideways |
| Double bottom | 2026-05-13 | Breakout on 2026-06-08 over the pivot ₹175.87 on volume +49.4% vs normal; last close ₹219.84, +25.0% from the pivot | no | clear uptrend, depth, vs market, base length |
| Double bottom | 2025-09-17 | Breakout on 2026-03-09 over the pivot ₹163.39 on volume +1522.9% vs normal; last close ₹219.84, +34.5% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom |
| Flat base | 2025-12-09 | Breakout on 2026-03-09 over the pivot ₹163.39 on volume +1522.9% vs normal; last close ₹219.84, +34.5% from the pivot | no | clear uptrend, prior uptrend, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
