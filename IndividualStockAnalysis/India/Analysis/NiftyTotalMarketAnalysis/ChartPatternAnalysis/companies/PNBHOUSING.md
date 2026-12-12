# PNBHOUSING — PNB Housing Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 39 sessions; pivot ₹1,226.30 is 7.3% above the last close ₹1,142.50 (the same base also meets the flat base rules).** Does not qualify — fails on top, market new lows.

![weekly chart with the general market](../charts/PNBHOUSING.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +27.0%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-11-07 (10.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹729.60 on 2026-03-09, with the Nifty 500 in a correction, and is +56.6% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.79x the average day of the 10 weeks before them — about the same — week by week 0.76x → 0.98x → 0.40x (mixed), while the price went -4.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (970,378 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 739,748 | 0.76x | -2.5% |
| 2026-12-04 | 5 | 946,499 | 0.98x | +0.1% |
| 2026-12-08 (in progress) | 2 | 389,337 | 0.40x | -1.7% |
| **The 3 weeks** | 11 | 770,015 | **0.79x** | **-4.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,142.50 | ₹1,226.30 | ₹729.60 | 6.8% | ₹1,135.56 | ₹1,105.52 | 873,141 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-12 | ₹1,200.00 |
| top +2% | 2026-10-13 | ₹1,224.80 |
| 2nd base low | 2026-11-03 | ₹1,052.70 |
| Pivot | 2026-11-25 | ₹1,226.30 |
| Last close | 2026-12-08 | ₹1,142.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-26): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-26): up 66.0% from ₹729.60 (2026-03-09) to ₹1,211.50 (2026-08-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 5.4%, 5.5%, 7.7%, 6.2%, 6.1%, 3.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 47.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-30) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-10-12 over ₹1,195.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.5% over that pivot, to ₹1,224.80 on 2026-10-13 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,052.70 is 11.9% under the first base's pivot ₹1,195.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 39 sessions (7.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.1% down from the top, 0.7 months from the start (2026-10-13) to the low (2026-11-03) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.8 weeks, 2026-10-13 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 95 (first third = 100); -10.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 11.2% under its 52-week high (2026-10-09) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +17.8%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-13 | Breakout on 2026-10-13 over the pivot ₹1,211.50 on volume -7.3% vs normal; last close ₹1,142.50, -5.7% from the pivot (the same base also meets the ascending base and flat base rules) | no | breakout volume |
| Double bottom | 2026-08-26 | Breakout on 2026-10-12 over the pivot ₹1,195.00 on volume +69.5% vs normal; last close ₹1,142.50, -4.4% from the pivot | no | base length, second bottom |
| Base on top of base | 2026-05-08 | Breakout on 2026-07-07 over the pivot ₹1,105.00 on volume +117.0% vs normal; last close ₹1,142.50, +3.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, short advance, market new lows |
| Double bottom | 2025-06-09 | Breakout on 2026-04-24 over the pivot ₹1,015.75 on volume +116.8% vs normal; last close ₹1,142.50, +12.5% from the pivot | no | vs market, base length, heavy selling, rs in base |
| Flat base | 2026-02-09 | Breakout on 2026-04-08 over the pivot ₹872.00 on volume -11.2% vs normal; last close ₹1,142.50, +31.0% from the pivot | no | clear uptrend, prior uptrend, flat depth, sideways, breakout volume |
| Cup with handle | 2025-11-03 | Breakout on 2025-12-24 over the pivot ₹952.00 on volume +168.9% vs normal; last close ₹1,142.50, +20.0% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge, rs outperform |
| Base on top of base | 2025-10-29 | Breakout on 2025-12-24 over the pivot ₹952.75 on volume +168.9% vs normal; last close ₹1,142.50, +19.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs outperform |
| Double bottom | 2025-11-03 | Breakout on 2025-12-12 over the pivot ₹921.00 on volume +276.6% vs normal; last close ₹1,142.50, +24.0% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
