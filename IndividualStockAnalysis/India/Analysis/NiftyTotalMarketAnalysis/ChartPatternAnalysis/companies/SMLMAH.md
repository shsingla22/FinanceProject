# SMLMAH — SML Mahindra Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 51 sessions; pivot ₹5,711.80 is 27.0% above the last close ₹4,498.80.** Does not qualify — fails vs market, base length, second bottom, middle.

![weekly chart with the general market](../charts/SMLMAH.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +40.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,498.80 | ₹6,898.50 | ₹3,165.00 | 34.8% | ₹5,081.02 | ₹4,981.76 | 70,005 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹6,898.50 | 2026-09-23 | ₹6,898.50 |
| 1st bottom | 2026-10-26 | ₹4,580.50 |
| middle of the W | 2026-11-19 | ₹5,711.80 |
| 2nd bottom -4.9% | 2026-12-03 | ₹4,356.20 |
| Pivot | 2026-11-19 | ₹5,711.80 |
| Last close | 2026-12-07 | ₹4,498.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 153.7% from ₹2,719.00 (2025-10-21) to ₹6,898.50 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 6.3%; the stock's usual weekly range 10.5%); ranges 11.0%, 2.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 17.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 36.9% from the peak ₹6,898.50 (2026-09-23) to the low ₹4,356.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 36.9% against the Nifty 500's 6.6% over the same weeks: 5.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.5 months, 2026-09-23 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹4,356.20 (2026-12-03) is -4.9% against the first ₹4,580.50 (2026-10-26) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹5,711.80 (2026-11-19) is 17.2% below the peak ₹6,898.50 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹5,711.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-31 | Breakout on 2026-09-04 over the pivot ₹5,987.90 on volume +138.4% vs normal; last close ₹4,498.80, -24.9% from the pivot — since fallen below the base's last low | no | flat depth |
| Double bottom | 2026-07-31 | Breakout on 2026-09-03 over the pivot ₹5,647.50 on volume +36.9% vs normal; last close ₹4,498.80, -20.3% from the pivot | no | vs market, base length, breakout volume |
| Double bottom | 2026-02-18 | Breakout on 2026-07-29 over the pivot ₹4,337.20 on volume +547.7% vs normal; last close ₹4,498.80, +3.7% from the pivot | no | vs market, second bottom, middle, upper half, above 10wk |
| Base on top of base | 2026-06-15 | Breakout on 2026-07-13 over the pivot ₹4,192.00 on volume +82.7% vs normal; last close ₹4,498.80, +7.3% from the pivot | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-04-17 | Breakout on 2026-06-15 over the pivot ₹3,939.80 on volume +146.0% vs normal; last close ₹4,498.80, +14.2% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk |
| Cup with handle | 2025-08-25 | Breakout on 2026-02-12 over the pivot ₹4,584.80 on volume +252.8% vs normal; last close ₹4,498.80, -1.9% from the pivot | no | vs market, upper half, above 10wk, handle drop |
| Base on top of base | 2025-12-11 | Breakout on 2025-12-30 over the pivot ₹3,925.00 on volume +108.4% vs normal; last close ₹4,498.80, +14.6% from the pivot | no | clear uptrend, second length, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
