# SAIL — Steel Authority of India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 68 sessions; pivot ₹191.36 is 17.8% above the last close ₹162.50.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/SAIL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +20.3%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹162.50 | ₹209.70 | ₹124.00 | 22.5% | ₹166.50 | ₹175.32 | 15,390,397 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹200.96 | 2026-08-28 | ₹200.96 |
| 1st bottom | 2026-09-16 | ₹170.50 |
| middle of the W | 2026-09-24 | ₹191.36 |
| 2nd bottom -2.8% | 2026-10-08 | ₹165.76 |
| Pivot | 2026-09-24 | ₹191.36 |
| Last close | 2026-12-07 | ₹162.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.2% under the year's high ₹209.70 (2026-05-14); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 70.2% from ₹118.10 (2025-08-28) to ₹200.96 (2026-08-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 7.2%, 7.8%, 10.1%, 3.7%, 5.2%, 2.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 7.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 17.5% from the peak ₹200.96 (2026-08-28) to the low ₹165.76 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.5% against the Nifty 500's 8.1% over the same weeks: 2.2x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.3 months, 2026-08-28 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹165.76 (2026-10-08) is -2.8% against the first ₹170.50 (2026-09-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹191.36 (2026-09-24) is 4.8% below the peak ₹200.96 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹191.36 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-14 | Right side of the W forming for 142 sessions; pivot ₹200.96 is 23.7% above the last close ₹162.50 | no | vs market, base length |
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹181.20 is 11.5% above the last close ₹162.50 | no | clear uptrend, flat length |
| Base on top of base | 2026-04-28 | Breakout on 2026-05-13 over the pivot ₹190.50 on volume +570.8% vs normal; last close ₹162.50, -14.7% from the pivot — since fallen below the base's last low | no | second length, market new lows |
| Flat base | 2026-03-02 | Breakout on 2026-04-17 over the pivot ₹172.07 on volume +2.0% vs normal; last close ₹162.50, -5.6% from the pivot | no | flat depth, breakout volume |
| Double bottom | 2026-03-02 | Breakout on 2026-04-06 over the pivot ₹158.54 on volume +5.2% vs normal; last close ₹162.50, +2.5% from the pivot | no | base length, breakout volume |
| Base on top of base | 2026-01-05 | Breakout on 2026-02-06 over the pivot ₹160.00 on volume +52.1% vs normal; last close ₹162.50, +1.6% from the pivot (the same base also meets the ascending base rules) | yes | — |
| Base on top of base | 2025-11-10 | Breakout on 2025-12-31 over the pivot ₹145.90 on volume +235.6% vs normal; last close ₹162.50, +11.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows |
| Double bottom | 2025-11-13 | Breakout on 2025-12-30 over the pivot ₹139.65 on volume +109.4% vs normal; last close ₹162.50, +16.4% from the pivot | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
