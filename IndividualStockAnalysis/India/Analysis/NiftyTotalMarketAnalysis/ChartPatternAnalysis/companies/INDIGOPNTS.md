# INDIGOPNTS — Indigo Paints Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-08-06 over the pivot ₹1,124.70 on volume -1.8% vs normal; last close ₹1,094.20, -2.7% from the pivot.** Does not qualify — fails clear uptrend, flat length, breakout volume.

**§11:** -2.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/INDIGOPNTS.png)

**The market around it.** It ranks 809 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -8.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-02-02 (5.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹708.05 on 2026-03-30, with the Nifty 500 in a correction, and is +54.5% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 5.62x the average day of the 10 weeks before them — heavier — week by week 12.00x → 1.34x → 0.38x (falling), while the price went +11.7%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (95,206 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,142,014 | 12.00x | +14.7% |
| 2026-12-11 | 5 | 127,894 | 1.34x | -2.2% |
| 2026-12-15 (in progress) | 2 | 36,095 | 0.38x | -0.5% |
| **The 3 weeks** | 12 | 535,144 | **5.62x** | **+11.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,094.20 | ₹1,256.90 | ₹708.05 | 12.9% | ₹1,021.92 | ₹1,056.25 | 208,471 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −9% | 2026-07-14 | ₹1,020.20 |
| base high ₹1,124.70 | 2026-07-31 | ₹1,124.70 |
| Pivot | 2026-07-31 | ₹1,124.70 |
| Breakout | 2026-08-06 | ₹1,128.60 |
| Last close | 2026-12-15 | ₹1,094.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.4% under the year's high ₹1,345.90 (2025-11-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 57.1% from ₹708.05 (2026-03-30) to ₹1,112.10 (2026-07-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 8.2%, 6.6%, 5.7%, 6.2%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 57.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-07-06 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.3% from the base's high ₹1,124.70 to its low ₹1,020.20 (2026-07-14) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.3% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +3.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -1.8% against the 50-day average on 2026-08-06 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,128.60, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.3% down from the top, 0.3 months from the start (2026-07-06) to the low (2026-07-14) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-07-06 to 2026-08-05 — a square box (4–7 weeks, 8.3% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-10), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 101 (first third = 100); +2.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 36.2% over 19 weeks (2025-11-14 → 2026-03-27) and has improved for 19 weeks since; still 15.7% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-05: the stock +4.4%, the Nifty 500 +2.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.6% over the base's last 6 weeks | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
