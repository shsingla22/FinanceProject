# WELENT — Welspun Enterprises Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 21 sessions; pivot ₹741.90 is 8.4% above the last close ₹684.30.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, no wedge.

![weekly chart with the general market](../charts/WELENT.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +32.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹684.30 | ₹841.90 | ₹412.00 | 18.7% | ₹685.88 | ₹650.14 | 279,408 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹841.90 | 2026-09-21 | ₹841.90 |
| cup low −27% ₹611.70 | 2026-10-26 | ₹611.70 |
| Pivot | 2026-11-06 | ₹741.90 |
| Last close | 2026-12-07 | ₹684.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 104.3% from ₹412.00 (2026-03-30) to ₹841.90 (2026-09-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.6%); ranges 17.7%, 5.3%, 8.7%, 4.2%, 8.2%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 32.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 27.3% from the left peak ₹841.90 (2026-09-21) to the low ₹611.70 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 27.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.3% against the Nifty 500's 6.6% over the same weeks: 4.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 7 weekly closes (28.6%) in its lower third (≤ ₹688.43) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-21 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹660.15 on 2026-11-19, 2.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 24.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹660.15 against the base's midpoint ₹726.80 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹660.15 against the 10-week average ₹709.10 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.0% from the pivot ₹741.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹741.90 is 11.9% below the left peak ₹841.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-06 | Flat base forming for 21 sessions; pivot ₹741.90 is 8.4% above the last close ₹684.30 | no | clear uptrend, flat length |
| Base on top of base | 2026-09-04 | Second base forming for 63 sessions; pivot ₹841.90 is 23.0% above the last close ₹684.30 | no | short advance |
| Base on top of base | 2026-06-30 | Breakout on 2026-08-25 over the pivot ₹654.00 on volume +114.5% vs normal; last close ₹684.30, +4.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2026-07-16 | Breakout on 2026-08-21 over the pivot ₹616.95 on volume +1578.1% vs normal; last close ₹684.30, +10.9% from the pivot | no | vs market, base length, second bottom |
| Base on top of base | 2026-04-29 | Breakout on 2026-06-18 over the pivot ₹566.80 on volume +201.0% vs normal; last close ₹684.30, +20.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-04-30 | Breakout on 2026-06-04 over the pivot ₹530.20 on volume +133.7% vs normal; last close ₹684.30, +29.1% from the pivot | no | clear uptrend, vs market, rounded, base length |
| Double bottom | 2026-02-10 | Breakout on 2026-04-21 over the pivot ₹487.00 on volume -35.9% vs normal; last close ₹684.30, +40.5% from the pivot | no | clear uptrend, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
