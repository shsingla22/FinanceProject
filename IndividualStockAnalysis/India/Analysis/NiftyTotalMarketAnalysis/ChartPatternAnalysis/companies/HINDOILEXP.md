# HINDOILEXP — HINDUSTAN OIL EXPLORATION

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-10 over the pivot ₹238.89 on volume +54.0% vs normal; last close ₹205.41, -14.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails flat length, consolidation.

**§11:** -14.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/HINDOILEXP.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,125). It ranks 1,125 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +33.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-09-23 (23.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.58x the average day of the 10 weeks before them — lighter — week by week 0.50x → 0.65x → 0.60x (mixed), while the price went -5.8%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,476,838 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 737,881 | 0.50x | +0.3% |
| 2026-12-11 | 5 | 964,336 | 0.65x | +0.8% |
| 2026-12-15 (in progress) | 2 | 893,108 | 0.60x | -6.8% |
| **The 3 weeks** | 12 | 858,108 | **0.58x** | **-5.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹205.41 | ₹242.80 | ₹117.50 | 15.4% | ₹191.07 | ₹173.82 | 1,520,171 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹238.89 | 2026-11-18 | ₹238.89 |
| low −12% | 2026-11-26 | ₹211.15 |
| Pivot | 2026-11-18 | ₹238.89 |
| Breakout | 2026-12-10 | ₹240.35 |
| Last close | 2026-12-15 | ₹205.41 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 103.3% from ₹117.50 (2026-03-30) to ₹238.89 (2026-11-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.5%; the stock's usual weekly range 7.6%); ranges 23.9%, 10.1%, 8.7%, 13.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 27.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-18 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 11.6% from the base's high ₹238.89 to its low ₹211.15 (2026-11-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +41.5% from the double bottom pivot ₹168.80 (breakout 2026-09-01) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +54.0% against the 50-day average on 2026-12-10 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹240.35, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.6% down from the top, 0.3 months from the start (2026-11-18) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-11-18 to 2026-12-09 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 102 (first third = 100); +2.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-12-09) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-09: the stock +22.2%, the Nifty 500 +8.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +31.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-09 | Breakout on 2026-11-16 over the pivot ₹201.44 on volume +1187.7% vs normal; last close ₹205.41, +2.0% from the pivot | no | clear uptrend, on top |
| Base on top of base | 2026-06-09 | Breakout on 2026-09-09 over the pivot ₹194.99 on volume +190.2% vs normal; last close ₹205.41, +5.3% from the pivot | no | clear uptrend, on top, market new lows |
| Double bottom | 2026-06-09 | Breakout on 2026-09-03 over the pivot ₹169.50 on volume +5987.0% vs normal; last close ₹205.41, +21.2% from the pivot | no | clear uptrend, vs market, rs in base, rs recovery |
| Flat base | 2026-07-23 | Breakout on 2026-09-03 over the pivot ₹174.99 on volume +5987.0% vs normal; last close ₹205.41, +17.4% from the pivot | no | clear uptrend, rs recovery |
| Double bottom | 2026-07-23 | Breakout on 2026-09-01 over the pivot ₹168.80 on volume +433.2% vs normal; last close ₹205.41, +21.7% from the pivot | no | clear uptrend, depth, vs market, base length, rs recovery |
| Flat base | 2026-04-17 | Breakout on 2026-06-09 over the pivot ₹181.60 on volume +42.2% vs normal; last close ₹205.41, +13.1% from the pivot | no | clear uptrend, flat depth, sideways |
| Double bottom | 2026-05-13 | Breakout on 2026-06-08 over the pivot ₹175.87 on volume +49.4% vs normal; last close ₹205.41, +16.8% from the pivot | no | clear uptrend, depth, vs market, base length, consolidation |
| Double bottom | 2025-09-17 | Breakout on 2026-03-09 over the pivot ₹163.39 on volume +1522.9% vs normal; last close ₹205.41, +25.7% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2025-12-09 | Breakout on 2026-03-09 over the pivot ₹163.39 on volume +1522.9% vs normal; last close ₹205.41, +25.7% from the pivot | no | clear uptrend, prior uptrend, flat depth, sideways, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
