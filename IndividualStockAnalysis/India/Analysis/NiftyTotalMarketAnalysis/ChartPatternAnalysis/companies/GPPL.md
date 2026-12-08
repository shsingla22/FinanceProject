# GPPL — Gujarat Pipavav Port Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 12 sessions; pivot ₹181.89 is 10.0% above the last close ₹165.34.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/GPPL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -8.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹165.34 | ₹200.09 | ₹141.55 | 17.4% | ₹167.91 | ₹160.66 | 1,309,762 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹178.67 | 2026-10-14 | ₹178.67 |
| cup low −14% ₹154.53 | 2026-10-26 | ₹154.53 |
| Pivot | 2026-11-19 | ₹181.89 |
| Last close | 2026-12-07 | ₹165.34 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.7% under the year's high ₹200.09 (2026-01-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.2% from ₹141.55 (2026-03-30) to ₹178.67 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.2%); ranges 5.6%, 6.0%, 6.2%, 4.7%, 7.6%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 47.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.5% from the left peak ₹178.67 (2026-10-14) to the low ₹154.53 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.5% against the Nifty 500's 3.8% over the same weeks: 3.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹162.58) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.8 months, 2026-10-14 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-11-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹165.00 on 2026-12-07, 5.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 51.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹165.00 against the base's midpoint ₹166.60 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹165.00 against the 10-week average ₹167.91 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.3% from the pivot ₹181.89 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹181.89 is -1.8% ABOVE the left peak ₹178.67 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2026-02-10 | Handle forming for 12 sessions; pivot ₹181.89 is 10.0% above the last close ₹165.34 | no | above 10wk |
| Base on top of base | 2026-08-26 | Second base forming for 70 sessions; pivot ₹181.89 is 10.0% above the last close ₹165.34 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Ascending base | 2026-05-07 | Breakout on 2026-10-14 over the pivot ₹173.80 on volume +17.4% vs normal; last close ₹165.34, -4.9% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks, breakout volume |
| Flat base | 2026-04-17 | Breakout on 2026-08-26 over the pivot ₹168.27 on volume +396.1% vs normal; last close ₹165.34, -1.7% from the pivot | no | clear uptrend, prior uptrend |
| Double bottom | 2026-05-29 | Breakout on 2026-08-17 over the pivot ₹159.23 on volume +77.6% vs normal; last close ₹165.34, +3.8% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom |
| Base on top of base | 2025-11-07 | Breakout on 2025-12-09 over the pivot ₹187.94 on volume +20.4% vs normal; last close ₹165.34, -12.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
