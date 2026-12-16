# ABDL — Allied Blenders and Distillers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-16 over the pivot ₹768.00 on volume -15.5% vs normal; last close ₹798.40, +4.0% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, breakout volume.

**§11:** +4.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ABDL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +30.1%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-07-02 (2.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹382.10 on 2026-03-23, with the Nifty 500 in a correction, and is +108.9% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.66x the average day of the 10 weeks before them — lighter — week by week 1.06x → 0.34x → 0.45x (mixed), while the price went -4.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,180,315 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,252,585 | 1.06x | +4.5% |
| 2026-12-11 | 5 | 396,924 | 0.34x | -6.4% |
| 2026-12-15 (in progress) | 2 | 528,360 | 0.45x | -2.6% |
| **The 3 weeks** | 12 | 775,356 | **0.66x** | **-4.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹798.40 | ₹916.75 | ₹382.10 | 12.9% | ₹771.28 | ₹677.01 | 746,618 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-21 | ₹656.30 |
| top +10% | 2026-09-24 | ₹722.00 |
| 2nd base low | 2026-10-28 | ₹654.00 |
| Pivot | 2026-11-12 | ₹768.00 |
| Breakout | 2026-11-16 | ₹784.25 |
| Last close | 2026-12-15 | ₹798.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-06): the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-06): up 86.3% from ₹382.10 (2026-03-23) to ₹711.70 (2026-07-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 6.7%, 9.8%, 13.0%, 9.1%, 7.4%, 9.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 42.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-25); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-09-21 over ₹655.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.2% over that pivot, to ₹722.00 on 2026-09-24 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹654.00 is 0.2% under the first base's pivot ₹655.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 35 sessions (7.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-16 the stock closed at a 52-week high; the Nifty 500 stood 1.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -15.5% against the 50-day average on 2026-11-16 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹784.25, +2.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.4% down from the top, 1.1 months from the start (2026-09-24) to the low (2026-10-28) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.0 weeks, 2026-09-24 to 2026-11-13 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-25, 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 98 (first third = 100); +0.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 5.0% under its 52-week high (2026-10-16) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-13: the stock +37.4%, the Nifty 500 +5.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-15 | Breakout on 2026-11-11 over the pivot ₹728.40 on volume -53.2% vs normal; last close ₹798.40, +9.6% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation, rs in base |
| Flat base | 2026-07-06 | Breakout on 2026-09-24 over the pivot ₹711.70 on volume +989.1% vs normal; last close ₹798.40, +12.2% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-07-06 | Breakout on 2026-09-21 over the pivot ₹655.00 on volume +5.0% vs normal; last close ₹798.40, +21.9% from the pivot | no | clear uptrend, vs market, base length, breakout volume |
| Base on top of base | 2026-06-12 | Breakout on 2026-06-29 over the pivot ₹652.60 on volume +321.5% vs normal; last close ₹798.40, +22.3% from the pivot | no | second length, market new lows, consolidation, rs in base |
| Saucer with handle | 2025-11-28 | Breakout on 2026-06-11 over the pivot ₹600.00 on volume +196.7% vs normal; last close ₹798.40, +33.1% from the pivot | no | saucer shallow, rounded, vs market, upper half, above 10wk, no wedge, handle drop, rs recovery, rs outperform |
| Flat base | 2026-05-08 | Breakout on 2026-06-11 over the pivot ₹600.00 on volume +196.7% vs normal; last close ₹798.40, +33.1% from the pivot | no | clear uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
