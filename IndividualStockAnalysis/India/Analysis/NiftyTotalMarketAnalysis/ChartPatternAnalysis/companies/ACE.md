# ACE — Action Construction Equipment Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 11 sessions; pivot ₹1,368.00 is 2.9% above the last close ₹1,329.20.** Does not qualify — fails second length, market new lows, consolidation.

![weekly chart with the general market](../charts/ACE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +41.6%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-09-26 (20.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.67x the average day of the 10 weeks before them — lighter — week by week 0.90x → 0.53x → 0.43x (falling), while the price went +0.3%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (418,093 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 375,816 | 0.90x | -0.4% |
| 2026-12-11 | 5 | 220,971 | 0.53x | +0.6% |
| 2026-12-15 (in progress) | 2 | 181,692 | 0.43x | +0.0% |
| **The 3 weeks** | 12 | 278,943 | **0.67x** | **+0.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,329.20 | ₹1,368.00 | ₹745.10 | 2.8% | ₹1,194.69 | ₹1,110.17 | 396,276 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-26 | ₹1,295.00 |
| top +9% | 2026-12-01 | ₹1,368.00 |
| 2nd base low | 2026-12-04 | ₹1,306.90 |
| Pivot | 2026-12-01 | ₹1,368.00 |
| Last close | 2026-12-15 | ₹1,329.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-21): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-21): up 70.2% from ₹745.10 (2026-03-30) to ₹1,268.00 (2026-09-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 3 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 4.6%, 3.6%, 2.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 32.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-26 over ₹1,258.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.7% over that pivot, to ₹1,368.00 on 2026-12-01 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,306.90 is 3.9% above the first base's pivot ₹1,258.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 4.5% down from the top, 0.1 months from the start (2026-12-01) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.2 weeks, 2026-12-01 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 100 (first third = 100); +0.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.0% under its 52-week high (2026-10-01), back from a 18.1% fall — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +43.1%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +11.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-21 | Breakout on 2026-11-26 over the pivot ₹1,258.00 on volume +876.4% vs normal; last close ₹1,329.20, +5.7% from the pivot | no | vs market, rounded, base length, shakeout, no wedge |
| Cup with handle | 2026-08-19 | Breakout on 2026-09-17 over the pivot ₹1,189.00 on volume +40.7% vs normal; last close ₹1,329.20, +11.8% from the pivot | no | depth, vs market, rounded, base length, upper half |
| Base on top of base | 2026-08-18 | Breakout on 2026-09-17 over the pivot ₹1,196.00 on volume +40.7% vs normal; last close ₹1,329.20, +11.1% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend |
| Saucer with handle | 2025-10-21 | Breakout on 2026-08-18 over the pivot ₹1,149.00 on volume +201.3% vs normal; last close ₹1,329.20, +15.7% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, rounded |
| Base on top of base | 2026-06-22 | Breakout on 2026-08-03 over the pivot ₹1,087.50 on volume +59.1% vs normal; last close ₹1,329.20, +22.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2025-10-21 | Breakout on 2026-06-18 over the pivot ₹966.75 on volume +64.9% vs normal; last close ₹1,329.20, +37.5% from the pivot | no | clear uptrend, prior uptrend, base length, middle, shakeout, upper half, above 10wk, no wedge, rs recovery |
| Flat base | 2026-04-22 | Breakout on 2026-06-18 over the pivot ₹966.75 on volume +64.9% vs normal; last close ₹1,329.20, +37.5% from the pivot | no | clear uptrend, prior uptrend, rs recovery |
| Double bottom | 2026-05-08 | Breakout on 2026-06-12 over the pivot ₹926.25 on volume +62.1% vs normal; last close ₹1,329.20, +43.5% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
