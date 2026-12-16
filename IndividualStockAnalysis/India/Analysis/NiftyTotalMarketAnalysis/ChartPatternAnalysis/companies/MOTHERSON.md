# MOTHERSON — Samvardhana Motherson International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 89 sessions; pivot ₹174.98 is 3.5% above the last close ₹169.00 (the same base also meets the base on top of base and flat base rules).** Does not qualify — fails three bottoms.

It passes the pattern's own rules and the general rules, and fails only the rules of the document's sections 9–11 (wide and loose structures, faulty patterns, relative strength): three bottoms.

![weekly chart with the general market](../charts/MOTHERSON.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +44.8%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-08-14 (30.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.59x the average day of the 10 weeks before them — heavier — week by week 1.48x → 1.36x → 2.45x (mixed), while the price went +4.6%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (15,733,657 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 23,362,017 | 1.48x | +1.1% |
| 2026-12-11 | 5 | 21,382,119 | 1.36x | +3.6% |
| 2026-12-15 (in progress) | 2 | 38,590,218 | 2.45x | -0.1% |
| **The 3 weeks** | 12 | 25,075,093 | **1.59x** | **+4.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹169.00 | ₹174.98 | ₹102.82 | 3.4% | ₹162.20 | ₹157.24 | 18,262,637 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-07 | ₹168.50 |
| top +7% | 2026-08-07 | ₹169.80 |
| 2nd base low | 2026-10-26 | ₹147.27 |
| Pivot | 2026-12-15 | ₹174.98 |
| Last close | 2026-12-15 | ₹169.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-29): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-29): up 69.2% from ₹89.70 (2025-08-11) to ₹151.77 (2026-05-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 6.5%, 6.7%, 4.7%, 6.7%, 7.4%, 5.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 54.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-08-07 over ₹157.99 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.5% over that pivot, to ₹169.80 on 2026-08-07 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹147.27 is 6.8% under the first base's pivot ₹157.99 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 89 sessions (17.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.3% down from the top, 2.6 months from the start (2026-08-07) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.8 weeks, 2026-08-07 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 3 bottom(s) in the lowest quarter of the base (weeks to 2026-08-07, 2026-10-09, 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ❌ **fail** |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 97 (first third = 100); -1.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.7% under its 52-week high (2026-09-25) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +14.1%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-25 | Breakout on 2026-11-30 over the pivot ₹169.69 on volume +87.4% vs normal; last close ₹169.00, -0.4% from the pivot | no | depth, rounded, base length, upper half, above 10wk, rs in base |
| Base on top of base | 2026-11-11 | Breakout on 2026-11-30 over the pivot ₹169.69 on volume +87.4% vs normal; last close ₹169.00, -0.4% from the pivot | no | second length, market new lows, consolidation, rs in base |
| Double bottom | 2026-09-25 | Breakout on 2026-11-05 over the pivot ₹162.77 on volume +380.1% vs normal; last close ₹169.00, +3.8% from the pivot (another base of the same kind, from 2026-08-19, broke out the same day) | no | depth, base length, rs in base |
| Base on top of base | 2026-05-27 | Breakout on 2026-08-07 over the pivot ₹157.99 on volume +397.3% vs normal; last close ₹169.00, +7.0% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Flat base | 2026-04-22 | Breakout on 2026-05-21 over the pivot ₹136.00 on volume +191.0% vs normal; last close ₹169.00, +24.3% from the pivot | no | flat length |
| Cup with handle | 2026-01-02 | Breakout on 2026-02-10 over the pivot ₹125.49 on volume +283.8% vs normal; last close ₹169.00, +34.7% from the pivot | no | vs market, rounded, base length, above 10wk |
| Base on top of base | 2025-12-12 | Breakout on 2026-02-10 over the pivot ₹125.49 on volume +283.8% vs normal; last close ₹169.00, +34.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
