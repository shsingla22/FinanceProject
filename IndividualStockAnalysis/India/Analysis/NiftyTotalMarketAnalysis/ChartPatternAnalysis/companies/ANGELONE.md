# ANGELONE — Angel One Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-30 over the pivot ₹382.90 on volume +202.5% vs normal; last close ₹388.35, +1.4% from the pivot.** Does not qualify — fails second length, market new lows, consolidation.

**§11:** +1.4% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ANGELONE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +38.0%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-10-05 (6.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹208.63 on 2026-03-13, with the Nifty 500 in a correction, and is +86.1% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.56x the average day of the 10 weeks before them — heavier — week by week 1.86x → 1.56x → 0.94x (falling), while the price went +11.5%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (8,138,608 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 15,157,289 | 1.86x | +8.0% |
| 2026-12-04 | 5 | 12,718,120 | 1.56x | +3.6% |
| 2026-12-08 (in progress) | 2 | 7,675,212 | 0.94x | -0.3% |
| **The 3 weeks** | 11 | 12,688,198 | **1.56x** | **+11.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹388.35 | ₹396.95 | ₹208.63 | 2.2% | ₹333.72 | ₹321.26 | 9,914,494 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹326.15 |
| top +10% | 2026-11-13 | ₹353.15 |
| 2nd base low | 2026-11-20 | ₹331.35 |
| Pivot | 2026-11-27 | ₹382.90 |
| Breakout | 2026-11-30 | ₹385.50 |
| Last close | 2026-12-08 | ₹388.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-19): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-19): up 72.8% from ₹208.63 (2026-03-13) to ₹360.45 (2026-06-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 7.1%, 13.7%, 12.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 46.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 1 such down week(s) (2026-11-20) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-05 over ₹321.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +9.7% over that pivot, to ₹353.15 on 2026-11-13 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹331.35 is 2.9% above the first base's pivot ₹321.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-30 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +202.5% against the 50-day average on 2026-11-30 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹385.50, +0.7% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.2% down from the top, 0.2 months from the start (2026-11-13) to the low (2026-11-20) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.0 weeks, 2026-11-13 to 2026-11-27 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-20); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 107 (first third = 100); +6.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-11-27) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-27: the stock +11.6%, the Nifty 500 +4.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +16.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-06-19 | Breakout on 2026-11-05 over the pivot ₹321.90 on volume +64.8% vs normal; last close ₹388.35, +20.6% from the pivot | no | vs market, upper half, above 10wk, no wedge, handle drop, rs outperform |
| Double bottom | 2026-06-19 | Breakout on 2026-11-05 over the pivot ₹321.90 on volume +64.8% vs normal; last close ₹388.35, +20.6% from the pivot | no | vs market, second bottom, rs outperform |
| Base on top of base | 2026-10-15 | Breakout on 2026-11-05 over the pivot ₹321.90 on volume +64.8% vs normal; last close ₹388.35, +20.6% from the pivot (the same base also meets the ascending base rules) | no | clear uptrend, on top, second length, market new lows, consolidation, rs outperform |
| Flat base | 2026-09-15 | Breakout on 2026-10-15 over the pivot ₹312.00 on volume +108.7% vs normal; last close ₹388.35, +24.5% from the pivot | no | clear uptrend, flat length |
| Base on top of base | 2026-05-25 | Breakout on 2026-06-15 over the pivot ₹351.00 on volume +42.3% vs normal; last close ₹388.35, +10.6% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Saucer with handle | 2025-06-05 | Breakout on 2026-05-21 over the pivot ₹334.95 on volume +130.8% vs normal; last close ₹388.35, +15.9% from the pivot | no | clear uptrend, saucer shallow, rounded, vs market, no wedge, three bottoms |
| Flat base | 2026-04-22 | Breakout on 2026-05-21 over the pivot ₹334.95 on volume +130.8% vs normal; last close ₹388.35, +15.9% from the pivot | no | flat length |
| Ascending base | 2026-03-11 | Breakout on 2026-05-19 over the pivot ₹324.40 on volume +102.3% vs normal; last close ₹388.35, +19.7% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Double bottom | 2025-11-18 | Breakout on 2026-01-16 over the pivot ₹260.80 on volume +563.0% vs normal; last close ₹388.35, +48.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs in base, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
