# HEROMOTOCO — Hero MotoCorp Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 88 sessions; pivot ₹5,937.00 is 10.9% above the last close ₹5,352.00 (the same base also meets the ascending base and flat base rules).** Does not qualify — fails clear uptrend, rs in base.

![weekly chart with the general market](../charts/HEROMOTOCO.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -10.8%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-04-11 (23.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.72x the average day of the 10 weeks before them — heavier — week by week 1.57x → 1.46x → 2.72x (mixed), while the price went -6.1%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (592,127 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 929,905 | 1.57x | -5.1% |
| 2026-12-11 | 5 | 866,439 | 1.46x | +1.7% |
| 2026-12-15 (in progress) | 2 | 1,609,706 | 2.72x | -2.7% |
| **The 3 weeks** | 12 | 1,016,761 | **1.72x** | **-6.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,352.00 | ₹6,164.00 | ₹4,671.50 | 13.2% | ₹5,380.65 | ₹5,252.24 | 709,733 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-23 | ₹5,173.80 |
| top +15% | 2026-08-10 | ₹5,933.00 |
| 2nd base low | 2026-10-09 | ₹4,825.00 |
| Pivot | 2026-08-11 | ₹5,937.00 |
| Last close | 2026-12-15 | ₹5,352.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-07): the left peak is 14.6% under the year's high ₹6,388.50 (2025-12-05) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-07): up 46.5% from ₹3,725.00 (2025-05-02) to ₹5,458.50 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 3.7%, 6.5%, 6.5%, 8.4%, 4.6%, 4.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 59.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-07-23 over ₹5,140.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +15.4% over that pivot, to ₹5,933.00 on 2026-08-10 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹4,825.00 is 6.1% under the first base's pivot ₹5,140.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 88 sessions (17.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.7% down from the top, 2.0 months from the start (2026-08-10) to the low (2026-10-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.6 weeks, 2026-08-10 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | a head-and-shoulders bottom: shoulders 2026-09-15 ₹5,166.00 and 2026-10-26 ₹4,976.50, head 2026-10-09 ₹4,825.00 | ❌ **fail** |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 97 (first third = 100); -9.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 15.8% over 15 weeks (2026-03-20 → 2026-07-03) and has improved for 24 weeks since; still 10.6% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +6.5%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-05 | Breakout on 2026-11-19 over the pivot ₹5,550.00 on volume +149.8% vs normal; last close ₹5,352.00, -3.6% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-08-11 | Breakout on 2026-11-05 over the pivot ₹5,412.00 on volume +54.9% vs normal; last close ₹5,352.00, -1.1% from the pivot | no | clear uptrend, rounded, shakeout, upper half, above 10wk, no wedge, rs recovery |
| Double bottom | 2026-08-11 | Breakout on 2026-11-05 over the pivot ₹5,448.50 on volume +54.9% vs normal; last close ₹5,352.00, -1.8% from the pivot | no | clear uptrend, vs market, second bottom, upper half, above 10wk, rs recovery |
| Double bottom | 2026-02-05 | Breakout on 2026-08-04 over the pivot ₹5,484.50 on volume +45.4% vs normal; last close ₹5,352.00, -2.4% from the pivot | no | second bottom, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Flat base | 2026-04-10 | Breakout on 2026-08-04 over the pivot ₹5,484.50 on volume +45.4% vs normal; last close ₹5,352.00, -2.4% from the pivot | no | clear uptrend, rs recovery, rs outperform |
| Double bottom | 2026-05-07 | Breakout on 2026-07-23 over the pivot ₹5,140.00 on volume +147.4% vs normal; last close ₹5,352.00, +4.1% from the pivot | no | clear uptrend, vs market, base length, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
