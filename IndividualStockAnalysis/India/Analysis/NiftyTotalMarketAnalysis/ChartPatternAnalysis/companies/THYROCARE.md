# THYROCARE — Thyrocare Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 12 sessions; pivot ₹558.15 is 6.4% above the last close ₹524.65.** Does not qualify — fails clear uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/THYROCARE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +13.0%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-05-09 (10.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.83x the average day of the 10 weeks before them — about the same — week by week 1.43x → 0.54x → 0.33x (falling), while the price went -0.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (738,980 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,057,095 | 1.43x | -1.5% |
| 2026-12-04 | 5 | 400,061 | 0.54x | +0.9% |
| 2026-12-08 (in progress) | 2 | 244,915 | 0.33x | -0.1% |
| **The 3 weeks** | 11 | 610,774 | **0.83x** | **-0.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹524.65 | ₹662.00 | ₹342.55 | 20.8% | ₹500.04 | ₹532.39 | 788,080 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-20 | ₹528.45 |
| top +7% | 2026-11-20 | ₹554.70 |
| 2nd base low | 2026-12-02 | ₹508.10 |
| Pivot | 2026-11-23 | ₹558.15 |
| Last close | 2026-12-08 | ₹524.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-29): the left peak is 21.3% under the year's high ₹662.00 (2026-08-12) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-29): up 52.0% from ₹342.55 (2026-03-23) to ₹520.80 (2026-10-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 10.6%, 8.7%, 5.4%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 10.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-20 over ₹520.80 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.5% over that pivot, to ₹554.70 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹508.10 is 2.4% under the first base's pivot ₹520.80 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.4% down from the top, 0.4 months from the start (2026-11-20) to the low (2026-12-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.4 weeks, 2026-11-20 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 99 (first third = 100); -1.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.2% over 11 weeks (2026-08-14 → 2026-10-30) and has improved for 6 weeks since; still 18.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -3.1%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-29 | Breakout on 2026-11-20 over the pivot ₹520.80 on volume +1702.6% vs normal; last close ₹524.65, +0.7% from the pivot | no | clear uptrend, flat length, consolidation, rs recovery |
| Base on top of base | 2026-06-08 | Breakout on 2026-08-10 over the pivot ₹617.45 on volume -55.9% vs normal; last close ₹524.65, -15.0% from the pivot (the same base also meets the base on top of base and base on top of base and flat base rules) | no | clear uptrend, market new lows, breakout volume |
| Double bottom | 2026-06-09 | Breakout on 2026-07-27 over the pivot ₹574.90 on volume +506.2% vs normal; last close ₹524.65, -8.7% from the pivot | no | depth, vs market, base length |
| Cup with handle | 2026-06-09 | Breakout on 2026-06-23 over the pivot ₹553.70 on volume +51.9% vs normal; last close ₹524.65, -5.2% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, shakeout, upper half, consolidation |
| Base on top of base | 2026-05-08 | Breakout on 2026-06-08 over the pivot ₹530.00 on volume +151.6% vs normal; last close ₹524.65, -1.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, consolidation |
| Flat base | 2026-02-18 | Breakout on 2026-05-06 over the pivot ₹439.00 on volume +178.7% vs normal; last close ₹524.65, +19.5% from the pivot | no | clear uptrend, flat depth, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
