# ICICIBANK — ICICI Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 10 sessions; pivot ₹1,685.10 is 0.7% above the last close ₹1,674.00.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation.

![weekly chart with the general market](../charts/ICICIBANK.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +20.2%, Nifty 500 +1.6%, Nifty 100 +0.4%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1997-09-17 (29.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.04x the average day of the 10 weeks before them — about the same — week by week 1.20x → 1.15x → 0.81x (falling), while the price went +2.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (14,527,111 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 17,379,592 | 1.20x | -2.8% |
| 2026-12-04 | 5 | 16,765,287 | 1.15x | +4.4% |
| 2026-12-11 | 5 | 11,715,059 | 0.81x | +0.7% |
| **The 3 weeks** | 14 | 15,137,150 | **1.04x** | **+2.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,674.00 | ₹1,685.10 | ₹1,187.60 | 0.7% | ₹1,526.32 | ₹1,423.52 | 15,494,883 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-03 | ₹1,424.50 |
| top +19% | 2026-11-30 | ₹1,685.10 |
| 2nd base low | 2026-12-04 | ₹1,630.70 |
| Pivot | 2026-11-30 | ₹1,685.10 |
| Last close | 2026-12-11 | ₹1,674.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-20): the left peak is 1.3% under the year's high ₹1,500.00 (2025-07-25); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-20): up 24.6% from ₹1,187.60 (2026-04-02) to ₹1,480.00 (2026-07-20) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 2.3%; the stock's usual weekly range 3.9%); ranges 4.5%, 2.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 117.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-03 over ₹1,411.80 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +19.4% over that pivot, to ₹1,685.10 on 2026-11-30 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,630.70 is 15.5% above the first base's pivot ₹1,411.80 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 3.2% down from the top, 0.1 months from the start (2026-11-30) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.0 weeks, 2026-11-30 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the base is too short to read a trend in the RS line | — n/a |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-12-04) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +27.1%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +8.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-20 | Breakout on 2026-11-05 over the pivot ₹1,480.00 on volume +245.4% vs normal; last close ₹1,674.00, +13.1% from the pivot (the same base also meets the flat base rules) | no | prior uptrend |
| Cup with handle | 2026-07-20 | Breakout on 2026-11-03 over the pivot ₹1,411.80 on volume +55.7% vs normal; last close ₹1,674.00, +18.6% from the pivot | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk |
| Cup with handle | 2026-04-21 | Breakout on 2026-07-17 over the pivot ₹1,433.00 on volume -24.8% vs normal; last close ₹1,674.00, +16.8% from the pivot | no | clear uptrend, prior uptrend, vs market, shakeout, no wedge, breakout volume, rs recovery |
| Saucer with handle | 2025-10-20 | Breakout on 2026-07-17 over the pivot ₹1,433.00 on volume -24.8% vs normal; last close ₹1,674.00, +16.8% from the pivot | no | prior uptrend, rounded, shakeout, no wedge, breakout volume, rs recovery |
| Flat base | 2026-02-13 | Breakout on 2026-07-17 over the pivot ₹1,434.40 on volume -24.8% vs normal; last close ₹1,674.00, +16.7% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume, rs recovery |
| Double bottom | 2025-10-20 | Breakout on 2026-07-02 over the pivot ₹1,393.10 on volume -3.9% vs normal; last close ₹1,674.00, +20.2% from the pivot | no | prior uptrend, base length, second bottom, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
