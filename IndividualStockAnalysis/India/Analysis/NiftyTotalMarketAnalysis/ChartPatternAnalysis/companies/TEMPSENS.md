# TEMPSENS — TEMPSENS INST (INDIA) LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 24 sessions; pivot ₹568.00 is 8.6% above the last close ₹523.10.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/TEMPSENS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 884). It ranks 884 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -10.8%, Nifty 500 +3.0%, Nifty Microcap 250 -5.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹523.10 | ₹634.85 | ₹470.50 | 17.6% | ₹522.10 | — | 1,688,973 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹615.00 | 2026-10-13 | ₹615.00 |
| cup low −23% ₹470.50 | 2026-11-02 | ₹470.50 |
| Pivot | 2026-11-03 | ₹568.00 |
| Last close | 2026-12-07 | ₹523.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 30 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 30 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 43.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.5% from the left peak ₹615.00 (2026-10-13) to the low ₹470.50 (2026-11-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.5% against the Nifty 500's 3.8% over the same weeks: 6.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹518.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.8 months, 2026-10-13 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹476.30 on 2026-11-27, 2.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | — | — n/a |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹476.30 against the base's midpoint ₹542.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹476.30 against the 10-week average ₹521.25 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 16.1% from the pivot ₹568.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹568.00 is 7.6% below the left peak ₹615.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-13 | Right side of the W forming for 38 sessions; pivot ₹568.00 is 8.6% above the last close ₹523.10 | no | vs market, base length, second bottom |
| Flat base | 2026-11-03 | Flat base forming for 24 sessions; pivot ₹568.00 is 8.6% above the last close ₹523.10 | no | flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
