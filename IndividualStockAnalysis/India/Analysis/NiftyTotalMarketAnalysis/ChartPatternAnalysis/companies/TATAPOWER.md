# TATAPOWER — Tata Power Co. Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 78 sessions; pivot ₹370.20 is 12.5% above the last close ₹329.00.** Does not qualify — fails clear uptrend, prior uptrend, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/TATAPOWER.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -15.6%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹329.00 | ₹464.90 | ₹319.10 | 29.2% | ₹340.23 | ₹367.62 | 6,524,891 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹390.40 | 2026-08-14 | ₹390.40 |
| 1st bottom | 2026-08-31 | ₹347.00 |
| middle of the W | 2026-09-15 | ₹377.65 |
| 2nd bottom -3.9% | 2026-10-09 | ₹333.60 |
| Pivot | 2026-11-11 | ₹370.20 |
| Last close | 2026-12-07 | ₹329.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.0% under the year's high ₹464.90 (2026-04-28) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.0% from ₹342.50 (2026-01-27) to ₹390.40 (2026-08-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.6%; the stock's usual weekly range 4.4%); ranges 6.5%, 6.7%, 4.1%, 7.1%, 4.0%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 59.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 2 such down week(s) (2026-11-13, 2026-11-20) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.5% from the peak ₹390.40 (2026-08-14) to the low ₹333.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.5% against the Nifty 500's 8.5% over the same weeks: 1.7x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.8 months, 2026-08-14 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹333.60 (2026-10-09) is -3.9% against the first ₹347.00 (2026-08-31) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹377.65 (2026-09-15) is 3.3% below the peak ₹390.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹370.20 (2026-11-11) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹319.10 on 2026-11-25, 8.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 131.3% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹319.10 against the base's midpoint ₹362.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹319.10 against the 10-week average ₹347.09 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 13.8% from the pivot ₹370.20 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-21 | Flat base forming for 96 sessions; pivot ₹390.40 is 18.7% above the last close ₹329.00 | no | clear uptrend, prior uptrend, flat depth, sideways |
| Base on top of base | 2026-03-12 | Breakout on 2026-04-15 over the pivot ₹418.45 on volume +149.3% vs normal; last close ₹329.00, -21.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend |
| Double bottom | 2025-06-11 | Breakout on 2026-03-12 over the pivot ₹399.95 on volume +510.5% vs normal; last close ₹329.00, -17.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, base length, second bottom, handle length, upper half, above 10wk |
| Base on top of base | 2026-01-02 | Breakout on 2026-03-12 over the pivot ₹393.65 on volume +510.5% vs normal; last close ₹329.00, -16.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | prior uptrend, on top |
| Base on top of base | 2026-02-16 | Breakout on 2026-03-11 over the pivot ₹385.40 on volume +145.3% vs normal; last close ₹329.00, -14.6% from the pivot — since fallen below the base's last low | no | prior uptrend, second length |
| Cup with handle | 2026-01-02 | Breakout on 2026-02-11 over the pivot ₹372.25 on volume -15.6% vs normal; last close ₹329.00, -11.6% from the pivot — since fallen below the base's last low | no | prior uptrend, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2025-10-30 | Breakout on 2026-01-02 over the pivot ₹383.70 on volume +180.2% vs normal; last close ₹329.00, -14.3% from the pivot — since fallen below the base's last low | no | prior uptrend, depth, vs market, base length, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
