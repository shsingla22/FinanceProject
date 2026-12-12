# INOXINDIA — INOX India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 70 sessions; pivot ₹2,396.90 is 2.2% above the last close ₹2,345.40.** Does not qualify — fails on top.

![weekly chart with the general market](../charts/INOXINDIA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +103.6%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-12-21 (3.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.82x the average day of the 10 weeks before them — about the same — week by week 0.46x → 1.12x → 0.77x (mixed), while the price went +10.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (320,883 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 146,828 | 0.46x | +0.9% |
| 2026-12-04 | 5 | 359,621 | 1.12x | +8.0% |
| 2026-12-08 (in progress) | 2 | 247,896 | 0.77x | +1.5% |
| **The 3 weeks** | 11 | 261,928 | **0.82x** | **+10.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,345.40 | ₹2,396.90 | ₹1,068.20 | 2.1% | ₹2,057.35 | ₹1,976.89 | 301,524 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-27 | ₹2,177.90 |
| top +11% | 2026-08-27 | ₹2,224.00 |
| 2nd base low | 2026-11-04 | ₹1,806.00 |
| Pivot | 2026-12-08 | ₹2,396.90 |
| Last close | 2026-12-08 | ₹2,345.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-22): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-22): up 99.0% from ₹1,065.00 (2025-08-18) to ₹2,119.80 (2026-07-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 10.5%, 5.4%, 13.7%, 5.4%, 10.0%, 4.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 25.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-28, 2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-08-27 over ₹2,010.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.6% over that pivot, to ₹2,224.00 on 2026-08-27 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,806.00 is 10.1% under the first base's pivot ₹2,010.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 70 sessions (14.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.8% down from the top, 2.3 months from the start (2026-08-27) to the low (2026-11-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 14.0 weeks, 2026-08-27 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-08-28, 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 95 (first third = 100); +6.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.7% under its 52-week high (2026-10-01), back from a 17.3% fall — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +40.9%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +13.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-22 | Breakout on 2026-08-27 over the pivot ₹2,010.00 on volume +1431.5% vs normal; last close ₹2,345.40, +16.7% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, rs in base |
| Base on top of base | 2026-06-22 | Breakout on 2026-08-27 over the pivot ₹2,119.80 on volume +1431.5% vs normal; last close ₹2,345.40, +10.6% from the pivot (the same base also meets the flat base rules) | no | short advance, market new lows |
| Base on top of base | 2026-04-22 | Breakout on 2026-06-08 over the pivot ₹1,615.90 on volume +389.1% vs normal; last close ₹2,345.40, +45.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, market new lows |
| Double bottom | 2025-09-18 | Breakout on 2026-04-10 over the pivot ₹1,260.00 on volume +798.9% vs normal; last close ₹2,345.40, +86.1% from the pivot (another base of the same kind, from 2025-07-02, broke out the same day) | no | depth, vs market, base length |
| Flat base | 2026-02-16 | Breakout on 2026-03-25 over the pivot ₹1,230.00 on volume +236.5% vs normal; last close ₹2,345.40, +90.7% from the pivot | no | clear uptrend |
| Ascending base | 2026-01-08 | Breakout on 2026-03-25 over the pivot ₹1,215.00 on volume +236.5% vs normal; last close ₹2,345.40, +93.0% from the pivot | no | three pullbacks |
| Double bottom | 2025-11-17 | Breakout on 2026-03-24 over the pivot ₹1,201.00 on volume +64.5% vs normal; last close ₹2,345.40, +95.3% from the pivot | no | vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
