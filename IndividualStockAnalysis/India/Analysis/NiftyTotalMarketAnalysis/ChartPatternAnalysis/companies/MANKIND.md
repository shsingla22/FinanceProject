# MANKIND — Mankind Pharma Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-30 over the pivot ₹2,714.00 on volume +120.9% vs normal; last close ₹2,822.10, +4.0% from the pivot.** Does not qualify — fails second length, market new lows, consolidation.

**§11:** +4.0% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MANKIND.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +29.4%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-05-09 (3.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹1,909.70 on 2026-03-23, with the Nifty 500 in a correction, and is +47.8% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.69x the average day of the 10 weeks before them — lighter — week by week 0.89x → 0.48x → 0.69x (mixed), while the price went +4.9%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (695,353 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 622,041 | 0.89x | +2.3% |
| 2026-12-11 | 5 | 330,768 | 0.48x | -0.2% |
| 2026-12-15 (in progress) | 2 | 482,907 | 0.69x | +2.8% |
| **The 3 weeks** | 12 | 477,488 | **0.69x** | **+4.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,822.10 | ₹2,840.00 | ₹1,909.70 | 0.6% | ₹2,587.47 | ₹2,476.46 | 615,340 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-08 | ₹2,582.90 |
| top +6% | 2026-11-09 | ₹2,705.00 |
| 2nd base low | 2026-11-19 | ₹2,584.00 |
| Pivot | 2026-11-27 | ₹2,714.00 |
| Breakout | 2026-11-30 | ₹2,730.00 |
| Last close | 2026-12-15 | ₹2,822.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-29): the left peak is 2.0% under the year's high ₹2,694.90 (2025-07-21); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-29): up 38.3% from ₹1,909.70 (2026-03-23) to ₹2,642.00 (2026-07-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.0%; the stock's usual weekly range 4.9%); ranges 4.5%, 4.1%, 4.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 57.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-08 over ₹2,559.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.7% over that pivot, to ₹2,705.00 on 2026-11-09 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,584.00 is 1.0% above the first base's pivot ₹2,559.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 13 sessions (2.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-30 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +120.9% against the 50-day average on 2026-11-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,730.00, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 4.5% down from the top, 0.3 months from the start (2026-11-09) to the low (2026-11-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.6 weeks, 2026-11-09 to 2026-11-27 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 101 (first third = 100); +1.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.2% under its 52-week high (2026-10-01) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-27: the stock +11.1%, the Nifty 500 +4.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +9.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-20 | Breakout on 2026-11-09 over the pivot ₹2,642.00 on volume +152.8% vs normal; last close ₹2,822.10, +6.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three bottoms |
| Double bottom | 2026-07-29 | Breakout on 2026-11-08 over the pivot ₹2,559.00 on volume -77.7% vs normal; last close ₹2,822.10, +10.3% from the pivot | no | breakout volume |
| Flat base | 2026-01-07 | Breakout on 2026-05-06 over the pivot ₹2,329.90 on volume +56.2% vs normal; last close ₹2,822.10, +21.1% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery |
| Base on top of base | 2026-02-26 | Breakout on 2026-04-23 over the pivot ₹2,284.90 on volume +95.1% vs normal; last close ₹2,822.10, +23.5% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Double bottom | 2026-01-07 | Breakout on 2026-02-25 over the pivot ₹2,089.90 on volume +112.3% vs normal; last close ₹2,822.10, +35.0% from the pivot | no | clear uptrend, prior uptrend, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
