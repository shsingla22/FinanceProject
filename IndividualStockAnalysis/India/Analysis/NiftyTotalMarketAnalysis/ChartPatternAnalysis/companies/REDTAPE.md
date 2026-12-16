# REDTAPE — Redtape Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 10 sessions; pivot ₹121.49 is 12.1% above the last close ₹108.38.** Does not qualify — fails clear uptrend, prior uptrend, vs market, shakeout, upper half, above 10wk, no wedge, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/REDTAPE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -15.0%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-08-11 (3.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 9.86x the average day of the 10 weeks before them — heavier — week by week 16.69x → 5.96x → 2.51x (falling), while the price went +5.4%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (285,810 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 4,770,861 | 16.69x | +3.9% |
| 2026-12-11 | 5 | 1,704,148 | 5.96x | +1.6% |
| 2026-12-15 (in progress) | 2 | 716,415 | 2.51x | -0.2% |
| **The 3 weeks** | 12 | 2,817,323 | **9.86x** | **+5.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹108.38 | ₹158.99 | ₹101.00 | 31.8% | ₹106.70 | ₹120.95 | 834,478 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹132.75 | 2026-09-15 | ₹132.75 |
| cup low −24% ₹101.00 | 2026-11-04 | ₹101.00 |
| Pivot | 2026-12-02 | ₹121.49 |
| Last close | 2026-12-15 | ₹108.38 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.8% under the year's high ₹163.50 (2025-09-19) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.5% from ₹107.53 (2026-01-27) to ₹132.75 (2026-09-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 18.6%, 11.2%, 5.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 10.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04, 2026-12-11); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.9% from the left peak ₹132.75 (2026-09-15) to the low ₹101.00 (2026-11-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.9% against the Nifty 500's 6.6% over the same weeks: 3.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 7 of the cup's 12 weekly closes (58.3%) in its lower third (≤ ₹111.58) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.0 months, 2026-09-15 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-12-02 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹105.31 on 2026-12-07, -1.8% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 181.4% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹105.31 against the base's midpoint ₹116.88 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹105.31 against the 10-week average ₹106.92 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 13.3% from the pivot ₹121.49 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹121.49 is 8.5% below the left peak ₹132.75 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.9% down from the top, 1.6 months from the start (2026-09-15) to the low (2026-11-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.6 weeks, 2026-09-15 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 88 then 85 (first third = 100); -12.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.3% over 26 weeks (2026-05-29 → 2026-11-27) and has improved for 3 weeks since; still 27.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -20.2%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-12-02 | Handle forming for 6 sessions; pivot ₹117.50 is 8.4% above the last close ₹108.38 | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-08-10 | Right side of the W forming for 88 sessions; pivot ₹132.75 is 22.5% above the last close ₹108.38 | no | vs market, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-09-15 | Right side of the W forming for 63 sessions; pivot ₹121.49 is 12.1% above the last close ₹108.38 | no | clear uptrend, prior uptrend, vs market, second bottom, shakeout, upper half, above 10wk, no wedge, handle drop, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-07-06 | Breakout on 2026-08-07 over the pivot ₹139.44 on volume +43.1% vs normal; last close ₹108.38, -22.3% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Cup with handle | 2026-01-13 | Breakout on 2026-05-26 over the pivot ₹141.10 on volume +3400.6% vs normal; last close ₹108.38, -23.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, shakeout, upper half, above 10wk, no wedge, handle drop |
| Double bottom | 2025-09-19 | Breakout on 2026-05-26 over the pivot ₹141.10 on volume +3400.6% vs normal; last close ₹108.38, -23.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, middle, shakeout, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
