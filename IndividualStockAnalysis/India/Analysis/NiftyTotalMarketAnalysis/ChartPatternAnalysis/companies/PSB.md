# PSB — PUNJAB & SIND BANK

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 10 sessions; pivot ₹22.94 is 8.9% above the last close ₹21.06.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, shakeout, upper half.

![weekly chart with the general market](../charts/PSB.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 440). Its size segment is the Nifty Smallcap 250. Over the last year: the stock -29.6%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹21.06 | ₹30.45 | ₹18.00 | 30.8% | ₹20.73 | ₹22.62 | 2,242,696 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹25.94 | 2026-06-17 | ₹25.94 |
| cup low −31% ₹18.00 | 2026-10-23 | ₹18.00 |
| Pivot | 2026-11-23 | ₹22.94 |
| Last close | 2026-12-07 | ₹21.06 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 22.8% under the year's high ₹33.60 (2025-06-10) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.5% from ₹20.50 (2026-03-30) to ₹25.94 (2026-06-17) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 3 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 9.4%, 3.3%, 1.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 94.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-13, 2026-11-20); 1 such down week(s) (2026-10-23) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 30.6% from the left peak ₹25.94 (2026-06-17) to the low ₹18.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 30.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.6% against the Nifty 500's 10.0% over the same weeks: 3.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 24 weekly closes (12.5%) in its lower third (≤ ₹20.65) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 5.7 months, 2026-06-17 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹20.85 on 2026-12-03, 0.5% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 44.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹20.85 against the base's midpoint ₹21.97 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹20.85 against the 10-week average ₹20.71 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.1% from the pivot ₹22.94 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹22.94 is 11.6% below the left peak ₹25.94 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-19 | Flat base forming for 34 sessions; pivot ₹22.94 is 8.9% above the last close ₹21.06 | no | clear uptrend, prior uptrend, flat depth, sideways |
| Cup with handle | 2026-02-19 | Breakout on 2026-05-07 over the pivot ₹26.00 on volume +23.9% vs normal; last close ₹21.06, -19.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rounded, base length, shakeout, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
