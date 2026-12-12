# CANTABIL — CANTABIL RETAIL LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 110 sessions; pivot ₹282.30 is 4.0% above the last close ₹271.48 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, short advance.

![weekly chart with the general market](../charts/CANTABIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,184). It ranks 1,184 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +9.2%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-10-12 (16.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.58x the average day of the 10 weeks before them — heavier — week by week 1.08x → 1.46x → 2.89x (rising), while the price went +9.8%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (173,086 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 187,577 | 1.08x | +0.8% |
| 2026-12-04 | 5 | 252,713 | 1.46x | +11.1% |
| 2026-12-08 (in progress) | 2 | 500,290 | 2.89x | -2.0% |
| **The 3 weeks** | 11 | 274,041 | **1.58x** | **+9.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹271.48 | ₹321.50 | ₹208.50 | 15.6% | ₹255.07 | ₹242.64 | 198,057 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-18 | ₹229.25 |
| top +22% | 2026-07-02 | ₹278.00 |
| 2nd base low | 2026-10-05 | ₹220.00 |
| Pivot | 2026-12-07 | ₹282.30 |
| Last close | 2026-12-08 | ₹271.48 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-16): the left peak is 20.2% under the year's high ₹321.50 (2026-02-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-16): up 20.2% from ₹213.41 (2025-05-07) to ₹256.59 (2026-04-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 7.7%, 9.8%, 8.0%, 6.3%, 11.7%, 6.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 32.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 6 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17, 2026-08-21, 2026-11-13, 2026-12-04); 1 such down week(s) (2026-08-07) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-06-18 over ₹227.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +22.2% over that pivot, to ₹278.00 on 2026-07-02 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹220.00 is 3.3% under the first base's pivot ₹227.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 110 sessions (22.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 20.9% down from the top, 3.1 months from the start (2026-07-02) to the low (2026-10-05) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 22.0 weeks, 2026-07-02 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-03, 2026-07-24), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | a head-and-shoulders bottom: shoulders 2026-09-09 ₹233.50 and 2026-10-23 ₹238.01, head 2026-10-05 ₹220.00 | ❌ **fail** |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 105 (first third = 100); -1.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.8% over 15 weeks (2026-02-13 → 2026-05-29) and has improved for 28 weeks since; still 14.6% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +26.6%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-28 | Breakout on 2026-11-11 over the pivot ₹264.77 on volume +454.5% vs normal; last close ₹271.48, +2.5% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base |
| Cup with handle | 2026-08-20 | Breakout on 2026-10-28 over the pivot ₹252.10 on volume +29.8% vs normal; last close ₹271.48, +7.7% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, above 10wk, breakout volume |
| Double bottom | 2026-07-02 | Breakout on 2026-10-28 over the pivot ₹255.00 on volume +29.8% vs normal; last close ₹271.48, +6.5% from the pivot | no | clear uptrend, vs market, second bottom, handle length, upper half, above 10wk, handle drop, breakout volume |
| Double bottom | 2026-08-20 | Breakout on 2026-10-14 over the pivot ₹246.00 on volume +241.3% vs normal; last close ₹271.48, +10.4% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom |
| Flat base | 2026-04-16 | Breakout on 2026-07-02 over the pivot ₹256.59 on volume +2007.2% vs normal; last close ₹271.48, +5.8% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Double bottom | 2026-04-16 | Breakout on 2026-06-18 over the pivot ₹227.50 on volume +36.2% vs normal; last close ₹271.48, +19.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume, rs in base, rs recovery, rs outperform |
| Saucer with handle | 2025-02-05 | Breakout on 2026-02-04 over the pivot ₹307.50 on volume +53.4% vs normal; last close ₹271.48, -11.7% from the pivot | no | saucer shallow, vs market, upper half, above 10wk, no wedge |
| Base on top of base | 2026-01-07 | Breakout on 2026-02-04 over the pivot ₹307.50 on volume +53.4% vs normal; last close ₹271.48, -11.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, consolidation |
| Flat base | 2025-07-18 | Breakout on 2026-01-07 over the pivot ₹293.50 on volume +199.0% vs normal; last close ₹271.48, -7.5% from the pivot | no | clear uptrend, flat depth, rs recovery |
| Cup with handle | 2025-09-22 | Breakout on 2025-12-31 over the pivot ₹272.90 on volume +686.7% vs normal; last close ₹271.48, -0.5% from the pivot | no | clear uptrend, vs market, upper half, above 10wk, three bottoms, rs recovery, rs outperform |
| Double bottom | 2025-07-18 | Breakout on 2025-12-31 over the pivot ₹272.90 on volume +686.7% vs normal; last close ₹271.48, -0.5% from the pivot | no | clear uptrend, vs market, second bottom, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Base on top of base | 2025-12-08 | Breakout on 2025-12-31 over the pivot ₹272.90 on volume +686.7% vs normal; last close ₹271.48, -0.5% from the pivot (another base of the same kind, from 2025-09-22, broke out the same day) | no | clear uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2025-09-22 | Breakout on 2025-12-08 over the pivot ₹262.20 on volume +83.5% vs normal; last close ₹271.48, +3.5% from the pivot | no | clear uptrend, vs market, base length, three bottoms, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
