# SUVEN — SUVEN LIFE SCIENCES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-03 over the pivot ₹305.50 on volume +458.9% vs normal; last close ₹293.40, -4.0% from the pivot (the same base also meets the high tight flag rules).** Does not qualify — fails clear uptrend, short advance, market new lows, consolidation.

**§11:** -4.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SUVEN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 599). Its size segment is the Nifty Microcap 250. Over the last year: the stock +69.5%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-10-23 (23.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.34x the average day of the 10 weeks before them — heavier — week by week 0.58x → 2.22x → 0.70x (mixed), while the price went +8.9%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (550,264 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 316,972 | 0.58x | -1.9% |
| 2026-12-04 | 5 | 1,219,484 | 2.22x | +11.8% |
| 2026-12-08 (in progress) | 2 | 387,434 | 0.70x | -0.7% |
| **The 3 weeks** | 11 | 740,016 | **1.34x** | **+8.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹293.40 | ₹403.35 | ₹124.11 | 27.3% | ₹278.10 | ₹303.95 | 608,176 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-05-18 | ₹252.57 |
| top +20% | 2026-05-19 | ₹276.00 |
| 2nd base low | 2026-06-08 | ₹230.60 |
| Pivot | 2026-07-02 | ₹305.50 |
| Breakout | 2026-07-03 | ₹327.60 |
| Last close | 2026-12-08 | ₹293.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-09-22): the left peak is 21.4% under the year's high ₹299.99 (2025-07-15) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-09-22): up 129.9% from ₹102.50 (2025-02-28) to ₹235.67 (2025-09-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 6.3%; the stock's usual weekly range 10.5%); ranges 11.0%, 26.5%, 16.1%, 8.5%, 9.2%, 21.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 63.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-22, 2026-07-03); 1 such down week(s) (2026-06-05) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a saucer with handle broke out on 2026-05-18 over ₹229.69 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +20.2% over that pivot, to ₹276.00 on 2026-05-19 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹230.60 is 0.4% above the first base's pivot ₹229.69 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 31 sessions (6.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-03 the stock closed at a 52-week high; the Nifty 500 stood 3.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +458.9% against the 50-day average on 2026-07-03 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹327.60, +7.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.4% down from the top, 0.7 months from the start (2026-05-19) to the low (2026-06-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.2 weeks, 2026-05-19 to 2026-07-02 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-05-22, 2026-06-12), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 106 (first third = 100); +9.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-07-02) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-02: the stock +77.8%, the Nifty 500 -2.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +9.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-09-22 | Breakout on 2026-05-18 over the pivot ₹229.69 on volume +3015.6% vs normal; last close ₹293.40, +27.7% from the pivot | no | clear uptrend, saucer shallow, vs market, wide loose, rs recovery |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-18 over the pivot ₹229.69 on volume +3015.6% vs normal; last close ₹293.40, +27.7% from the pivot | no | clear uptrend, short advance, second length, market new lows, consolidation, rs recovery |
| Double bottom | 2025-12-15 | Breakout on 2026-04-09 over the pivot ₹176.02 on volume +56.1% vs normal; last close ₹293.40, +66.7% from the pivot | no | clear uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
