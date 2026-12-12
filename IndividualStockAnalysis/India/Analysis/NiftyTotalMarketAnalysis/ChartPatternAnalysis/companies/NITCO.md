# NITCO — NITCO LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-06-19 over the pivot ₹110.93 on volume +343.2% vs normal; last close ₹75.03, -32.4% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, flat depth, rs recovery.

**§11:** -32.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/NITCO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,160). It ranks 1,160 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -8.7%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-03-21 (20.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 5.25x the average day of the 10 weeks before them — heavier — week by week 0.35x → 0.37x → 14.07x (rising), while the price went -7.0%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (584,051 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 202,083 | 0.35x | +1.4% |
| 2026-12-04 | 5 | 214,336 | 0.37x | -6.9% |
| 2026-12-11 | 5 | 8,216,270 | 14.07x | -1.5% |
| **The 3 weeks** | 14 | 3,068,668 | **5.25x** | **-7.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹75.03 | ₹119.40 | ₹64.00 | 37.2% | ₹78.45 | ₹92.25 | 1,265,054 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −20% | 2026-06-05 | ₹89.00 |
| base high ₹110.93 | 2026-06-18 | ₹110.93 |
| Pivot | 2026-06-18 | ₹110.93 |
| Breakout | 2026-06-19 | ₹113.74 |
| Last close | 2026-12-11 | ₹75.03 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.9% under the year's high ₹163.95 (2025-07-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 72.0% from ₹64.00 (2026-03-13) to ₹110.05 (2026-05-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 6.3%; the stock's usual weekly range 10.5%); ranges 15.5%, 10.4%, 8.4%, 12.6%, 11.5%, 18.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-29) traded 20.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 28 sessions (5.6 weeks) from 2026-05-11 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 19.8% from the base's high ₹110.93 to its low ₹89.00 (2026-06-05) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +343.2% against the 50-day average on 2026-06-19 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹113.74, +2.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.1% down from the top, 0.8 months from the start (2026-05-11) to the low (2026-06-05) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2026-05-11 to 2026-06-18 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-05-22), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 105 (first third = 100); +7.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 53.6% over 36 weeks (2025-07-04 → 2026-03-13) and has improved for 14 weeks since; still 29.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-06-18: the stock +21.6%, the Nifty 500 -1.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-11 | Breakout on 2026-06-18 over the pivot ₹102.50 on volume +1873.5% vs normal; last close ₹75.03, -26.8% from the pivot | no | clear uptrend, vs market, base length, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
