# 63MOONS — 63 MOONS TECHNOLOGIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 10 sessions; pivot ₹1,005.00 is 12.5% above the last close ₹893.10.** Does not qualify — fails clear uptrend, vs market, above 10wk, no wedge, handle drop.

![weekly chart with the general market](../charts/63MOONS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 919). It ranks 919 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +3.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹893.10 | ₹1,005.00 | ₹467.00 | 11.1% | ₹888.90 | ₹802.02 | 430,444 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹957.95 | 2026-08-03 | ₹957.95 |
| cup low −23% ₹739.10 | 2026-08-27 | ₹739.10 |
| Pivot | 2026-11-23 | ₹1,005.00 |
| Last close | 2026-12-07 | ₹893.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.8% under the year's high ₹1,111.70 (2025-07-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 105.1% from ₹467.00 (2026-03-30) to ₹957.95 (2026-08-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.6%; the stock's usual weekly range 9.3%); ranges 11.4%, 6.8%, 6.9%, 17.9%, 6.6%, 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 28.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.8% from the left peak ₹957.95 (2026-08-03) to the low ₹739.10 (2026-08-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.8% against the Nifty 500's 1.8% over the same weeks: 13.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 5 weekly closes (60.0%) in its lower third (≤ ₹812.05) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2026-08-03 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹851.00 on 2026-11-27, 1.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 37.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹851.00 against the base's midpoint ₹848.53 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹851.00 against the 10-week average ₹876.28 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 15.3% from the pivot ₹1,005.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,005.00 is -4.9% ABOVE the left peak ₹957.95 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-30 | Second base forming for 26 sessions; pivot ₹1,005.00 is 12.5% above the last close ₹893.10 (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2026-08-03 | Breakout on 2026-10-30 over the pivot ₹945.00 on volume +4.7% vs normal; last close ₹893.10, -5.5% from the pivot | no | clear uptrend, vs market, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
