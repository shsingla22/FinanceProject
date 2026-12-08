# RESPONIND — RESPONSIVE INDUSTRIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 58 sessions; pivot ₹154.48 is 15.8% above the last close ₹133.36.** Does not qualify — fails clear uptrend, vs market.

![weekly chart with the general market](../charts/RESPONIND.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 896). It ranks 896 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -38.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹133.36 | ₹240.90 | ₹117.25 | 44.6% | ₹140.36 | ₹164.27 | 648,845 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹176.80 | 2026-09-11 | ₹176.80 |
| 1st bottom | 2026-11-16 | ₹132.17 |
| middle of the W | 2026-11-18 | ₹154.48 |
| 2nd bottom -1.4% | 2026-12-04 | ₹130.32 |
| Pivot | 2026-11-18 | ₹154.48 |
| Last close | 2026-12-07 | ₹133.36 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.6% under the year's high ₹240.90 (2026-07-20) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 50.8% from ₹117.25 (2026-04-02) to ₹176.80 (2026-09-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 5.6%; the stock's usual weekly range 9.3%); ranges 14.5%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 12.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.3% from the peak ₹176.80 (2026-09-11) to the low ₹130.32 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.3% against the Nifty 500's 6.6% over the same weeks: 4.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.9 months, 2026-09-11 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹130.32 (2026-12-04) is -1.4% against the first ₹132.17 (2026-11-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹154.48 (2026-11-18) is 12.6% below the peak ₹176.80 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹154.48 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-03 | Breakout on 2026-07-17 over the pivot ₹218.00 on volume +5829.6% vs normal; last close ₹133.36, -38.8% from the pivot — since fallen below the base's last low | no | clear uptrend, on top, second length, market new lows |
| Cup with handle | 2026-06-02 | Breakout on 2026-07-03 over the pivot ₹210.00 on volume +8.1% vs normal; last close ₹133.36, -36.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, no wedge, breakout volume |
| Cup with handle | 2026-02-04 | Breakout on 2026-05-27 over the pivot ₹192.50 on volume +66.1% vs normal; last close ₹133.36, -30.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, shakeout, no wedge, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
