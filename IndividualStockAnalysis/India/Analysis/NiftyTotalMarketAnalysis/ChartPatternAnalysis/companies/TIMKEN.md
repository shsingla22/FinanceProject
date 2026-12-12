# TIMKEN — Timken India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 15 sessions; pivot ₹3,236.90 is 9.0% above the last close ₹2,969.40.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TIMKEN.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -6.2%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-02-06 (19.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.36x the average day of the 10 weeks before them — heavier — week by week 0.51x → 4.63x → 0.38x (mixed), while the price went -4.2%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (58,697 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 29,666 | 0.51x | -0.5% |
| 2026-12-04 | 5 | 271,553 | 4.63x | -3.7% |
| 2026-12-08 (in progress) | 2 | 22,174 | 0.38x | -0.1% |
| **The 3 weeks** | 11 | 138,252 | **2.36x** | **-4.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,969.40 | ₹3,925.00 | ₹2,687.90 | 24.3% | ₹2,974.84 | ₹3,214.47 | 73,973 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-17 | ₹3,148.50 |
| top +1% | 2026-11-17 | ₹3,160.00 |
| 2nd base low | 2026-12-07 | ₹2,936.60 |
| Pivot | 2026-12-01 | ₹3,236.90 |
| Last close | 2026-12-08 | ₹2,969.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-06): the left peak is 13.6% under the year's high ₹3,925.00 (2026-06-22) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-06): up 21.1% from ₹2,800.50 (2025-11-28) to ₹3,390.40 (2026-08-06) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 4 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 3.0%, 2.9%, 9.6%, 2.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 10.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-17 over ₹3,141.10 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +0.6% over that pivot, to ₹3,160.00 on 2026-11-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,936.60 is 6.5% under the first base's pivot ₹3,141.10 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 15 sessions (3.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.1% down from the top, 0.7 months from the start (2026-11-17) to the low (2026-12-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-11-17 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-04); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 95 (first third = 100); -5.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.2% over 29 weeks (2026-05-22 → 2026-12-08) and has improved for 0 weeks since; still 26.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -16.9%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-06 | Breakout on 2026-11-17 over the pivot ₹3,141.10 on volume -36.7% vs normal; last close ₹2,969.40, -5.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk, no wedge, breakout volume, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-02-27 | Breakout on 2026-04-22 over the pivot ₹3,618.00 on volume +116.2% vs normal; last close ₹2,969.40, -17.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, on top |
| Saucer with handle | 2025-07-23 | Breakout on 2026-02-26 over the pivot ₹3,356.00 on volume -33.0% vs normal; last close ₹2,969.40, -11.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, shakeout, upper half, above 10wk, breakout volume |
| Base on top of base | 2026-02-03 | Breakout on 2026-02-26 over the pivot ₹3,356.00 on volume -33.0% vs normal; last close ₹2,969.40, -11.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2025-10-31 | Breakout on 2026-02-03 over the pivot ₹3,179.00 on volume +598.8% vs normal; last close ₹2,969.40, -6.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
