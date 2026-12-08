# MTARTECH — MTAR Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 45 sessions; pivot ₹8,186.50 is 16.7% above the last close ₹7,012.00.** Does not qualify — fails vs market, rounded, handle length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/MTARTECH.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +172.3%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹7,012.00 | ₹8,714.00 | ₹2,238.20 | 19.5% | ₹6,535.70 | ₹6,953.67 | 295,393 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹8,714.00 | 2026-06-19 | ₹8,714.00 |
| cup low −40% ₹5,194.00 | 2026-07-29 | ₹5,194.00 |
| Pivot | 2026-10-01 | ₹8,186.50 |
| Last close | 2026-12-07 | ₹7,012.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 526.7% from ₹1,390.50 (2025-08-29) to ₹8,714.00 (2026-06-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.8%; the stock's usual weekly range 9.7%); ranges 22.9%, 10.8%, 7.7%, 6.4%, 23.7%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 30.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-13, 2026-12-04); 1 such down week(s) (2026-11-08) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 40.4% from the left peak ₹8,714.00 (2026-06-19) to the low ₹5,194.00 (2026-07-29) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 40.4% deep | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 40.4% against the Nifty 500's 2.2% over the same weeks: 18.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 13 weekly closes (23.1%) in its lower third (≤ ₹6,367.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 5.6 months, 2026-06-19 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 45 sessions (9.0 weeks) from 2026-10-01 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹5,339.50 on 2026-11-08, 28.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 55.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹5,339.50 against the base's midpoint ₹6,954.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹5,339.50 against the 10-week average ₹7,022.70 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 34.8% from the pivot ₹8,186.50 (a big base: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹8,186.50 is 6.1% below the left peak ₹8,714.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-19 | Right side of the W forming for 117 sessions; pivot ₹8,186.50 is 16.7% above the last close ₹7,012.00 | no | vs market, second bottom |
| Flat base | 2026-08-13 | Breakout on 2026-09-07 over the pivot ₹7,388.00 on volume +4.1% vs normal; last close ₹7,012.00, -5.1% from the pivot | no | clear uptrend, flat length, breakout volume |
| Flat base | 2026-03-02 | Breakout on 2026-04-07 over the pivot ₹3,920.00 on volume +51.6% vs normal; last close ₹7,012.00, +78.9% from the pivot | no | flat length, flat depth |
| Base on top of base | 2026-01-09 | Breakout on 2026-01-30 over the pivot ₹2,809.00 on volume +772.3% vs normal; last close ₹7,012.00, +149.6% from the pivot (the same base also meets the flat base rules) | no | second length |
| Cup with handle | 2025-11-21 | Breakout on 2026-01-06 over the pivot ₹2,530.90 on volume +55.5% vs normal; last close ₹7,012.00, +177.1% from the pivot | no | vs market, base length, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2025-11-21 | Breakout on 2026-01-06 over the pivot ₹2,530.90 on volume +55.5% vs normal; last close ₹7,012.00, +177.1% from the pivot | no | vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
