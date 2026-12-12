# SENORES — SENORES PHARMACEUTICALS L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-08-17 over the pivot ₹1,514.80 on volume +7.3% vs normal; last close ₹1,205.40, -20.4% from the pivot — since fallen below the base's last low.** Does not qualify — fails flat length, flat depth, breakout volume, consolidation.

**§11:** -20.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SENORES.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 753). It ranks 753 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +51.8%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-12-30 (1.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.63x the average day of the 10 weeks before them — lighter — week by week 0.58x → 0.74x → 0.44x (mixed), while the price went +10.5%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (325,965 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 188,651 | 0.58x | +0.6% |
| 2026-12-04 | 5 | 241,533 | 0.74x | +9.0% |
| 2026-12-08 (in progress) | 2 | 143,198 | 0.44x | +0.8% |
| **The 3 weeks** | 11 | 204,424 | **0.63x** | **+10.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,205.40 | ₹1,599.00 | ₹706.00 | 24.6% | ₹1,194.53 | ₹1,293.44 | 302,950 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −16% | 2026-07-30 | ₹1,279.70 |
| base high ₹1,514.80 | 2026-08-13 | ₹1,514.80 |
| Pivot | 2026-08-13 | ₹1,514.80 |
| Breakout | 2026-08-17 | ₹1,545.70 |
| Last close | 2026-12-08 | ₹1,205.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 164.8% from ₹570.10 (2025-07-08) to ₹1,509.80 (2026-07-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 9.5%, 7.7%, 12.6%, 5.1%, 12.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-07) traded 75.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-07-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 15.5% from the base's high ₹1,514.80 to its low ₹1,279.70 (2026-07-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +3.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +81.6% from the double bottom pivot ₹831.20 (breakout 2026-01-02) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +7.3% against the 50-day average on 2026-08-17 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,545.70, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.2% down from the top, 0.5 months from the start (2026-07-16) to the low (2026-07-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-07-16 to 2026-08-14 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-31), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 104 (first third = 100); +4.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-08-14) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-14: the stock +77.3%, the Nifty 500 -0.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-18 | Breakout on 2026-07-03 over the pivot ₹1,360.00 on volume +20.1% vs normal; last close ₹1,205.40, -11.4% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume, consolidation |
| Double bottom | 2026-05-18 | Breakout on 2026-06-12 over the pivot ₹1,173.80 on volume +188.7% vs normal; last close ₹1,205.40, +2.7% from the pivot | no | vs market, base length, second bottom, consolidation |
| Flat base | 2026-05-18 | Breakout on 2026-06-12 over the pivot ₹1,194.90 on volume +188.7% vs normal; last close ₹1,205.40, +0.9% from the pivot | no | flat length, flat depth, consolidation |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-08 over the pivot ₹947.70 on volume +71.2% vs normal; last close ₹1,205.40, +27.2% from the pivot | no | second length, market new lows, consolidation |
| Flat base | 2026-01-07 | Breakout on 2026-04-16 over the pivot ₹876.50 on volume +133.9% vs normal; last close ₹1,205.40, +37.5% from the pivot | no | flat depth |
| Double bottom | 2026-01-07 | Breakout on 2026-04-15 over the pivot ₹849.40 on volume +45.4% vs normal; last close ₹1,205.40, +41.9% from the pivot | no | handle length, upper half, above 10wk, handle drop |
| Cup with handle | 2025-11-07 | Breakout on 2026-01-02 over the pivot ₹849.10 on volume +69.1% vs normal; last close ₹1,205.40, +42.0% from the pivot | no | depth, vs market, rounded, base length, shakeout |
| Double bottom | 2025-11-07 | Breakout on 2026-01-02 over the pivot ₹831.20 on volume +69.1% vs normal; last close ₹1,205.40, +45.0% from the pivot | no | depth, vs market, base length |
| Base on top of base | 2025-11-06 | Breakout on 2026-01-02 over the pivot ₹849.10 on volume +69.1% vs normal; last close ₹1,205.40, +42.0% from the pivot (the same base also meets the flat base rules) | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
