# MOLBIO — MOLBIO DIAGNOSTICS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 41 sessions; pivot ₹1,673.70 is 18.3% above the last close ₹1,414.90.** Does not qualify — fails vs market, rounded, handle length, upper half, above 10wk, no wedge, handle drop, rs in base.

![weekly chart with the general market](../charts/MOLBIO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 476). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +35.8%, Nifty 500 +2.7%, Nifty Smallcap 250 -1.5%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-08-17 (0.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.23x the average day of the 10 weeks before them — lighter — week by week 0.31x → 0.19x → 0.11x (falling), while the price went -4.1%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,523,514 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 471,233 | 0.31x | -3.6% |
| 2026-12-11 | 5 | 291,603 | 0.19x | +3.6% |
| 2026-12-15 (in progress) | 2 | 172,076 | 0.11x | -4.0% |
| **The 3 weeks** | 12 | 346,528 | **0.23x** | **-4.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,414.90 | ₹1,686.80 | ₹926.35 | 16.1% | ₹1,422.35 | — | 961,305 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,686.80 | 2026-09-11 | ₹1,686.80 |
| cup low −29% ₹1,196.20 | 2026-09-16 | ₹1,196.20 |
| Pivot | 2026-10-16 | ₹1,673.70 |
| Last close | 2026-12-15 | ₹1,414.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 19 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 19 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 53.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 29.1% from the left peak ₹1,686.80 (2026-09-11) to the low ₹1,196.20 (2026-09-16) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 29.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.1% against the Nifty 500's 1.7% over the same weeks: 17.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹1,359.73) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.1 months, 2026-09-11 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 41 sessions (8.2 weeks) from 2026-10-16 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹1,228.50 on 2026-10-23, 6.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | — | — n/a |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,228.50 against the base's midpoint ₹1,441.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,228.50 against the 10-week average ₹1,309.14 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 26.6% from the pivot ₹1,673.70 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,673.70 is 0.8% below the left peak ₹1,686.80 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 29.1% down from the top, 0.2 months from the start (2026-09-11) to the low (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.8 weeks, 2026-09-11 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 98 (first third = 100); -7.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | under six months of RS history | — n/a |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-16 | Handle forming for 17 sessions; pivot ₹1,580.00 is 11.7% above the last close ₹1,414.90 | no | vs market, base length, shakeout, upper half, above 10wk, handle drop |
| Cup with handle | 2026-11-20 | Handle forming for 12 sessions; pivot ₹1,538.00 is 8.7% above the last close ₹1,414.90 | no | vs market, rounded, base length, upper half, above 10wk, consolidation, rs in base |
| Double bottom | 2026-09-11 | Right side of the W forming for 64 sessions; pivot ₹1,673.70 is 18.3% above the last close ₹1,414.90 | no | vs market, second bottom, rs in base |
| Double bottom | 2026-11-20 | Right side of the W forming for 17 sessions; pivot ₹1,538.00 is 8.7% above the last close ₹1,414.90 | no | vs market, base length, second bottom, consolidation, rs in base |
| Flat base | 2026-11-20 | Flat base forming for 17 sessions; pivot ₹1,580.00 is 11.7% above the last close ₹1,414.90 | no | flat length, consolidation, rs in base |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
