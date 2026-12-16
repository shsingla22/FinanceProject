# OBEROIRLTY — Oberoi Realty Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 113 sessions; pivot ₹2,002.30 is 7.4% above the last close ₹1,865.00 (the same base also meets the base on top of base rules).** Does not qualify — fails clear uptrend, prior uptrend, on top, rs in base.

![weekly chart with the general market](../charts/OBEROIRLTY.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +14.6%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-10-20 (16.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.32x the average day of the 10 weeks before them — heavier — week by week 1.84x → 1.04x → 0.72x (falling), while the price went -1.3%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (441,243 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 811,365 | 1.84x | +2.4% |
| 2026-12-11 | 5 | 457,294 | 1.04x | -2.4% |
| 2026-12-15 (in progress) | 2 | 316,272 | 0.72x | -1.2% |
| **The 3 weeks** | 12 | 581,320 | **1.32x** | **-1.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,865.00 | ₹2,002.30 | ₹1,391.20 | 6.9% | ₹1,791.61 | ₹1,793.52 | 461,161 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-24 | ₹1,753.10 |
| top +14% | 2026-07-06 | ₹1,986.10 |
| 2nd base low | 2026-10-26 | ₹1,569.00 |
| Pivot | 2026-12-01 | ₹2,002.30 |
| Last close | 2026-12-15 | ₹1,865.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-21): the left peak is 12.5% under the year's high ₹2,005.00 (2025-06-25) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-21): up 26.1% from ₹1,391.20 (2026-03-23) to ₹1,754.00 (2026-04-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 6.2%, 5.3%, 5.9%, 7.5%, 5.4%, 3.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 47.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03, 2026-08-21, 2026-12-04); 1 such down week(s) (2026-07-10) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-06-24 over ₹1,744.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.9% over that pivot, to ₹1,986.10 on 2026-07-06 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,569.00 is 10.0% under the first base's pivot ₹1,744.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 113 sessions (22.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.0% down from the top, 3.7 months from the start (2026-07-06) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 22.6 weeks, 2026-07-06 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18, 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 97 (first third = 100); -6.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 7.2% under its 52-week high (2026-07-03) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +11.7%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-18 | Breakout on 2026-11-26 over the pivot ₹1,882.90 on volume +63.0% vs normal; last close ₹1,865.00, -1.0% from the pivot | no | vs market, rs in base |
| Base on top of base | 2026-04-10 | Breakout on 2026-07-01 over the pivot ₹1,784.90 on volume +19.5% vs normal; last close ₹1,865.00, +4.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume, three bottoms |
| Cup with handle | 2026-04-21 | Breakout on 2026-06-24 over the pivot ₹1,744.00 on volume +99.2% vs normal; last close ₹1,865.00, +6.9% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge, rs recovery |
| Double bottom | 2026-04-21 | Breakout on 2026-06-24 over the pivot ₹1,744.00 on volume +99.2% vs normal; last close ₹1,865.00, +6.9% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, upper half, above 10wk, no wedge, rs recovery |
| Double bottom | 2026-01-05 | Breakout on 2026-04-08 over the pivot ₹1,582.80 on volume +50.0% vs normal; last close ₹1,865.00, +17.8% from the pivot | no | clear uptrend, prior uptrend, rs recovery |
| Flat base | 2026-02-10 | Breakout on 2026-04-08 over the pivot ₹1,582.80 on volume +50.0% vs normal; last close ₹1,865.00, +17.8% from the pivot | no | clear uptrend, prior uptrend, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
