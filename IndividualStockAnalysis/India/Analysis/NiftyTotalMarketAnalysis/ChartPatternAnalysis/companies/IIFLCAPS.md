# IIFLCAPS — IIFL Capital Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Saucer with handle: Handle forming for 7 sessions; pivot ₹351.45 is 4.8% above the last close ₹335.40.** Does not qualify — fails clear uptrend, rounded, upper half, above 10wk, rs outperform.

![weekly chart with the general market](../charts/IIFLCAPS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +4.9%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-09-20 (7.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.66x the average day of the 10 weeks before them — lighter — week by week 1.22x → 0.39x → 0.22x (falling), while the price went +7.7%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,674,974 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,047,137 | 1.22x | +11.4% |
| 2026-12-04 | 5 | 648,595 | 0.39x | +0.1% |
| 2026-12-08 (in progress) | 2 | 360,580 | 0.22x | -3.4% |
| **The 3 weeks** | 11 | 1,104,789 | **0.66x** | **+7.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹335.40 | ₹411.30 | ₹240.40 | 18.4% | ₹342.65 | ₹340.99 | 1,684,968 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹368.40 | 2026-05-08 | ₹368.40 |
| saucer low −18% ₹303.05 | 2026-11-23 | ₹303.05 |
| Pivot | 2026-11-30 | ₹351.45 |
| Last close | 2026-12-08 | ₹335.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.4% under the year's high ₹411.30 (2026-01-07) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 77.1% from ₹208.00 (2025-05-07) to ₹368.40 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.3%; the stock's usual weekly range 8.8%); ranges 13.1%, 3.4%, 6.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-08) traded 168.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 7.0 months, 2026-05-08 to 2026-12-08 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 17.7% from the left peak ₹368.40 (2026-05-08) to the low ₹303.05 (2026-11-23) | ✅ pass |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 1 of the saucer's 30 weekly closes (3.3%) in its lower third (≤ ₹324.83) | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.7% against the Nifty 500's 10.0% over the same weeks: 1.8x | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹326.50 on 2026-12-08, 3.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 27.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹326.50 against the base's midpoint ₹335.73 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹326.50 against the 10-week average ₹342.65 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.1% from the pivot ₹351.45 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹351.45 is 4.6% below the left peak ₹368.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.7% down from the top, 6.5 months from the start (2026-05-08) to the low (2026-11-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 29.4 weeks, 2026-05-08 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-20); 4 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-05-08, 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 99 (first third = 100); -10.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.8% over 11 weeks (2026-01-09 → 2026-03-27) and has improved for 37 weeks since; still 15.4% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -1.4%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -13.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2025-10-27 | Breakout on 2026-01-05 over the pivot ₹386.90 on volume +45.8% vs normal; last close ₹335.40, -13.3% from the pivot | no | clear uptrend, on top, market new lows |
| Flat base | 2025-11-28 | Breakout on 2025-12-30 over the pivot ₹344.70 on volume +222.7% vs normal; last close ₹335.40, -2.7% from the pivot | no | clear uptrend, flat length, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
