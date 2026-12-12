# WSTCSTPAPR — WEST COAST PAPER MILLS LT

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-07 over the pivot ₹662.65 on volume +100.4% vs normal; last close ₹650.10, -1.9% from the pivot.** Does not qualify — fails clear uptrend, second length, market new lows, consolidation.

**§11:** -1.9% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/WSTCSTPAPR.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 852). It ranks 852 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +53.8%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2001-01-17 (25.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.40x the average day of the 10 weeks before them — lighter — week by week 0.64x → 0.30x → 0.17x (falling), while the price went +5.2%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (674,407 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 429,749 | 0.64x | +2.1% |
| 2026-12-04 | 5 | 201,723 | 0.30x | +1.9% |
| 2026-12-08 (in progress) | 2 | 111,644 | 0.17x | +1.2% |
| **The 3 weeks** | 11 | 268,264 | **0.40x** | **+5.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹650.10 | ₹978.05 | ₹375.00 | 33.5% | ₹717.50 | ₹631.04 | 646,322 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-27 | ₹581.70 |
| top +11% | 2026-08-12 | ₹645.00 |
| 2nd base low | 2026-08-17 | ₹599.60 |
| Pivot | 2026-09-04 | ₹662.65 |
| Breakout | 2026-09-07 | ₹687.50 |
| Last close | 2026-12-08 | ₹650.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-07): the left peak is 7.6% under the year's high ₹583.00 (2025-07-18); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-07): up 43.6% from ₹375.00 (2026-03-09) to ₹538.65 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 11.6%, 8.7%, 6.9%, 8.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 55.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-09-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-07-27 over ₹581.15 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.0% over that pivot, to ₹645.00 on 2026-08-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹599.60 is 3.2% above the first base's pivot ₹581.15 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 18 sessions (3.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-07 the stock closed at a 52-week high; the Nifty 500 stood 3.9% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +100.4% against the 50-day average on 2026-09-07 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹687.50, +3.8% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.0% down from the top, 0.2 months from the start (2026-08-12) to the low (2026-08-17) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-08-12 to 2026-09-04 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-08-14, 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 106 (first third = 100); +7.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-04) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-04: the stock +60.3%, the Nifty 500 +1.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +15.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-30 | Breakout on 2026-07-27 over the pivot ₹581.15 on volume +181.2% vs normal; last close ₹650.10, +11.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation |
| Cup with handle | 2026-05-07 | Breakout on 2026-06-30 over the pivot ₹530.00 on volume +488.1% vs normal; last close ₹650.10, +22.7% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, rs recovery |
| Base on top of base | 2026-04-16 | Breakout on 2026-05-06 over the pivot ₹516.90 on volume +469.5% vs normal; last close ₹650.10, +25.8% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs recovery |
| Double bottom | 2025-10-03 | Breakout on 2026-04-15 over the pivot ₹464.95 on volume +205.9% vs normal; last close ₹650.10, +39.8% from the pivot | no | clear uptrend, vs market, base length, rs recovery |
| Base on top of base | 2026-02-11 | Breakout on 2026-04-15 over the pivot ₹464.95 on volume +205.9% vs normal; last close ₹650.10, +39.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, rs recovery |
| Ascending base | 2025-12-29 | Breakout on 2026-04-07 over the pivot ₹445.00 on volume -30.8% vs normal; last close ₹650.10, +46.1% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, higher lows, breakout volume, rs recovery |
| Double bottom | 2025-12-29 | Breakout on 2026-02-04 over the pivot ₹420.95 on volume +265.8% vs normal; last close ₹650.10, +54.4% from the pivot | no | clear uptrend, prior uptrend, depth, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2025-12-29 | Breakout on 2026-02-04 over the pivot ₹429.00 on volume +265.8% vs normal; last close ₹650.10, +51.5% from the pivot | no | clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
