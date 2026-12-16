# BIKAJI — Bikaji Foods International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-04-17 over the pivot ₹648.60 on volume +81.3% vs normal; last close ₹503.05, -22.4% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, flat length, rs recovery, rs outperform.

**§11:** -22.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BIKAJI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -28.6%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-11-16 (4.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.48x the average day of the 10 weeks before them — lighter — week by week 0.38x → 0.29x → 1.18x (mixed), while the price went -4.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (400,531 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 152,419 | 0.38x | -3.2% |
| 2026-12-11 | 5 | 116,686 | 0.29x | -2.3% |
| 2026-12-15 (in progress) | 2 | 474,345 | 1.18x | +0.9% |
| **The 3 weeks** | 12 | 191,184 | **0.48x** | **-4.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹503.05 | ₹768.50 | ₹446.10 | 34.5% | ₹490.66 | ₹570.88 | 279,574 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −9% | 2026-03-16 | ₹592.55 |
| base high ₹648.60 | 2026-04-09 | ₹648.60 |
| Pivot | 2026-04-09 | ₹648.60 |
| Breakout | 2026-04-17 | ₹660.05 |
| Last close | 2026-12-15 | ₹503.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.1% under the year's high ₹818.70 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 8.7% from ₹594.50 (2026-03-09) to ₹646.00 (2026-03-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 8.5%, 6.5%, 4.9%, 5.9%, 5.2%, 6.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 75.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-03-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 8.6% from the base's high ₹648.60 to its low ₹592.55 (2026-03-16) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.6% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +4.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -14.5% from the cup with handle pivot ₹755.20 (breakout 2025-12-29) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +81.3% against the 50-day average on 2026-04-17 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹660.05, +1.8% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.3% down from the top, 0.2 months from the start (2026-03-11) to the low (2026-03-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-03-11 to 2026-04-16 — a square box (4–7 weeks, 8.3% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13, 2026-04-02), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 99 (first third = 100); +0.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.8% over 25 weeks (2025-08-29 → 2026-02-20) and has improved for 8 weeks since; still 19.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-04-16: the stock -12.4%, the Nifty 500 -2.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2025-09-04 | Breakout on 2025-12-29 over the pivot ₹755.20 on volume +34.0% vs normal; last close ₹503.05, -33.4% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, shakeout, upper half, no wedge, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
