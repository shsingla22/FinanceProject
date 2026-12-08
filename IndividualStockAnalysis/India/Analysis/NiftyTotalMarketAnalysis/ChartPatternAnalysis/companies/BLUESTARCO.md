# BLUESTARCO — Blue Star Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 197 sessions; pivot ₹1,849.80 is 5.2% above the last close ₹1,759.20.** Does not qualify — fails clear uptrend, base length, second bottom, shakeout, upper half.

![weekly chart with the general market](../charts/BLUESTARCO.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -0.6%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,759.20 | ₹2,029.60 | ₹1,432.30 | 13.3% | ₹1,647.09 | ₹1,601.70 | 579,945 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹2,029.60 | 2026-02-18 | ₹2,029.60 |
| 1st bottom | 2026-04-02 | ₹1,450.00 |
| middle of the W | 2026-04-28 | ₹1,928.90 |
| 2nd bottom +1.5% | 2026-08-12 | ₹1,471.30 |
| Pivot | 2026-11-25 | ₹1,849.80 |
| Last close | 2026-12-07 | ₹1,759.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.6% under the year's high ₹2,269.80 (2025-03-25) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 33.4% from ₹1,521.00 (2025-05-30) to ₹2,029.60 (2026-02-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 6.7%, 5.5%, 14.8%, 7.8%, 4.9%, 2.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 38.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-10, 2026-09-11, 2026-11-20); 2 such down week(s) (2026-04-02, 2026-08-07) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 28.6% from the peak ₹2,029.60 (2026-02-18) to the low ₹1,450.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.6% against the Nifty 500's 13.2% over the same weeks: 2.2x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 9.6 months, 2026-02-18 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,471.30 (2026-08-12) is +1.5% against the first ₹1,450.00 (2026-04-02) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,928.90 (2026-04-28) is 5.0% below the peak ₹2,029.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹1,849.80 (2026-11-25) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,715.20 on 2026-11-27, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 37.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,715.20 against the base's midpoint ₹1,739.80 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,715.20 against the 10-week average ₹1,597.33 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.3% from the pivot ₹1,849.80 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-04-28 | Breakout on 2026-11-19 over the pivot ₹1,763.20 on volume +460.8% vs normal; last close ₹1,759.20, -0.2% from the pivot | no | clear uptrend, vs market, base length |
| Flat base | 2026-07-15 | Breakout on 2026-11-19 over the pivot ₹1,763.20 on volume +460.8% vs normal; last close ₹1,759.20, -0.2% from the pivot | no | clear uptrend, prior uptrend, flat depth |
| Base on top of base | 2026-10-29 | Breakout on 2026-11-19 over the pivot ₹1,673.00 on volume +460.8% vs normal; last close ₹1,759.20, +5.2% from the pivot (the same base also meets the ascending base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-07-15 | Breakout on 2026-10-29 over the pivot ₹1,624.00 on volume +21.6% vs normal; last close ₹1,759.20, +8.3% from the pivot | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, breakout volume |
| Flat base | 2026-06-22 | Breakout on 2026-07-14 over the pivot ₹1,722.30 on volume +72.1% vs normal; last close ₹1,759.20, +2.1% from the pivot | no | clear uptrend, prior uptrend, flat length |
| Double bottom | 2025-09-04 | Breakout on 2026-02-04 over the pivot ₹1,876.90 on volume +162.7% vs normal; last close ₹1,759.20, -6.3% from the pivot | no | clear uptrend, vs market |
| Double bottom | 2025-10-24 | Breakout on 2026-02-04 over the pivot ₹1,862.00 on volume +162.7% vs normal; last close ₹1,759.20, -5.5% from the pivot | no | clear uptrend, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
