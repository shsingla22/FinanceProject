# CARTRADE — Cartrade Tech Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-10-12 over the pivot ₹3,127.70 on volume +299.4% vs normal; last close ₹2,543.70, -18.7% from the pivot — since fallen below the base's last low.** Does not qualify — fails vs market, base length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/CARTRADE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -17.0%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,543.70 | ₹3,254.00 | ₹1,600.00 | 21.8% | ₹2,676.52 | ₹2,666.77 | 543,096 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹3,254.00 | 2026-08-27 | ₹3,254.00 |
| 1st bottom | 2026-09-01 | ₹2,940.00 |
| middle of the W | 2026-09-07 | ₹3,250.00 |
| 2nd bottom -2.8% | 2026-09-16 | ₹2,856.70 |
| Pivot | 2026-09-18 | ₹3,127.70 |
| Breakout | 2026-10-12 | ₹3,191.30 |
| Last close | 2026-12-07 | ₹2,543.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.1% under the year's high ₹3,290.50 (2025-11-17); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 103.4% from ₹1,600.00 (2026-04-30) to ₹3,254.00 (2026-08-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.9%; the stock's usual weekly range 9.9%); ranges 10.5%, 7.4%, 9.6%, 6.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 74.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 12.2% from the peak ₹3,254.00 (2026-08-27) to the low ₹2,856.70 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.2% against the Nifty 500's 4.5% over the same weeks: 2.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.5 months, 2026-08-27 to 2026-10-12 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹2,856.70 (2026-09-16) is -2.8% against the first ₹2,940.00 (2026-09-01) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹3,250.00 (2026-09-07) is 0.1% below the peak ₹3,254.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹3,127.70 (2026-09-18) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-09-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,739.80 on 2026-10-01, 5.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 28.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,739.80 against the base's midpoint ₹3,055.35 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,739.80 against the 10-week average ₹2,928.41 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.4% from the pivot ₹3,127.70 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +299.4% against the 50-day average on 2026-10-12 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹3,191.30, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-14 | Breakout on 2026-08-24 over the pivot ₹3,079.00 on volume -45.9% vs normal; last close ₹2,543.70, -17.4% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-09 over the pivot ₹2,115.00 on volume +196.7% vs normal; last close ₹2,543.70, +20.3% from the pivot | no | clear uptrend, on top, market new lows |
| Ascending base | 2026-03-05 | Breakout on 2026-05-07 over the pivot ₹1,895.10 on volume +1201.0% vs normal; last close ₹2,543.70, +34.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, three pullbacks, higher lows, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
