# HAPPSTMNDS — Happiest Minds Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-14 over the pivot ₹419.90 on volume +413.7% vs normal; last close ₹302.65, -27.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, on top, market new lows, consolidation, rs recovery.

**§11:** -27.9% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/HAPPSTMNDS.png)

**The market around it.** It ranks 861 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -38.7%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-09-17 (6.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 9.88x the average day of the 10 weeks before them — heavier — week by week 1.96x → 19.37x → 1.99x (mixed), while the price went +2.0%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (609,285 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,194,583 | 1.96x | -2.1% |
| 2026-12-04 | 5 | 11,802,821 | 19.37x | +3.4% |
| 2026-12-08 (in progress) | 2 | 1,214,774 | 1.99x | +0.8% |
| **The 3 weeks** | 11 | 6,020,181 | **9.88x** | **+2.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹302.65 | ₹519.90 | ₹271.55 | 41.8% | ₹306.09 | ₹345.80 | 1,770,628 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-13 | ₹407.55 |
| top +4% | 2026-07-13 | ₹419.90 |
| 2nd base low | 2026-07-24 | ₹353.80 |
| Pivot | 2026-07-13 | ₹419.90 |
| Breakout | 2026-08-14 | ₹420.20 |
| Last close | 2026-12-08 | ₹302.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-03-11): the left peak is 36.4% under the year's high ₹714.30 (2025-03-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-03-11): up 37.6% from ₹330.20 (2026-03-09) to ₹454.30 (2026-03-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 12.2%, 9.4%, 7.2%, 11.9%, 9.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 30.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07); 1 such down week(s) (2026-07-17) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-07-13 over ₹404.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.9% over that pivot, to ₹419.90 on 2026-07-13 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹353.80 is 12.4% under the first base's pivot ₹404.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 24 sessions (4.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-14 the stock did not close at a 52-week high; the Nifty 500 stood 2.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +413.7% against the 50-day average on 2026-08-14 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹420.20, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.7% down from the top, 0.4 months from the start (2026-07-13) to the low (2026-07-24) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-07-13 to 2026-08-13 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-24), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 103 (first third = 100); +2.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 42.4% over 44 weeks (2025-08-22 → 2026-06-25) and has improved for 7 weeks since; still 35.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-13: the stock +2.0%, the Nifty 500 +1.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +11.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-13 | Breakout on 2026-08-05 over the pivot ₹399.00 on volume +380.1% vs normal; last close ₹302.65, -24.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-07-13 | Breakout on 2026-08-05 over the pivot ₹399.00 on volume +380.1% vs normal; last close ₹302.65, -24.1% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-05-06 | Breakout on 2026-07-13 over the pivot ₹394.40 on volume +838.6% vs normal; last close ₹302.65, -23.3% from the pivot (another base of the same kind, from 2026-03-11, broke out the same day) | no | clear uptrend, prior uptrend, vs market, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-05-06 | Breakout on 2026-07-13 over the pivot ₹404.00 on volume +838.6% vs normal; last close ₹302.65, -25.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
