# NOCIL — NOCIL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-23 over the pivot ₹204.50 on volume +532.5% vs normal; last close ₹128.30, -37.3% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base and flat base rules).** Does not qualify — fails clear uptrend, on top.

**§11:** -37.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/NOCIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,001). It ranks 1,001 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -20.6%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-01-17 (30.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.50x the average day of the 10 weeks before them — lighter — week by week 0.36x → 0.44x → 0.98x (rising), while the price went -6.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (996,540 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 354,418 | 0.36x | -1.9% |
| 2026-12-11 | 5 | 441,035 | 0.44x | -1.5% |
| 2026-12-15 (in progress) | 2 | 980,893 | 0.98x | -3.4% |
| **The 3 weeks** | 12 | 494,921 | **0.50x** | **-6.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹128.30 | ₹211.20 | ₹125.31 | 39.2% | ₹139.99 | ₹160.64 | 598,232 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-04-23 | ₹182.60 |
| top +6% | 2026-04-24 | ₹190.82 |
| 2nd base low | 2026-06-09 | ₹154.31 |
| Pivot | 2026-06-23 | ₹204.50 |
| Breakout | 2026-09-23 | ₹206.30 |
| Last close | 2026-12-15 | ₹128.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-03-24): the left peak is 15.3% under the year's high ₹211.00 (2025-06-11) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-03-24): up 42.6% from ₹125.31 (2026-01-27) to ₹178.73 (2026-03-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 5.6%, 5.6%, 6.9%, 15.8%, 9.1%, 13.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-05) traded 15.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-25, 2026-08-07, 2026-09-11); 1 such down week(s) (2026-09-25) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-04-23 over ₹179.30 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.4% over that pivot, to ₹190.82 on 2026-04-24 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹154.31 is 13.9% under the first base's pivot ₹179.30 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 104 sessions (20.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-23 the stock closed at a 52-week high; the Nifty 500 stood 4.8% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +532.5% against the 50-day average on 2026-09-23 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹206.30, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.1% down from the top, 1.5 months from the start (2026-04-24) to the low (2026-06-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.8 weeks, 2026-04-24 to 2026-09-22 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-05-15), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 101 (first third = 100); +3.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.1% under its 52-week high (2026-09-18) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-22: the stock +30.9%, the Nifty 500 +4.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +24.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-06-23 | Breakout on 2026-09-08 over the pivot ₹184.00 on volume +781.5% vs normal; last close ₹128.30, -30.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge, handle drop, rs recovery |
| Double bottom | 2026-06-23 | Breakout on 2026-09-08 over the pivot ₹184.00 on volume +781.5% vs normal; last close ₹128.30, -30.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs recovery |
| Double bottom | 2026-05-05 | Breakout on 2026-06-22 over the pivot ₹176.80 on volume +3963.8% vs normal; last close ₹128.30, -27.4% from the pivot | no | clear uptrend, vs market, base length, consolidation, rs in base, rs recovery |
| Base on top of base | 2026-03-23 | Breakout on 2026-04-23 over the pivot ₹179.30 on volume -67.1% vs normal; last close ₹128.30, -28.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-02-13 | Breakout on 2026-03-23 over the pivot ₹156.80 on volume +17292.7% vs normal; last close ₹128.30, -18.2% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
