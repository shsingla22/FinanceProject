# ADVAIT — ADVAIT ENRGY TRANSITION L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 13 sessions; pivot ₹1,997.00 is 9.7% above the last close ₹1,821.10.** Does not qualify — fails vs market, rounded, upper half, above 10wk, no wedge.

![weekly chart with the general market](../charts/ADVAIT.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,163). It ranks 1,163 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +30.8%, Nifty 500 +5.6%, Nifty Microcap 250 +20.7%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,821.10 | ₹2,485.00 | ₹1,351.00 | 26.7% | ₹1,807.89 | ₹2,029.65 | 42,719 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,244.90 | 2026-09-04 | ₹2,244.90 |
| cup low −31% ₹1,543.00 | 2026-10-23 | ₹1,543.00 |
| Pivot | 2026-11-18 | ₹1,997.00 |
| Last close | 2026-12-07 | ₹1,821.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.7% under the year's high ₹2,485.00 (2026-06-17) | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 66.2% from ₹1,351.00 (2026-01-27) to ₹2,244.90 (2026-09-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 6.1%; the stock's usual weekly range 10.2%); ranges 10.8%, 6.2%, 3.7%, 3.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 84.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 31.3% from the left peak ₹2,244.90 (2026-09-04) to the low ₹1,543.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 31.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.3% against the Nifty 500's 7.9% over the same weeks: 4.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 12 weekly closes (16.7%) in its lower third (≤ ₹1,776.97) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.1 months, 2026-09-04 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-11-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,781.90 on 2026-11-25, 1.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,781.90 against the base's midpoint ₹1,893.95 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,781.90 against the 10-week average ₹1,816.60 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.8% from the pivot ₹1,997.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,997.00 is 11.0% below the left peak ₹2,244.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-18 | Handle forming for 6 sessions; pivot ₹1,890.00 is 3.8% above the last close ₹1,821.10 | no | clear uptrend, depth, vs market, base length, upper half, above 10wk |
| Flat base | 2026-04-28 | Breakout on 2026-06-04 over the pivot ₹2,200.00 on volume +228.9% vs normal; last close ₹1,821.10, -17.2% from the pivot | no | flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
