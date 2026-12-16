# IOC — Indian Oil Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 17 sessions; pivot ₹151.84 is 4.0% above the last close ₹146.05 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform.

![weekly chart with the general market](../charts/IOC.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -10.4%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-07-24 (30.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.06x the average day of the 10 weeks before them — about the same — week by week 1.10x → 1.00x → 1.13x (mixed), while the price went +1.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (11,390,786 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 12,503,340 | 1.10x | +0.1% |
| 2026-12-11 | 5 | 11,412,413 | 1.00x | +1.8% |
| 2026-12-15 (in progress) | 2 | 12,860,234 | 1.13x | -0.6% |
| **The 3 weeks** | 12 | 12,108,270 | **1.06x** | **+1.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹146.05 | ₹188.96 | ₹124.92 | 22.7% | ₹141.07 | ₹139.24 | 11,938,853 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-20 | ₹150.50 |
| top +0% | 2026-11-20 | ₹150.50 |
| 2nd base low | 2026-12-02 | ₹140.51 |
| Pivot | 2026-11-23 | ₹151.84 |
| Last close | 2026-12-15 | ₹146.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-15): the left peak is 21.4% under the year's high ₹188.96 (2026-02-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-15): up 14.0% from ₹130.22 (2026-04-02) to ₹148.47 (2026-06-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 5.5%, 6.0%, 3.9%, 4.5%, 3.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 117.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-20 over ₹150.05 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +0.3% over that pivot, to ₹150.50 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹140.51 is 6.4% under the first base's pivot ₹150.05 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 17 sessions (3.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.6% down from the top, 0.4 months from the start (2026-11-20) to the low (2026-12-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-20 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 98 (first third = 100); -3.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.6% over 25 weeks (2026-02-27 → 2026-08-21) and has improved for 17 weeks since; still 25.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +1.1%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-06-15 | Breakout on 2026-11-20 over the pivot ₹150.05 on volume +46.7% vs normal; last close ₹146.05, -2.7% from the pivot | no | clear uptrend, prior uptrend, rounded, rs recovery |
| Base on top of base | 2026-11-05 | Breakout on 2026-11-20 over the pivot ₹150.05 on volume +46.7% vs normal; last close ₹146.05, -2.7% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Double bottom | 2026-08-03 | Breakout on 2026-11-03 over the pivot ₹135.99 on volume +93.3% vs normal; last close ₹146.05, +7.4% from the pivot | no | clear uptrend, prior uptrend, second bottom, rs recovery, rs outperform |
| Base on top of base | 2026-02-11 | Breakout on 2026-02-25 over the pivot ₹182.25 on volume +72.8% vs normal; last close ₹146.05, -19.9% from the pivot — since fallen below the base's last low | no | second length, market new lows, consolidation |
| Base on top of base | 2025-11-11 | Breakout on 2026-02-05 over the pivot ₹174.50 on volume +197.8% vs normal; last close ₹146.05, -16.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend |
| Double bottom | 2025-11-12 | Breakout on 2026-01-28 over the pivot ₹162.25 on volume +44.0% vs normal; last close ₹146.05, -10.0% from the pivot — since fallen below the base's last low | no | depth, vs market, base length, upper half, above 10wk, rs in base |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
