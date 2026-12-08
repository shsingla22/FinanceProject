# SIGNATURE — Signatureglobal (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 237 sessions; pivot ₹928.00 is 7.9% above the last close ₹859.80.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, middle.

![weekly chart with the general market](../charts/SIGNATURE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -24.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹859.80 | ₹1,153.90 | ₹695.00 | 25.5% | ₹780.81 | ₹788.56 | 512,396 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,153.90 | 2025-12-22 | ₹1,153.90 |
| 1st bottom | 2026-04-02 | ₹705.20 |
| middle of the W | 2026-05-14 | ₹928.00 |
| 2nd bottom -1.4% | 2026-10-08 | ₹695.00 |
| Pivot | 2026-05-14 | ₹928.00 |
| Last close | 2026-12-07 | ₹859.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.4% under the year's high ₹1,414.80 (2025-01-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.8% from ₹988.00 (2025-10-09) to ₹1,153.90 (2025-12-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 9.4%, 10.7%, 13.0%, 9.4%, 7.4%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 44.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-20, 2026-12-04); 1 such down week(s) (2026-10-09) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 39.8% from the peak ₹1,153.90 (2025-12-22) to the low ₹695.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 39.8% against the Nifty 500's 14.8% over the same weeks: 2.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.5 months, 2025-12-22 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹695.00 (2026-10-08) is -1.4% against the first ₹705.20 (2026-04-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹928.00 (2026-05-14) is 19.6% below the peak ₹1,153.90 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹928.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-17 | Second base forming for 14 sessions; pivot ₹883.85 is 2.8% above the last close ₹859.80 | no | clear uptrend, prior uptrend, second length, market new lows |
| Ascending base | 2026-06-18 | Ascending base forming for 118 sessions; pivot ₹898.00 is 4.4% above the last close ₹859.80 | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Double bottom | 2026-07-15 | Breakout on 2026-11-17 over the pivot ₹828.00 on volume +383.9% vs normal; last close ₹859.80, +3.8% from the pivot | no | clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, no wedge, handle drop |
| Flat base | 2026-10-16 | Breakout on 2026-11-12 over the pivot ₹768.00 on volume +84.0% vs normal; last close ₹859.80, +12.0% from the pivot | no | clear uptrend, prior uptrend, flat length |
| Base on top of base | 2025-11-26 | Breakout on 2025-12-19 over the pivot ₹1,144.00 on volume -20.5% vs normal; last close ₹859.80, -24.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
