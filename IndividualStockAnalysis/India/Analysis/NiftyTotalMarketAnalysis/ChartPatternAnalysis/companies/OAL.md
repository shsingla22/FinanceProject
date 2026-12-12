# OAL — ORIENTAL AROMATICS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-10-15 over the pivot ₹570.00 on volume +3720.4% vs normal; last close ₹473.25, -17.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails flat length, consolidation.

**§11:** -17.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/OAL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,216). It ranks 1,216 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +56.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-07-11 (7.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.89x the average day of the 10 weeks before them — heavier — week by week 1.66x → 2.73x → 0.23x (mixed), while the price went -8.4%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (254,366 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 423,454 | 1.66x | -5.6% |
| 2026-12-04 | 5 | 694,732 | 2.73x | +0.4% |
| 2026-12-08 (in progress) | 2 | 59,040 | 0.23x | -3.3% |
| **The 3 weeks** | 11 | 480,505 | **1.89x** | **-8.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹473.25 | ₹645.00 | ₹228.00 | 26.6% | ₹523.79 | ₹437.73 | 337,118 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹570.00 | 2026-09-22 | ₹570.00 |
| low −13% | 2026-10-05 | ₹495.40 |
| Pivot | 2026-09-22 | ₹570.00 |
| Breakout | 2026-10-15 | ₹579.15 |
| Last close | 2026-12-08 | ₹473.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 150.0% from ₹228.00 (2026-03-30) to ₹570.00 (2026-09-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.5%; the stock's usual weekly range 9.2%); ranges 10.5%, 8.9%, 8.6%, 21.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 11.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-09-22 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.1% from the base's high ₹570.00 to its low ₹495.40 (2026-10-05) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +74.2% from the double bottom pivot ₹327.19 (breakout 2026-05-25) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +3720.4% against the 50-day average on 2026-10-15 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹579.15, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.1% down from the top, 0.4 months from the start (2026-09-22) to the low (2026-10-05) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-09-22 to 2026-10-14 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 99 (first third = 100); +0.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.7% under its 52-week high (2026-10-01) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-14: the stock +89.7%, the Nifty 500 -0.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-29 | Breakout on 2026-08-26 over the pivot ₹400.00 on volume +2033.6% vs normal; last close ₹473.25, +18.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows, consolidation |
| Flat base | 2026-04-16 | Breakout on 2026-07-27 over the pivot ₹377.40 on volume +299.1% vs normal; last close ₹473.25, +25.4% from the pivot | no | clear uptrend, flat depth, sideways, three bottoms |
| Base on top of base | 2026-05-25 | Breakout on 2026-06-10 over the pivot ₹338.05 on volume +79.9% vs normal; last close ₹473.25, +40.0% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs recovery |
| Double bottom | 2026-04-16 | Breakout on 2026-05-25 over the pivot ₹327.19 on volume +36.5% vs normal; last close ₹473.25, +44.6% from the pivot | no | clear uptrend, vs market, base length, breakout volume, rs recovery, rs outperform |
| Flat base | 2025-12-22 | Breakout on 2026-02-10 over the pivot ₹310.00 on volume +332.4% vs normal; last close ₹473.25, +52.7% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
