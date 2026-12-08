# SANSTAR — SANSTAR LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 15 sessions; pivot ₹105.69 is 10.5% above the last close ₹95.63.** Does not qualify — fails clear uptrend, vs market, base length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/SANSTAR.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,153). It ranks 1,153 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +6.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹95.63 | ₹137.49 | ₹74.30 | 30.4% | ₹96.10 | ₹107.34 | 165,199 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹117.00 | 2026-09-18 | ₹117.00 |
| cup low −25% ₹88.27 | 2026-10-30 | ₹88.27 |
| Pivot | 2026-11-16 | ₹105.69 |
| Last close | 2026-12-07 | ₹95.63 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.9% under the year's high ₹137.49 (2026-06-24) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 57.5% from ₹74.30 (2026-04-02) to ₹117.00 (2026-09-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 10.4%, 5.0%, 5.4%, 5.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 87.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.6% from the left peak ₹117.00 (2026-09-18) to the low ₹88.27 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.6% against the Nifty 500's 6.6% over the same weeks: 3.7x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 10 weekly closes (50.0%) in its lower third (≤ ₹97.85) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.6 months, 2026-09-18 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹92.30 on 2026-12-04, 3.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 53.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹92.30 against the base's midpoint ₹102.63 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹92.30 against the 10-week average ₹96.84 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.7% from the pivot ₹105.69 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹105.69 is 9.7% below the left peak ₹117.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-16 | Flat base forming for 15 sessions; pivot ₹105.69 is 10.5% above the last close ₹95.63 | no | clear uptrend, flat length |
| Cup with handle | 2026-08-03 | Breakout on 2026-09-17 over the pivot ₹114.90 on volume +23.6% vs normal; last close ₹95.63, -16.8% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2026-08-03 | Breakout on 2026-09-17 over the pivot ₹114.90 on volume +23.6% vs normal; last close ₹95.63, -16.8% from the pivot | no | vs market, base length, second bottom, breakout volume |
| Base on top of base | 2026-05-21 | Breakout on 2026-06-22 over the pivot ₹121.99 on volume +308.9% vs normal; last close ₹95.63, -21.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2025-06-30 | Breakout on 2026-05-18 over the pivot ₹105.00 on volume +2532.7% vs normal; last close ₹95.63, -8.9% from the pivot | no | clear uptrend, vs market, base length |
| Double bottom | 2025-10-27 | Breakout on 2025-12-31 over the pivot ₹94.40 on volume +221.4% vs normal; last close ₹95.63, +1.3% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
