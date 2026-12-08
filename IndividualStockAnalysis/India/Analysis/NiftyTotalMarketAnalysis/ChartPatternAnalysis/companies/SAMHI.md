# SAMHI — Samhi Hotels Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 88 sessions; pivot ₹171.00 is 11.6% above the last close ₹153.20.** Does not qualify — fails clear uptrend, vs market, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/SAMHI.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -20.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹153.20 | ₹203.09 | ₹127.00 | 24.6% | ₹154.66 | ₹161.91 | 800,750 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹187.55 | 2026-07-31 | ₹187.55 |
| 1st bottom | 2026-09-01 | ₹152.35 |
| middle of the W | 2026-09-10 | ₹172.50 |
| 2nd bottom -2.2% | 2026-09-16 | ₹149.00 |
| Pivot | 2026-11-08 | ₹171.00 |
| Last close | 2026-12-07 | ₹153.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.3% under the year's high ₹247.87 (2025-07-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 47.7% from ₹127.00 (2026-03-30) to ₹187.55 (2026-07-31) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.5%; the stock's usual weekly range 7.4%); ranges 11.3%, 6.4%, 7.6%, 4.6%, 8.6%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 48.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 20.6% from the peak ₹187.55 (2026-07-31) to the low ₹149.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.6% against the Nifty 500's 5.6% over the same weeks: 3.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.2 months, 2026-07-31 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹149.00 (2026-09-16) is -2.2% against the first ₹152.35 (2026-09-01) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹172.50 (2026-09-10) is 8.0% below the peak ₹187.55 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹171.00 (2026-11-08) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹150.00 on 2026-12-03, 5.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 40.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹150.00 against the base's midpoint ₹168.28 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹150.00 against the 10-week average ₹154.76 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.3% from the pivot ₹171.00 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-10 | Right side of the W forming for 59 sessions; pivot ₹171.00 is 11.6% above the last close ₹153.20 | no | clear uptrend, vs market, second bottom, upper half, above 10wk, handle drop |
| Flat base | 2026-09-10 | Flat base forming for 59 sessions; pivot ₹172.50 is 12.6% above the last close ₹153.20 | no | clear uptrend, flat depth |
| Base on top of base | 2026-05-26 | Breakout on 2026-06-19 over the pivot ₹173.79 on volume +124.5% vs normal; last close ₹153.20, -11.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Flat base | 2026-04-16 | Breakout on 2026-05-26 over the pivot ₹168.80 on volume +99.5% vs normal; last close ₹153.20, -9.2% from the pivot | no | clear uptrend, flat depth, sideways |
| Double bottom | 2025-10-29 | Breakout on 2026-01-07 over the pivot ₹197.31 on volume +17.0% vs normal; last close ₹153.20, -22.4% from the pivot | no | clear uptrend, vs market, base length, breakout volume |
| Flat base | 2025-11-28 | Breakout on 2026-01-07 over the pivot ₹197.31 on volume +17.0% vs normal; last close ₹153.20, -22.4% from the pivot — since fallen below the base's last low | no | clear uptrend, breakout volume |
| Cup with handle | 2025-11-28 | Breakout on 2026-01-05 over the pivot ₹186.00 on volume -35.0% vs normal; last close ₹153.20, -17.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2025-11-28 | Breakout on 2026-01-05 over the pivot ₹186.00 on volume -35.0% vs normal; last close ₹153.20, -17.6% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
