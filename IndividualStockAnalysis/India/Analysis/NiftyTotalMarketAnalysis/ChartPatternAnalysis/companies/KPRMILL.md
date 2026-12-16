# KPRMILL — K.P.R. Mill Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 21 sessions; pivot ₹1,277.00 is 3.2% above the last close ₹1,237.80 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, market new lows.

![weekly chart with the general market](../charts/KPRMILL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +26.6%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-08-28 (19.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.38x the average day of the 10 weeks before them — heavier — week by week 0.84x → 1.84x → 1.59x (mixed), while the price went +1.7%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (348,132 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 293,651 | 0.84x | -0.5% |
| 2026-12-11 | 5 | 642,107 | 1.84x | +2.5% |
| 2026-12-15 (in progress) | 2 | 553,546 | 1.59x | -0.3% |
| **The 3 weeks** | 12 | 482,157 | **1.38x** | **+1.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,237.80 | ₹1,334.00 | ₹796.10 | 7.2% | ₹1,167.03 | ₹1,127.43 | 401,380 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-03 | ₹1,160.00 |
| top +6% | 2026-11-16 | ₹1,217.90 |
| 2nd base low | 2026-11-25 | ₹1,164.10 |
| Pivot | 2026-12-09 | ₹1,277.00 |
| Last close | 2026-12-15 | ₹1,237.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-31): the left peak is 10.2% under the year's high ₹1,334.00 (2026-06-24) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-31): up 50.5% from ₹796.10 (2026-03-12) to ₹1,197.90 (2026-08-31) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 7.5%, 5.5%, 5.4%, 6.9%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 55.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20, 2026-11-27, 2026-12-11); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-03 over ₹1,154.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.5% over that pivot, to ₹1,217.90 on 2026-11-16 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,164.10 is 0.8% above the first base's pivot ₹1,154.40 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 21 sessions (4.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 4.4% down from the top, 0.3 months from the start (2026-11-16) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-16 to 2026-12-15 — a square box (4–7 weeks, 4.4% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 102 (first third = 100); +3.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.8% under its 52-week high (2026-06-25) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +17.3%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-31 | Breakout on 2026-11-16 over the pivot ₹1,206.50 on volume +130.9% vs normal; last close ₹1,237.80, +2.6% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-08-31 | Breakout on 2026-11-03 over the pivot ₹1,154.40 on volume -16.5% vs normal; last close ₹1,237.80, +7.2% from the pivot | no | clear uptrend, base length, second bottom, breakout volume |
| Ascending base | 2026-01-21 | Breakout on 2026-10-30 over the pivot ₹1,110.00 on volume +305.1% vs normal; last close ₹1,237.80, +11.5% from the pivot | no | clear uptrend, prior uptrend |
| Double bottom | 2026-06-24 | Breakout on 2026-08-31 over the pivot ₹1,174.00 on volume +33.5% vs normal; last close ₹1,237.80, +5.4% from the pivot | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk, no wedge, handle drop, breakout volume |
| Base on top of base | 2026-06-03 | Breakout on 2026-06-18 over the pivot ₹1,123.00 on volume +1625.1% vs normal; last close ₹1,237.80, +10.2% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs in base, rs recovery |
| Double bottom | 2025-11-19 | Breakout on 2026-06-01 over the pivot ₹989.15 on volume +226.8% vs normal; last close ₹1,237.80, +25.1% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge, rs recovery, rs outperform |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-01 over the pivot ₹989.15 on volume +226.8% vs normal; last close ₹1,237.80, +25.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-02-03 | Breakout on 2026-05-04 over the pivot ₹936.90 on volume -37.2% vs normal; last close ₹1,237.80, +32.1% from the pivot | no | clear uptrend, breakout volume, heavy selling, rs recovery, rs outperform |
| Flat base | 2026-03-12 | Breakout on 2026-05-04 over the pivot ₹946.50 on volume -37.2% vs normal; last close ₹1,237.80, +30.8% from the pivot | no | clear uptrend, prior uptrend, flat depth, sideways, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
