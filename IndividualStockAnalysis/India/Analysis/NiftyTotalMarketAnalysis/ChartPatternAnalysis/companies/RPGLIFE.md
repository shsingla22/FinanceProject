# RPGLIFE — RPG LIFE SCIENCES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹2,830.00 is 7.6% above the last close ₹2,629.50.** Does not qualify — fails vs market, base length, shakeout, upper half, above 10wk.

![weekly chart with the general market](../charts/RPGLIFE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 830). It ranks 830 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +18.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,629.50 | ₹3,127.80 | ₹1,733.00 | 15.9% | ₹2,637.25 | ₹2,616.09 | 25,727 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹3,050.00 | 2026-10-29 | ₹3,050.00 |
| cup low −19% ₹2,460.10 | 2026-11-19 | ₹2,460.10 |
| Pivot | 2026-11-30 | ₹2,830.00 |
| Last close | 2026-12-07 | ₹2,629.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 2.5% under the year's high ₹3,127.80 (2026-09-25); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 76.0% from ₹1,733.00 (2026-03-23) to ₹3,050.00 (2026-10-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 12.0%, 3.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 18.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.3% from the left peak ₹3,050.00 (2026-10-29) to the low ₹2,460.10 (2026-11-19) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.3% against the Nifty 500's 1.0% over the same weeks: 19.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 6 weekly closes (83.3%) in its lower third (≤ ₹2,656.73) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.3 months, 2026-10-29 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,619.10 on 2026-12-07, -4.5% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 15.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,619.10 against the base's midpoint ₹2,755.05 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,619.10 against the 10-week average ₹2,637.25 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.5% from the pivot ₹2,830.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,830.00 is 7.2% below the left peak ₹3,050.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-20 | Second base forming for 97 sessions; pivot ₹3,127.80 is 19.0% above the last close ₹2,629.50 | no | clear uptrend |
| Double bottom | 2026-07-21 | Breakout on 2026-09-23 over the pivot ₹2,961.90 on volume +531.2% vs normal; last close ₹2,629.50, -11.2% from the pivot — since fallen below the base's last low | no | vs market, base length, second bottom, upper half, above 10wk, no wedge |
| Base on top of base | 2026-05-07 | Breakout on 2026-07-09 over the pivot ₹2,575.20 on volume +65.4% vs normal; last close ₹2,629.50, +2.1% from the pivot (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, prior uptrend, short advance, market new lows |
| Cup with handle | 2026-05-07 | Breakout on 2026-06-22 over the pivot ₹2,331.90 on volume -88.4% vs normal; last close ₹2,629.50, +12.8% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, breakout volume |
| Flat base | 2026-02-10 | Breakout on 2026-04-30 over the pivot ₹2,093.80 on volume +12829.5% vs normal; last close ₹2,629.50, +25.6% from the pivot | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
