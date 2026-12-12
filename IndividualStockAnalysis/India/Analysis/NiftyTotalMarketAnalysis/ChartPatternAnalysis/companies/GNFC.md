# GNFC — Gujarat Narmada Valley Fertilizers and Chemicals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-23 over the pivot ₹619.00 on volume +150.2% vs normal; last close ₹443.55, -28.3% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base and flat base rules).** Does not qualify — fails clear uptrend.

**§11:** -28.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/GNFC.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -11.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-05-17 (31.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.31x the average day of the 10 weeks before them — lighter — week by week 0.30x → 0.35x → 0.26x (mixed), while the price went -4.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (868,570 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 259,033 | 0.30x | -2.9% |
| 2026-12-04 | 5 | 302,414 | 0.35x | -1.9% |
| 2026-12-08 (in progress) | 2 | 222,693 | 0.26x | +0.1% |
| **The 3 weeks** | 11 | 272,144 | **0.31x** | **-4.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹443.55 | ₹636.00 | ₹365.00 | 30.3% | ₹489.38 | ₹526.84 | 535,505 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-17 | ₹559.25 |
| top +14% | 2026-06-22 | ₹616.00 |
| 2nd base low | 2026-07-24 | ₹492.10 |
| Pivot | 2026-08-18 | ₹619.00 |
| Breakout | 2026-09-23 | ₹623.05 |
| Last close | 2026-12-08 | ₹443.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-19): the left peak is 3.8% under the year's high ₹573.75 (2025-07-02); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-19): up 51.2% from ₹365.00 (2026-03-30) to ₹552.00 (2026-05-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 8.4%, 5.3%, 4.8%, 8.7%, 11.9%, 8.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 35.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-08-21, 2026-09-18, 2026-09-25); 1 such down week(s) (2026-09-11) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-06-17 over ₹539.60 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.2% over that pivot, to ₹616.00 on 2026-06-22 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹492.10 is 8.8% under the first base's pivot ₹539.60 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 65 sessions (13.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-23 the stock closed at a 52-week high; the Nifty 500 stood 4.8% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +150.2% against the 50-day average on 2026-09-23 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹623.05, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 20.1% down from the top, 1.1 months from the start (2026-06-22) to the low (2026-07-24) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.0 weeks, 2026-06-22 to 2026-09-22 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-10), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 106 then 115 (first third = 100); +11.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-22) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-22: the stock +42.3%, the Nifty 500 +4.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +8.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-03-12 | Breakout on 2026-09-23 over the pivot ₹616.00 on volume +150.2% vs normal; last close ₹443.55, -28.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Cup with handle | 2026-06-22 | Breakout on 2026-08-14 over the pivot ₹561.95 on volume +93.1% vs normal; last close ₹443.55, -21.1% from the pivot — since fallen below the base's last low | no | vs market, base length, shakeout, upper half, no wedge |
| Double bottom | 2026-05-19 | Breakout on 2026-06-17 over the pivot ₹539.60 on volume +190.1% vs normal; last close ₹443.55, -17.8% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Base on top of base | 2026-05-19 | Breakout on 2026-06-17 over the pivot ₹552.00 on volume +190.1% vs normal; last close ₹443.55, -19.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-06 over the pivot ₹496.80 on volume +246.4% vs normal; last close ₹443.55, -10.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rounded, shakeout, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
