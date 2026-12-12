# ASIANPAINT — Asian Paints Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹2,665.50 is 1.9% above the last close ₹2,616.60.** Does not qualify — fails clear uptrend, rounded, upper half, rs outperform.

![weekly chart with the general market](../charts/ASIANPAINT.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -11.9%, Nifty 500 +1.6%, Nifty 100 +0.4%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-05-31 (31.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.06x the average day of the 10 weeks before them — about the same — week by week 0.82x → 1.55x → 0.76x (mixed), while the price went +0.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (871,627 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 715,883 | 0.82x | -2.9% |
| 2026-12-04 | 5 | 1,350,930 | 1.55x | +1.7% |
| 2026-12-11 | 5 | 658,881 | 0.76x | +1.6% |
| **The 3 weeks** | 14 | 922,327 | **1.06x** | **+0.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,616.60 | ₹2,974.50 | ₹2,115.00 | 12.0% | ₹2,471.08 | ₹2,576.88 | 945,884 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,864.00 | 2026-07-29 | ₹2,864.00 |
| cup low −23% ₹2,217.10 | 2026-10-29 | ₹2,217.10 |
| Pivot | 2026-11-17 | ₹2,665.50 |
| Last close | 2026-12-11 | ₹2,616.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.1% under the year's high ₹2,985.70 (2025-12-04); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 35.4% from ₹2,115.00 (2026-03-23) to ₹2,864.00 (2026-07-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.6%; the stock's usual weekly range 4.4%); ranges 10.0%, 3.4%, 4.0%, 4.9%, 4.2%, 3.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 58.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.6% from the left peak ₹2,864.00 (2026-07-29) to the low ₹2,217.10 (2026-10-29) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.6% against the Nifty 500's 10.0% over the same weeks: 2.3x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 15 weekly closes (33.3%) in its lower third (≤ ₹2,432.73) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.4 months, 2026-07-29 to 2026-12-11 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-17 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,508.30 on 2026-11-27, 2.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 76.1% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,508.30 against the base's midpoint ₹2,540.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,508.30 against the 10-week average ₹2,436.89 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.9% from the pivot ₹2,665.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,665.50 is 6.9% below the left peak ₹2,864.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.6% down from the top, 3.0 months from the start (2026-07-29) to the low (2026-10-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 18.8 weeks, 2026-07-29 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 96 (first third = 100); -7.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 11.2% under its 52-week high (2026-06-12) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -2.8%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-17 | Flat base forming for 18 sessions; pivot ₹2,665.50 is 1.9% above the last close ₹2,616.60 | no | clear uptrend, prior uptrend, flat length, consolidation, rs outperform |
| Cup with handle | 2026-01-13 | Breakout on 2026-05-08 over the pivot ₹2,582.00 on volume +85.3% vs normal; last close ₹2,616.60, +1.3% from the pivot | no | upper half, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
