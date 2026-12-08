# GODIGIT — Go Digit General Insurance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 127 sessions; pivot ₹293.60 is 23.3% above the last close ₹238.15.** Does not qualify — fails clear uptrend, prior uptrend, vs market, second bottom, handle length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/GODIGIT.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -33.0%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹238.15 | ₹358.65 | ₹231.65 | 33.6% | ₹256.33 | ₹271.44 | 921,145 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹333.90 | 2026-06-05 | ₹333.90 |
| 1st bottom | 2026-07-28 | ₹244.20 |
| middle of the W | 2026-08-05 | ₹290.90 |
| 2nd bottom +2.8% | 2026-08-19 | ₹251.05 |
| Pivot | 2026-10-19 | ₹293.60 |
| Last close | 2026-12-07 | ₹238.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.5% under the year's high ₹381.40 (2025-09-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.0% from ₹295.50 (2026-06-04) to ₹333.90 (2026-06-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.6%); ranges 8.9%, 4.3%, 7.8%, 8.3%, 9.1%, 2.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 14.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-09-25, 2026-10-01, 2026-10-16); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.9% from the peak ₹333.90 (2026-06-05) to the low ₹244.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.9% against the Nifty 500's 2.2% over the same weeks: 12.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 6.1 months, 2026-06-05 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹251.05 (2026-08-19) is +2.8% against the first ₹244.20 (2026-07-28) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹290.90 (2026-08-05) is 12.9% below the peak ₹333.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹293.60 (2026-10-19) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 34 sessions (6.8 weeks) from 2026-10-19 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹232.20 on 2026-12-04, 13.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 12.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹232.20 against the base's midpoint ₹289.05 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹232.20 against the 10-week average ₹258.15 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 20.9% from the pivot ₹293.60 (a big base: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
