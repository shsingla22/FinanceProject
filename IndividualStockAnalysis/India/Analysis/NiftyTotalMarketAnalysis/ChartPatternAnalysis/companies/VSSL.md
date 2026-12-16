# VSSL — VARDHMAN SPC STEEL LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-09-10 over the pivot ₹375.95 on volume +3705.3% vs normal; last close ₹394.55, +4.9% from the pivot.** Does not qualify — fails flat length, consolidation.

**§11:** +5.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/VSSL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 917). It ranks 917 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +38.4%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2012-05-17 (14.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹206.40 on 2026-03-30, with the Nifty 500 in a correction, and is +91.2% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 5.13x the average day of the 10 weeks before them — heavier — week by week 0.47x → 11.33x → 1.28x (mixed), while the price went +6.5%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (145,494 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 68,939 | 0.47x | +3.8% |
| 2026-12-11 | 5 | 1,648,481 | 11.33x | -3.1% |
| 2026-12-15 (in progress) | 2 | 186,054 | 1.28x | +5.9% |
| **The 3 weeks** | 12 | 746,601 | **5.13x** | **+6.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹394.55 | ₹437.00 | ₹206.40 | 9.7% | ₹369.12 | ₹341.75 | 295,174 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹375.95 | 2026-08-17 | ₹375.95 |
| low −9% | 2026-08-25 | ₹341.30 |
| Pivot | 2026-08-17 | ₹375.95 |
| Breakout | 2026-09-10 | ₹392.00 |
| Last close | 2026-12-15 | ₹394.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 82.1% from ₹206.40 (2026-03-30) to ₹375.95 (2026-08-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 8.5%, 8.5%, 7.9%, 18.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 21.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-11); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-08-17 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.2% from the base's high ₹375.95 to its low ₹341.30 (2026-08-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.2% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +30.7% from the double bottom pivot ₹287.55 (breakout 2026-06-17) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +3705.3% against the 50-day average on 2026-09-10 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹392.00, +4.3% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.2% down from the top, 0.3 months from the start (2026-08-17) to the low (2026-08-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-08-17 to 2026-09-09 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-21), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 106 then 107 (first third = 100); +6.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-09) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-09: the stock +48.7%, the Nifty 500 +2.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +21.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-20 | Breakout on 2026-08-05 over the pivot ₹325.85 on volume +560.9% vs normal; last close ₹394.55, +21.1% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Flat base | 2026-04-28 | Breakout on 2026-07-20 over the pivot ₹308.70 on volume +85.2% vs normal; last close ₹394.55, +27.8% from the pivot | no | clear uptrend, flat depth |
| Base on top of base | 2026-06-17 | Breakout on 2026-07-13 over the pivot ₹293.70 on volume +1511.6% vs normal; last close ₹394.55, +34.3% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-04-28 | Breakout on 2026-06-17 over the pivot ₹287.55 on volume -24.0% vs normal; last close ₹394.55, +37.2% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
