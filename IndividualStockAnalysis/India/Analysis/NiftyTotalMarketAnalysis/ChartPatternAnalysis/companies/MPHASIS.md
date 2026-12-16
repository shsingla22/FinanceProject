# MPHASIS — MphasiS Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Saucer with handle: Handle forming for 27 sessions; pivot ₹2,711.00 is 7.4% above the last close ₹2,524.80.** Does not qualify — fails saucer shallow, upper half, above 10wk.

![weekly chart with the general market](../charts/MPHASIS.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -12.3%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-06-04 (22.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.90x the average day of the 10 weeks before them — heavier — week by week 0.89x → 1.86x → 4.52x (rising), while the price went +3.4%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (730,446 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 649,766 | 0.89x | -3.0% |
| 2026-12-11 | 5 | 1,361,970 | 1.86x | +1.4% |
| 2026-12-15 (in progress) | 2 | 3,301,010 | 4.52x | +5.2% |
| **The 3 weeks** | 12 | 1,388,392 | **1.90x** | **+3.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,524.80 | ₹2,975.00 | ₹2,013.00 | 15.1% | ₹2,463.96 | ₹2,381.73 | 935,822 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,975.00 | 2026-02-03 | ₹2,975.00 |
| saucer low −32% ₹2,013.00 | 2026-03-30 | ₹2,013.00 |
| Pivot | 2026-11-06 | ₹2,711.00 |
| Last close | 2026-12-15 | ₹2,524.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 2.0% under the year's high ₹3,037.20 (2025-09-18); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.5% from ₹2,044.55 (2025-04-07) to ₹2,975.00 (2026-02-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 6.5%, 5.7%, 6.1%, 6.8%, 7.3%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 47.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31, 2026-10-16, 2026-12-11, 2026-12-15); 2 such down week(s) (2026-10-23, 2026-11-08) | ✅ pass |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 10.3 months, 2026-02-03 to 2026-12-15 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 32.3% from the left peak ₹2,975.00 (2026-02-03) to the low ₹2,013.00 (2026-03-30) | ❌ **fail** |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 24 of the saucer's 39 weekly closes (61.5%) in its lower third (≤ ₹2,333.67) | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 32.3% against the Nifty 500's 13.7% over the same weeks: 2.4x | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 27 sessions (5.4 weeks) from 2026-11-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,306.60 on 2026-12-04, 4.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 9.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,306.60 against the base's midpoint ₹2,494.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,306.60 against the 10-week average ₹2,432.40 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 14.9% from the pivot ₹2,711.00 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,711.00 is 8.9% below the left peak ₹2,975.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 32.3% down from the top, 1.8 months from the start (2026-02-03) to the low (2026-03-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 42.8 weeks, 2026-02-03 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-08); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-02-27, 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 104 (first third = 100); -6.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.8% over 17 weeks (2026-01-16 → 2026-05-15) and has improved for 31 weeks since; still 15.1% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +9.3%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-06 | Right side of the W forming for 27 sessions; pivot ₹2,574.90 is 2.0% above the last close ₹2,524.80 | no | vs market, base length |
| Base on top of base | 2026-10-27 | Second base forming for 35 sessions; pivot ₹2,711.00 is 7.4% above the last close ₹2,524.80 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Base on top of base | 2026-08-14 | Breakout on 2026-10-21 over the pivot ₹2,556.90 on volume +144.3% vs normal; last close ₹2,524.80, -1.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Double bottom | 2026-08-14 | Breakout on 2026-10-13 over the pivot ₹2,461.10 on volume +133.9% vs normal; last close ₹2,524.80, +2.6% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, rs recovery, rs outperform |
| Base on top of base | 2026-06-02 | Breakout on 2026-08-10 over the pivot ₹2,498.00 on volume -5.4% vs normal; last close ₹2,524.80, +1.1% from the pivot (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-06-02 | Breakout on 2026-07-07 over the pivot ₹2,364.00 on volume +120.4% vs normal; last close ₹2,524.80, +6.8% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, rs recovery, rs outperform |
| Double bottom | 2026-04-16 | Breakout on 2026-06-02 over the pivot ₹2,349.20 on volume +83.3% vs normal; last close ₹2,524.80, +7.5% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
