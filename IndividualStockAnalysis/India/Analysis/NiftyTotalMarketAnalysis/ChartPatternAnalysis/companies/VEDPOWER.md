# VEDPOWER — VEDANTA POWER LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 20 sessions; pivot ₹36.29 is 3.6% above the last close ₹35.02.** Does not qualify — fails clear uptrend, depth, vs market, base length.

![weekly chart with the general market](../charts/VEDPOWER.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 516). Its size segment is the Nifty Microcap 250. Over the last year: the stock -14.5%, Nifty 500 +5.9%, Nifty Microcap 250 +3.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹35.02 | ₹49.88 | ₹27.50 | 29.8% | ₹33.54 | — | 33,867,798 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹37.34 | 2026-11-08 | ₹37.34 |
| 1st bottom | 2026-11-13 | ₹34.21 |
| middle of the W | 2026-11-18 | ₹36.29 |
| 2nd bottom -2.5% | 2026-11-30 | ₹33.35 |
| Pivot | 2026-11-18 | ₹36.29 |
| Last close | 2026-12-07 | ₹35.02 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.1% under the year's high ₹49.88 (2026-07-03) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 35.8% from ₹27.50 (2026-10-26) to ₹37.34 (2026-11-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.7%; the stock's usual weekly range 9.6%); ranges 7.0%, 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 30.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.7% from the peak ₹37.34 (2026-11-08) to the low ₹33.35 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.7% against the Nifty 500's 1.4% over the same weeks: 7.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.0 months, 2026-11-08 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹33.35 (2026-11-30) is -2.5% against the first ₹34.21 (2026-11-13) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹36.29 (2026-11-18) is 2.8% below the peak ₹37.34 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹36.29 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-04 | Second base forming for 23 sessions; pivot ₹37.34 is 6.6% above the last close ₹35.02 (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-08-27 | Breakout on 2026-11-04 over the pivot ₹34.80 on volume +202.6% vs normal; last close ₹35.02, +0.6% from the pivot | no | vs market, base length |
| Ascending base | 2026-06-15 | Breakout on 2026-07-02 over the pivot ₹45.23; last close ₹35.02, -22.6% from the pivot — since fallen below the base's last low | no | three pullbacks, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
