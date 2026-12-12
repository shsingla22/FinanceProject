# SPLPETRO — Supreme Petrochem Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Saucer with handle: Handle forming for 52 sessions; pivot ₹899.00 is 31.4% above the last close ₹684.20.** Does not qualify — fails saucer shallow, rounded, vs market, handle length, upper half, above 10wk, handle drop, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SPLPETRO.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +7.1%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-05-24 (4.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.43x the average day of the 10 weeks before them — lighter — week by week 0.51x → 0.38x → 0.39x (mixed), while the price went -2.0%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (168,753 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 86,212 | 0.51x | -0.2% |
| 2026-12-04 | 5 | 64,967 | 0.38x | -1.4% |
| 2026-12-08 (in progress) | 2 | 65,602 | 0.39x | -0.5% |
| **The 3 weeks** | 11 | 72,808 | **0.43x** | **-2.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹684.20 | ₹899.00 | ₹462.30 | 23.9% | ₹710.91 | ₹730.23 | 118,627 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹979.00 | 2025-09-29 | ₹979.00 |
| saucer low −53% ₹462.30 | 2026-01-21 | ₹462.30 |
| Pivot | 2026-09-23 | ₹899.00 |
| Last close | 2026-12-08 | ₹684.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 89.0% from ₹518.05 (2025-03-03) to ₹979.00 (2025-09-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 6.0%, 7.4%, 2.9%, 3.5%, 3.7%, 2.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-16) traded 21.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 7 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-24, 2026-07-24, 2026-09-04, 2026-09-11); 3 such down week(s) (2026-01-23, 2026-03-06, 2026-07-31) | ✅ pass |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 14.3 months, 2025-09-29 to 2026-12-08 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 52.8% from the left peak ₹979.00 (2025-09-29) to the low ₹462.30 (2026-01-21) | ❌ **fail** |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 8 of the saucer's 51 weekly closes (15.7%) in its lower third (≤ ₹634.53) | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 52.8% against the Nifty 500's 5.2% over the same weeks: 10.1x | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 52 sessions (10.4 weeks) from 2026-09-23 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹670.55 on 2026-10-30, 21.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 15.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹670.55 against the base's midpoint ₹720.65 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹670.55 against the 10-week average ₹776.31 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 25.4% from the pivot ₹899.00 (a big base: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹899.00 is 8.2% below the left peak ₹979.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 52.8% down from the top, 3.7 months from the start (2025-09-29) to the low (2026-01-21) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 59.0 weeks, 2025-09-29 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 3 down week(s) on 2x+ the 10-week average volume (2026-01-09, 2026-01-23, 2026-07-31); 5 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-01-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 114 then 114 (first third = 100); -23.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.6% over 11 weeks (2026-09-25 → 2026-12-08) and has improved for 0 weeks since; still 27.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +2.4%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 17 sessions; pivot ₹723.55 is 5.8% above the last close ₹684.20 | no | clear uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-09-23 | Second base forming for 52 sessions; pivot ₹899.00 is 31.4% above the last close ₹684.20 | no | clear uptrend, short advance, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-04-23 | Breakout on 2026-09-07 over the pivot ₹788.00 on volume +321.8% vs normal; last close ₹684.20, -13.2% from the pivot | no | clear uptrend, vs market, handle length, upper half, above 10wk, handle drop, rs in base |
| Double bottom | 2026-04-23 | Breakout on 2026-09-07 over the pivot ₹783.80 on volume +321.8% vs normal; last close ₹684.20, -12.7% from the pivot | no | clear uptrend, vs market, second bottom, upper half, above 10wk, no wedge, handle drop, rs in base |
| Flat base | 2026-06-22 | Breakout on 2026-09-07 over the pivot ₹788.00 on volume +321.8% vs normal; last close ₹684.20, -13.2% from the pivot | no | clear uptrend |
| Base on top of base | 2026-07-27 | Breakout on 2026-09-07 over the pivot ₹783.80 on volume +321.8% vs normal; last close ₹684.20, -12.7% from the pivot | no | clear uptrend, market new lows |
| Double bottom | 2026-07-28 | Breakout on 2026-09-04 over the pivot ₹736.00 on volume +881.4% vs normal; last close ₹684.20, -7.0% from the pivot | no | clear uptrend, vs market, base length |
| Double bottom | 2026-06-22 | Breakout on 2026-07-27 over the pivot ₹752.00 on volume +387.3% vs normal; last close ₹684.20, -9.0% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Base on top of base | 2026-03-27 | Breakout on 2026-04-23 over the pivot ₹814.40 on volume +284.5% vs normal; last close ₹684.20, -16.0% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, consolidation, rs recovery |
| Double bottom | 2026-03-02 | Breakout on 2026-03-27 over the pivot ₹709.40 on volume +862.5% vs normal; last close ₹684.20, -3.6% from the pivot | no | clear uptrend, base length, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-02-27 | Breakout on 2026-03-27 over the pivot ₹747.00 on volume +862.5% vs normal; last close ₹684.20, -8.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, consolidation, rs recovery, rs outperform |
| Cup with handle | 2025-12-09 | Breakout on 2026-02-27 over the pivot ₹675.45 on volume +718.3% vs normal; last close ₹684.20, +1.3% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, heavy selling, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
