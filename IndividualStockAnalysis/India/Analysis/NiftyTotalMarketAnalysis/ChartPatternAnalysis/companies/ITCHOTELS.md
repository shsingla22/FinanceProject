# ITCHOTELS — ITC Hotels Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-19 over the pivot ₹181.70 on volume +209.2% vs normal; last close ₹198.58, +9.3% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery.

**§11:** +9.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ITCHOTELS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -4.2%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-01-29 (1.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹137.30 on 2026-03-30, with the Nifty 500 in a correction, and is +44.6% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 4.49x the average day of the 10 weeks before them — heavier — week by week 1.51x → 8.10x → 1.44x (mixed), while the price went +7.8%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,796,841 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 5,745,576 | 1.51x | +0.2% |
| 2026-12-04 | 5 | 30,744,383 | 8.10x | +7.6% |
| 2026-12-08 (in progress) | 2 | 5,461,575 | 1.44x | -0.0% |
| **The 3 weeks** | 11 | 17,057,034 | **4.49x** | **+7.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹198.58 | ₹211.99 | ₹137.30 | 6.3% | ₹175.74 | ₹167.88 | 6,977,453 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-27 | ₹166.30 |
| top +8% | 2026-11-05 | ₹178.00 |
| 2nd base low | 2026-11-16 | ₹172.51 |
| Pivot | 2026-11-17 | ₹181.70 |
| Breakout | 2026-11-19 | ₹183.66 |
| Last close | 2026-12-08 | ₹198.58 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-10): the left peak is 31.8% under the year's high ₹253.67 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-10): up 26.0% from ₹137.30 (2026-03-30) to ₹173.00 (2026-08-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.3%; the stock's usual weekly range 5.6%); ranges 5.9%, 3.9%, 7.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 75.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-10-27 over ₹164.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.2% over that pivot, to ₹178.00 on 2026-11-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹172.51 is 4.9% above the first base's pivot ₹164.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-19 the stock did not close at a 52-week high; the Nifty 500 stood 0.8% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +209.2% against the 50-day average on 2026-11-19 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹183.66, +1.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 3.1% down from the top, 0.4 months from the start (2026-11-05) to the low (2026-11-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.0 weeks, 2026-11-05 to 2026-11-18 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 99 (first third = 100); -0.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.9% over 41 weeks (2025-11-28 → 2026-09-11) and has improved for 10 weeks since; still 14.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-18: the stock +13.7%, the Nifty 500 +4.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-10 | Breakout on 2026-11-05 over the pivot ₹174.40 on volume +73.1% vs normal; last close ₹198.58, +13.9% from the pivot | no | clear uptrend, vs market, shakeout, upper half, no wedge, rs recovery |
| Double bottom | 2026-07-10 | Breakout on 2026-11-05 over the pivot ₹174.40 on volume +73.1% vs normal; last close ₹198.58, +13.9% from the pivot | no | clear uptrend, vs market, second bottom, shakeout, upper half, no wedge, rs recovery |
| Flat base | 2026-09-24 | Breakout on 2026-11-05 over the pivot ₹174.40 on volume +73.1% vs normal; last close ₹198.58, +13.9% from the pivot | no | clear uptrend, prior uptrend, rs recovery |
| Double bottom | 2026-08-10 | Breakout on 2026-10-27 over the pivot ₹164.50 on volume +868.7% vs normal; last close ₹198.58, +20.7% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, three bottoms, rs recovery |
| Base on top of base | 2026-06-22 | Breakout on 2026-07-07 over the pivot ₹184.35 on volume +57.1% vs normal; last close ₹198.58, +7.7% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Flat base | 2026-05-06 | Breakout on 2026-06-19 over the pivot ₹170.25 on volume +343.3% vs normal; last close ₹198.58, +16.6% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Double bottom | 2026-05-06 | Breakout on 2026-06-18 over the pivot ₹159.80 on volume -41.5% vs normal; last close ₹198.58, +24.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
