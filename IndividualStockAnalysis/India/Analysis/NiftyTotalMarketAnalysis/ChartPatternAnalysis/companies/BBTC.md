# BBTC — Bombay Burmah Trading Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹1,355.00 is 3.6% above the last close ₹1,307.50.** Does not qualify — fails clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BBTC.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -29.3%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-04-03 (30.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.15x the average day of the 10 weeks before them — lighter — week by week 0.23x → 0.17x → 0.07x (falling), while the price went -0.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (283,694 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 65,935 | 0.23x | -0.8% |
| 2026-12-04 | 5 | 49,191 | 0.17x | +0.3% |
| 2026-12-11 | 5 | 18,803 | 0.07x | +0.2% |
| **The 3 weeks** | 14 | 43,122 | **0.15x** | **-0.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,307.50 | ₹1,938.00 | ₹1,107.50 | 32.5% | ₹1,254.95 | ₹1,413.95 | 144,763 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −8% | 2026-11-18 | ₹1,244.10 |
| base high ₹1,355.00 | 2026-11-18 | ₹1,355.00 |
| Pivot | 2026-11-18 | ₹1,355.00 |
| Last close | 2026-12-11 | ₹1,307.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 33.8% under the year's high ₹2,048.00 (2025-11-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 22.3% from ₹1,107.50 (2026-10-23) to ₹1,355.00 (2026-11-18) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 8.7%, 7.0%, 3.6%, 3.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 68.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-18 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 8.2% from the base's high ₹1,355.00 to its low ₹1,244.10 (2026-11-18) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.2% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -11.5% from the double bottom pivot ₹1,531.70 (breakout 2026-08-03) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.2% down from the top, 0.0 months from the start (2026-11-18) to the low (2026-11-18) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-18 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 99 (first third = 100); -0.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.8% over 45 weeks (2025-12-19 → 2026-10-30) and has improved for 6 weeks since; still 32.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -12.2%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-03 | Breakout on 2026-08-27 over the pivot ₹1,558.00 on volume +41987.1% vs normal; last close ₹1,307.50, -16.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-06-23 | Breakout on 2026-08-03 over the pivot ₹1,531.70 on volume +230.2% vs normal; last close ₹1,307.50, -14.6% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
