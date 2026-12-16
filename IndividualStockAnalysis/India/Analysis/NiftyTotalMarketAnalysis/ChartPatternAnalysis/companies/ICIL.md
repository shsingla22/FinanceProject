# ICIL — Indo Count Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-23 over the pivot ₹474.65 on volume +76.2% vs normal; last close ₹683.00, +43.9% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails on top, second length, consolidation.

**§11 — the time to sell:** +43.9% above the pivot, its RS line at a 52-week high: "the time to sell is when the stock has advanced rapidly, is extended materially from its base and is showing high relative price strength".

![weekly chart with the general market](../charts/ICIL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +135.8%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-09-12 (21.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.05x the average day of the 10 weeks before them — heavier — week by week 3.74x → 0.72x → 1.15x (mixed), while the price went +15.4%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (800,209 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 2,988,800 | 3.74x | +15.2% |
| 2026-12-11 | 5 | 577,117 | 0.72x | +0.3% |
| 2026-12-15 (in progress) | 2 | 917,244 | 1.15x | -0.1% |
| **The 3 weeks** | 12 | 1,638,673 | **2.05x** | **+15.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹683.00 | ₹729.00 | ₹216.90 | 6.3% | ₹555.29 | ₹458.11 | 1,028,684 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-31 | ₹469.45 |
| top +3% | 2026-08-31 | ₹474.65 |
| 2nd base low | 2026-09-16 | ₹408.05 |
| Pivot | 2026-08-31 | ₹474.65 |
| Breakout | 2026-09-23 | ₹476.55 |
| Last close | 2026-12-15 | ₹683.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-03): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-03): up 113.8% from ₹216.90 (2026-03-23) to ₹463.80 (2026-07-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 6.2%; the stock's usual weekly range 10.3%); ranges 11.4%, 10.1%, 9.2%, 11.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 43.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-31 over ₹462.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.7% over that pivot, to ₹474.65 on 2026-08-31 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹408.05 is 11.7% under the first base's pivot ₹462.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 16 sessions (3.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-23 the stock closed at a 52-week high; the Nifty 500 stood 4.8% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +76.2% against the 50-day average on 2026-09-23 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹476.55, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.0% down from the top, 0.5 months from the start (2026-08-31) to the low (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-08-31 to 2026-09-22 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 102 (first third = 100); +1.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-22) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-22: the stock +87.2%, the Nifty 500 +4.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +22.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-03 | Breakout on 2026-08-31 over the pivot ₹462.00 on volume +96.1% vs normal; last close ₹683.00, +47.8% from the pivot | no | vs market, base length, shakeout, upper half |
| Flat base | 2026-07-03 | Breakout on 2026-08-31 over the pivot ₹463.80 on volume +96.1% vs normal; last close ₹683.00, +47.3% from the pivot | no | flat depth |
| Base on top of base | 2026-06-02 | Breakout on 2026-06-18 over the pivot ₹360.40 on volume +1027.3% vs normal; last close ₹683.00, +89.5% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Double bottom | 2025-05-14 | Breakout on 2026-06-02 over the pivot ₹327.00 on volume +259.8% vs normal; last close ₹683.00, +108.9% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
