# SBIN — State Bank of India

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹1,181.60 is 5.6% above the last close ₹1,119.40.** Does not qualify — fails clear uptrend, prior uptrend, flat length, consolidation.

![weekly chart with the general market](../charts/SBIN.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +16.7%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-03-01 (31.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.79x the average day of the 10 weeks before them — about the same — week by week 0.85x → 0.73x → 0.79x (mixed), while the price went -0.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (13,612,980 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 11,521,700 | 0.85x | +0.3% |
| 2026-12-11 | 5 | 9,873,465 | 0.73x | +1.3% |
| 2026-12-15 (in progress) | 2 | 10,722,097 | 0.79x | -1.9% |
| **The 3 weeks** | 12 | 10,701,668 | **0.79x** | **-0.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,119.40 | ₹1,234.70 | ₹933.90 | 9.3% | ₹1,065.54 | ₹1,034.10 | 13,572,096 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,181.60 | 2026-11-23 | ₹1,181.60 |
| low −6% | 2026-12-04 | ₹1,106.80 |
| Pivot | 2026-11-23 | ₹1,181.60 |
| Last close | 2026-12-15 | ₹1,119.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.3% under the year's high ₹1,234.70 (2026-02-24); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.5% from ₹933.90 (2026-05-18) to ₹1,181.60 (2026-11-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 2.4%; the stock's usual weekly range 4.0%); ranges 5.2%, 5.1%, 2.3%, 2.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 49.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-23 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 6.3% from the base's high ₹1,181.60 to its low ₹1,106.80 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 6.3% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -1.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +11.5% from the cup with handle pivot ₹1,059.80 (breakout 2026-07-20) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.3% down from the top, 0.4 months from the start (2026-11-23) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-11-23 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 99 (first third = 100); -1.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.4% over 13 weeks (2026-02-20 → 2026-05-22) and has improved for 30 weeks since; still 11.0% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +9.7%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-07 | Breakout on 2026-11-18 over the pivot ₹1,124.50 on volume +217.6% vs normal; last close ₹1,119.40, -0.5% from the pivot | no | on top |
| Double bottom | 2026-02-24 | Breakout on 2026-08-06 over the pivot ₹1,067.00 on volume +19.2% vs normal; last close ₹1,119.40, +4.9% from the pivot | no | second bottom, upper half, above 10wk, no wedge, breakout volume, rs recovery, rs outperform |
| Base on top of base | 2026-07-20 | Breakout on 2026-08-06 over the pivot ₹1,067.00 on volume +19.2% vs normal; last close ₹1,119.40, +4.9% from the pivot | no | second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-04-20 | Breakout on 2026-07-20 over the pivot ₹1,059.80 on volume +6.9% vs normal; last close ₹1,119.40, +5.6% from the pivot | no | vs market, upper half, breakout volume, rs recovery |
| Ascending base | 2025-01-20 | Breakout on 2026-04-20 over the pivot ₹1,083.60 on volume +72.5% vs normal; last close ₹1,119.40, +3.3% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Flat base | 2025-11-26 | Breakout on 2026-01-06 over the pivot ₹1,015.50 on volume +0.8% vs normal; last close ₹1,119.40, +10.2% from the pivot | no | breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
