# CUB — City Union Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 97 sessions; pivot ₹253.99 is 25.7% above the last close ₹202.12 (the same base also meets the base on top of base and base on top of base and flat base rules).** Does not qualify — fails on top, heavy selling, three bottoms, rs recovery, rs outperform.

![weekly chart with the general market](../charts/CUB.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +1.9%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-08-25 (28.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.93x the average day of the 10 weeks before them — heavier — week by week 2.38x → 1.53x → 1.78x (mixed), while the price went -13.3%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,876,696 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 9,225,553 | 2.38x | -8.8% |
| 2026-12-11 | 5 | 5,940,284 | 1.53x | -3.4% |
| 2026-12-15 (in progress) | 2 | 6,913,594 | 1.78x | -1.5% |
| **The 3 weeks** | 12 | 7,471,364 | **1.93x** | **-13.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹202.12 | ₹253.99 | ₹169.84 | 20.4% | ₹221.71 | ₹217.76 | 4,780,740 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-28 | ₹238.14 |
| top +5% | 2026-07-28 | ₹245.38 |
| 2nd base low | 2026-08-04 | ₹200.74 |
| Pivot | 2026-11-23 | ₹253.99 |
| Last close | 2026-12-15 | ₹202.12 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-03): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-03): up 126.8% from ₹107.18 (2025-03-27) to ₹243.08 (2026-02-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 9.4%, 8.9%, 9.5%, 13.2%, 9.6%, 6.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 60.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 3 such down week(s) (2026-07-31, 2026-10-30, 2026-12-04) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-07-28 over ₹234.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.7% over that pivot, to ₹245.38 on 2026-07-28 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹200.74 is 14.4% under the first base's pivot ₹234.40 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 97 sessions (19.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.2% down from the top, 0.2 months from the start (2026-07-28) to the low (2026-08-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 19.4 weeks, 2026-07-28 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-10-30, 2026-12-04); 1 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 3 bottom(s) in the lowest quarter of the base (weeks to 2026-07-31, 2026-10-01, 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ❌ **fail** |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 110 then 99 (first third = 100); -5.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.1% over 10 weeks (2026-10-09 → 2026-12-15) and has improved for 0 weeks since; still 21.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +1.4%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-09-18 | Breakout on 2026-11-20 over the pivot ₹238.95 on volume +581.5% vs normal; last close ₹202.12, -15.4% from the pivot — since fallen below the base's last low | no | higher lows, market pullbacks, rs in base |
| Double bottom | 2026-09-07 | Breakout on 2026-11-12 over the pivot ₹235.18 on volume +41.8% vs normal; last close ₹202.12, -14.1% from the pivot — since fallen below the base's last low | no | vs market, base length, second bottom, upper half, above 10wk, handle drop |
| Cup with handle | 2026-07-28 | Breakout on 2026-08-26 over the pivot ₹225.85 on volume -31.4% vs normal; last close ₹202.12, -10.5% from the pivot — since fallen below the base's last low | no | vs market, base length, upper half, above 10wk, breakout volume, consolidation |
| Cup with handle | 2026-02-03 | Breakout on 2026-07-28 over the pivot ₹234.40 on volume +664.0% vs normal; last close ₹202.12, -13.8% from the pivot — since fallen below the base's last low | no | vs market |
| Base on top of base | 2026-07-07 | Breakout on 2026-07-28 over the pivot ₹234.40 on volume +664.0% vs normal; last close ₹202.12, -13.8% from the pivot — since fallen below the base's last low | no | second length, market new lows, consolidation, rs in base |
| Flat base | 2026-04-28 | Breakout on 2026-07-06 over the pivot ₹220.24 on volume -24.4% vs normal; last close ₹202.12, -8.2% from the pivot | no | flat depth, breakout volume |
| Ascending base | 2026-03-18 | Breakout on 2026-07-06 over the pivot ₹220.13 on volume -24.4% vs normal; last close ₹202.12, -8.2% from the pivot | no | clear uptrend, three pullbacks, higher lows, market pullbacks, breakout volume |
| Cup with handle | 2026-04-28 | Breakout on 2026-06-30 over the pivot ₹208.50 on volume +3.5% vs normal; last close ₹202.12, -3.1% from the pivot | no | vs market, base length, upper half, breakout volume, rs outperform |
| Base on top of base | 2025-11-17 | Breakout on 2025-12-23 over the pivot ₹213.83 on volume -59.2% vs normal; last close ₹202.12, -5.5% from the pivot (the same base also meets the flat base rules) | no | short advance, market new lows, breakout volume |
| Ascending base | 2025-08-01 | Breakout on 2025-12-23 over the pivot ₹213.00 on volume -59.2% vs normal; last close ₹202.12, -5.1% from the pivot | no | three pullbacks, higher lows, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
