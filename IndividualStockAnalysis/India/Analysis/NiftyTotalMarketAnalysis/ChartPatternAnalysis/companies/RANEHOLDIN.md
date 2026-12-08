# RANEHOLDIN — RANE HOLDINGS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 86 sessions; pivot ₹1,720.00 is 12.9% above the last close ₹1,523.60.** Does not qualify — fails vs market, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/RANEHOLDIN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,131). It ranks 1,131 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +9.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,523.60 | ₹1,894.50 | ₹981.00 | 19.6% | ₹1,513.59 | ₹1,587.24 | 59,706 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,894.50 | 2026-08-04 | ₹1,894.50 |
| 1st bottom | 2026-09-02 | ₹1,538.10 |
| middle of the W | 2026-09-04 | ₹1,740.00 |
| 2nd bottom -0.5% | 2026-09-18 | ₹1,530.90 |
| Pivot | 2026-11-12 | ₹1,720.00 |
| Last close | 2026-12-07 | ₹1,523.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 93.1% from ₹981.00 (2026-03-30) to ₹1,894.50 (2026-08-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 9.2%, 13.6%, 6.8%, 5.7%, 5.4%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 10.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 19.2% from the peak ₹1,894.50 (2026-08-04) to the low ₹1,530.90 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.2% against the Nifty 500's 5.3% over the same weeks: 3.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.1 months, 2026-08-04 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,530.90 (2026-09-18) is -0.5% against the first ₹1,538.10 (2026-09-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,740.00 (2026-09-04) is 8.2% below the peak ₹1,894.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹1,720.00 (2026-11-12) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,432.60 on 2026-11-25, 7.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 78.8% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,432.60 against the base's midpoint ₹1,712.70 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,432.60 against the 10-week average ₹1,509.64 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 16.7% from the pivot ₹1,720.00 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-12 | Second base forming for 17 sessions; pivot ₹1,720.00 is 12.9% above the last close ₹1,523.60 (the same base also meets the flat base rules) | no | clear uptrend, on top, second length, market new lows |
| Flat base | 2026-10-16 | Breakout on 2026-11-12 over the pivot ₹1,601.60 on volume +17644.5% vs normal; last close ₹1,523.60, -4.9% from the pivot | no | clear uptrend, flat length |
| Base on top of base | 2026-06-19 | Breakout on 2026-08-03 over the pivot ₹1,837.70 on volume +268.9% vs normal; last close ₹1,523.60, -17.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Saucer with handle | 2025-10-06 | Breakout on 2026-06-17 over the pivot ₹1,584.00 on volume -14.9% vs normal; last close ₹1,523.60, -3.8% from the pivot | no | clear uptrend, saucer shallow, rounded, vs market, upper half, no wedge, breakout volume |
| Ascending base | 2026-05-07 | Breakout on 2026-06-17 over the pivot ₹1,584.00 on volume -14.9% vs normal; last close ₹1,523.60, -3.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market pullbacks, breakout volume |
| Cup with handle | 2026-05-19 | Breakout on 2026-06-16 over the pivot ₹1,511.00 on volume -0.8% vs normal; last close ₹1,523.60, +0.8% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, breakout volume |
| Double bottom | 2026-05-19 | Breakout on 2026-06-16 over the pivot ₹1,511.00 on volume -0.8% vs normal; last close ₹1,523.60, +0.8% from the pivot | no | clear uptrend, vs market, base length, breakout volume |
| Ascending base | 2026-03-25 | Breakout on 2026-05-05 over the pivot ₹1,148.50 on volume -40.3% vs normal; last close ₹1,523.60, +32.7% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, breakout volume |
| Flat base | 2026-01-05 | Breakout on 2026-02-11 over the pivot ₹1,499.00 on volume +100.7% vs normal; last close ₹1,523.60, +1.6% from the pivot | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
