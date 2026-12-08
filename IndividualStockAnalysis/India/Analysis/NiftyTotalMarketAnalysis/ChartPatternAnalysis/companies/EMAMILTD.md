# EMAMILTD — Emami Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 156 sessions; pivot ₹434.40 is 3.4% above the last close ₹420.00.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom, shakeout, upper half.

![weekly chart with the general market](../charts/EMAMILTD.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -20.1%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹420.00 | ₹550.90 | ₹357.00 | 23.8% | ₹395.18 | ₹395.16 | 949,886 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹477.00 | 2026-04-23 | ₹477.00 |
| 1st bottom | 2026-06-08 | ₹376.40 |
| middle of the W | 2026-07-03 | ₹435.00 |
| 2nd bottom -4.1% | 2026-09-01 | ₹361.15 |
| Pivot | 2026-11-25 | ₹434.40 |
| Last close | 2026-12-07 | ₹420.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.0% under the year's high ₹653.35 (2025-05-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.7% from ₹385.50 (2026-04-02) to ₹477.00 (2026-04-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 8.2%, 7.5%, 5.3%, 5.1%, 3.6%, 2.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-05) traded 43.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-18, 2026-09-25); 2 such down week(s) (2026-09-04, 2026-09-11) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 24.3% from the peak ₹477.00 (2026-04-23) to the low ₹361.15 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.3% against the Nifty 500's 4.7% over the same weeks: 5.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.5 months, 2026-04-23 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹361.15 (2026-09-01) is -4.1% against the first ₹376.40 (2026-06-08) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹435.00 (2026-07-03) is 8.8% below the peak ₹477.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹434.40 (2026-11-25) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹411.85 on 2026-12-07, 0.3% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 21.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹411.85 against the base's midpoint ₹419.07 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹411.85 against the 10-week average ₹395.18 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.2% from the pivot ₹434.40 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-03 | Flat base forming for 108 sessions; pivot ₹435.00 is 3.6% above the last close ₹420.00 | no | clear uptrend, prior uptrend, flat depth |
| Double bottom | 2026-07-03 | Breakout on 2026-11-19 over the pivot ₹419.60 on volume -41.8% vs normal; last close ₹420.00, +0.1% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, breakout volume |
| Double bottom | 2026-09-23 | Breakout on 2026-11-05 over the pivot ₹383.35 on volume +23.5% vs normal; last close ₹420.00, +9.6% from the pivot | no | clear uptrend, prior uptrend, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
