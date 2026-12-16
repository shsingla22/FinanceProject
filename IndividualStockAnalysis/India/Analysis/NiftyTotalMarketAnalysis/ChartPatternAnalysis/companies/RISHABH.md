# RISHABH — RISHABH INSTRUMENTS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-02 over the pivot ₹729.85 on volume +263.3% vs normal; last close ₹559.00, -23.4% from the pivot — since fallen below the base's last low.** Does not qualify — fails second length, market new lows, consolidation.

**§11:** -23.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/RISHABH.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,056). It ranks 1,056 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +37.8%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-09-11 (3.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.65x the average day of the 10 weeks before them — lighter — week by week 0.62x → 0.71x → 0.59x (mixed), while the price went -6.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (196,296 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 121,701 | 0.62x | -3.1% |
| 2026-12-11 | 5 | 139,322 | 0.71x | -4.3% |
| 2026-12-15 (in progress) | 2 | 116,058 | 0.59x | +0.9% |
| **The 3 weeks** | 12 | 128,102 | **0.65x** | **-6.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹559.00 | ₹852.00 | ₹315.00 | 34.4% | ₹611.46 | ₹637.66 | 187,309 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-17 | ₹694.60 |
| top +1% | 2026-08-17 | ₹698.75 |
| 2nd base low | 2026-08-18 | ₹651.75 |
| Pivot | 2026-08-20 | ₹729.85 |
| Breakout | 2026-09-02 | ₹746.00 |
| Last close | 2026-12-15 | ₹559.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-06): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-06): up 154.4% from ₹272.30 (2025-07-29) to ₹692.80 (2026-07-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 6.7%; the stock's usual weekly range 11.1%); ranges 16.4%, 7.6%, 10.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 100.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-21); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-17 over ₹692.70 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +0.9% over that pivot, to ₹698.75 on 2026-08-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹651.75 is 5.9% under the first base's pivot ₹692.70 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-02 the stock closed at a 52-week high; the Nifty 500 stood 3.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +263.3% against the 50-day average on 2026-09-02 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹746.00, +2.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.7% down from the top, 0.0 months from the start (2026-08-17) to the low (2026-08-18) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.4 weeks, 2026-08-17 to 2026-09-01 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-21), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 105 (first third = 100); +4.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-01) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-01: the stock +65.1%, the Nifty 500 -0.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +9.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-06 | Breakout on 2026-08-17 over the pivot ₹692.70 on volume +435.3% vs normal; last close ₹559.00, -19.3% from the pivot | no | vs market, base length |
| Base on top of base | 2026-07-02 | Breakout on 2026-08-17 over the pivot ₹692.80 on volume +435.3% vs normal; last close ₹559.00, -19.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |
| Flat base | 2026-05-26 | Breakout on 2026-07-02 over the pivot ₹609.00 on volume +466.7% vs normal; last close ₹559.00, -8.2% from the pivot | no | flat depth, sideways |
| Base on top of base | 2026-04-22 | Breakout on 2026-05-08 over the pivot ₹515.00 on volume +262.0% vs normal; last close ₹559.00, +8.5% from the pivot | no | short advance, second length, market new lows, consolidation |
| Double bottom | 2026-02-18 | Breakout on 2026-04-08 over the pivot ₹412.00 on volume +97.3% vs normal; last close ₹559.00, +35.7% from the pivot | no | base length, second bottom, consolidation, rs recovery |
| Double bottom | 2025-11-19 | Breakout on 2026-01-01 over the pivot ₹419.40 on volume +245.6% vs normal; last close ₹559.00, +33.3% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk, no wedge, handle drop, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
