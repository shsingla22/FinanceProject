# COLPAL — Colgate Palmolive (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-07-20 over the pivot ₹2,086.60 on volume +79.9% vs normal; last close ₹1,730.00, -17.1% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/COLPAL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -19.6%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,730.00 | ₹2,301.60 | ₹1,563.90 | 24.8% | ₹1,720.08 | ₹1,888.43 | 523,935 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹2,223.70 | 2026-05-19 | ₹2,223.70 |
| 1st bottom | 2026-06-08 | ₹1,972.80 |
| middle of the W | 2026-06-15 | ₹2,136.50 |
| 2nd bottom -0.8% | 2026-06-24 | ₹1,957.80 |
| Pivot | 2026-07-03 | ₹2,086.60 |
| Breakout | 2026-07-20 | ₹2,113.10 |
| Last close | 2026-12-07 | ₹1,730.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.1% under the year's high ₹2,747.40 (2025-05-19) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.8% from ₹1,782.00 (2026-03-30) to ₹2,223.70 (2026-05-19) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 2.5%; the stock's usual weekly range 4.2%); ranges 3.1%, 5.2%, 3.7%, 3.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-05) traded 77.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 12.0% from the peak ₹2,223.70 (2026-05-19) to the low ₹1,957.80 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.0% against the Nifty 500's 3.7% over the same weeks: 3.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.0 months, 2026-05-19 to 2026-07-20 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,957.80 (2026-06-24) is -0.8% against the first ₹1,972.80 (2026-06-08) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹2,136.50 (2026-06-15) is 3.9% below the peak ₹2,223.70 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹2,086.60 (2026-07-03) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-07-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,986.30 on 2026-07-17, 2.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 33.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,986.30 against the base's midpoint ₹2,090.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,986.30 against the 10-week average ₹2,058.79 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 4.8% from the pivot ₹2,086.60 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +79.9% against the 50-day average on 2026-07-20 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,113.10, +1.3% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
