# SIS — SIS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-02-05 over the pivot ₹350.00 on volume +95.6% vs normal; last close ₹365.05, +4.3% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat length, rs recovery, rs outperform.

**§11:** +4.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SIS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 770). It ranks 770 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +11.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-08-10 (9.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.48x the average day of the 10 weeks before them — lighter — week by week 0.60x → 0.39x → 0.43x (mixed), while the price went +1.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (169,705 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 102,387 | 0.60x | +3.0% |
| 2026-12-11 | 5 | 65,748 | 0.39x | -2.6% |
| 2026-12-15 (in progress) | 2 | 72,994 | 0.43x | +0.8% |
| **The 3 weeks** | 12 | 82,222 | **0.48x** | **+1.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹365.05 | ₹480.95 | ₹257.05 | 24.1% | ₹374.09 | ₹408.04 | 81,056 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −10% | 2026-01-21 | ₹315.80 |
| base high ₹350.00 | 2026-02-04 | ₹350.00 |
| Pivot | 2026-02-04 | ₹350.00 |
| Breakout | 2026-02-05 | ₹350.70 |
| Last close | 2026-12-15 | ₹365.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.2% under the year's high ₹401.85 (2025-07-31) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.2% from ₹287.90 (2025-03-19) to ₹349.00 (2026-01-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 5.7%, 5.4%, 6.0%, 7.1%, 8.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-23) traded 36.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 20 sessions (4.0 weeks) from 2026-01-07 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.8% from the base's high ₹350.00 to its low ₹315.80 (2026-01-21) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.8% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +95.6% against the 50-day average on 2026-02-05 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹350.70, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.5% down from the top, 0.5 months from the start (2026-01-07) to the low (2026-01-21) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-01-07 to 2026-02-04 — a square box (4–7 weeks, 9.5% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-01-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 104 then 104 (first third = 100); +3.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.0% over 16 weeks (2025-08-01 → 2025-11-21) and has improved for 11 weeks since; still 12.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-02-04: the stock -9.1%, the Nifty 500 +3.8% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.8% over the base's last 6 weeks | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
