# HYUNDAI — Hyundai Motor India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 89 sessions; pivot ₹2,281.00 is 17.6% above the last close ₹1,940.00 (the same base also meets the ascending base and flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, on top, rs in base, rs outperform.

![weekly chart with the general market](../charts/HYUNDAI.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -18.6%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-10-22 (2.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.50x the average day of the 10 weeks before them — heavier — week by week 1.91x → 1.42x → 0.90x (falling), while the price went -12.4%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (780,019 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,489,230 | 1.91x | -9.4% |
| 2026-12-04 | 5 | 1,109,276 | 1.42x | -3.8% |
| 2026-12-08 (in progress) | 2 | 702,809 | 0.90x | +0.5% |
| **The 3 weeks** | 11 | 1,173,538 | **1.50x** | **-12.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,940.00 | ₹2,416.70 | ₹1,658.00 | 19.7% | ₹1,999.04 | ₹2,044.21 | 898,462 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-31 | ₹2,180.70 |
| top +7% | 2026-07-31 | ₹2,208.00 |
| 2nd base low | 2026-10-26 | ₹1,827.00 |
| Pivot | 2026-08-27 | ₹2,281.00 |
| Last close | 2026-12-08 | ₹1,940.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-15): the left peak is 28.8% under the year's high ₹2,890.00 (2025-09-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-15): up 24.2% from ₹1,658.00 (2026-04-06) to ₹2,059.00 (2026-06-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.1%); ranges 11.7%, 4.9%, 8.3%, 11.4%, 6.4%, 2.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 34.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 1 such down week(s) (2026-11-27) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-07-31 over ₹2,064.80 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.9% over that pivot, to ₹2,208.00 on 2026-07-31 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,827.00 is 11.5% under the first base's pivot ₹2,064.80 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 89 sessions (17.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.3% down from the top, 2.9 months from the start (2026-07-31) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.8 weeks, 2026-07-31 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 91 (first third = 100); -14.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.7% over 13 weeks (2026-01-23 → 2026-04-24) and has improved for 33 weeks since; still 19.9% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +2.4%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-19 | Second base forming for 13 sessions; pivot ₹2,247.70 is 15.9% above the last close ₹1,940.00 | no | clear uptrend, on top, second length, market new lows, consolidation, rs in base, rs outperform |
| Cup with handle | 2026-08-27 | Breakout on 2026-11-19 over the pivot ₹2,187.00 on volume +162.3% vs normal; last close ₹1,940.00, -11.3% from the pivot — since fallen below the base's last low | no | clear uptrend, rounded, rs in base |
| Base on top of base | 2026-06-15 | Breakout on 2026-07-31 over the pivot ₹2,064.80 on volume +363.1% vs normal; last close ₹1,940.00, -6.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform |
| Flat base | 2026-04-17 | Breakout on 2026-06-15 over the pivot ₹2,004.60 on volume -63.6% vs normal; last close ₹1,940.00, -3.2% from the pivot | no | clear uptrend, prior uptrend, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2026-01-07 | Breakout on 2026-02-20 over the pivot ₹2,250.00 on volume +59.3% vs normal; last close ₹1,940.00, -13.8% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, rounded, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-01-07 | Breakout on 2026-02-20 over the pivot ₹2,250.00 on volume +59.3% vs normal; last close ₹1,940.00, -13.8% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, base length, second bottom, upper half, above 10wk, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
