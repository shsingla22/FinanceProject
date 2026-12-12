# RADICO — Radico Khaitan Ltd

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 10 sessions; pivot ₹4,808.60 is 3.4% above the last close ₹4,650.40.** Does not qualify — fails second length, market new lows, consolidation.

![weekly chart with the general market](../charts/RADICO.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +45.2%, Nifty 500 +1.6%, Nifty Midcap 150 +2.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-06-18 (23.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.98x the average day of the 10 weeks before them — about the same — week by week 0.84x → 1.19x → 0.87x (mixed), while the price went -0.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (403,274 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 340,394 | 0.84x | -0.4% |
| 2026-12-04 | 5 | 479,855 | 1.19x | -1.0% |
| 2026-12-11 | 5 | 352,758 | 0.87x | +1.1% |
| **The 3 weeks** | 14 | 394,617 | **0.98x** | **-0.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,650.40 | ₹4,808.60 | ₹2,500.00 | 3.3% | ₹4,493.32 | ₹4,257.52 | 425,493 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-04 | ₹4,396.50 |
| top +10% | 2026-11-30 | ₹4,808.60 |
| 2nd base low | 2026-12-04 | ₹4,532.00 |
| Pivot | 2026-11-30 | ₹4,808.60 |
| Last close | 2026-12-11 | ₹4,650.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-23): the left peak is 2.8% under the year's high ₹4,747.00 (2026-08-19); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-23): up 84.6% from ₹2,500.00 (2026-03-02) to ₹4,614.10 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 6.0%, 3.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 84.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-04 over ₹4,365.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.2% over that pivot, to ₹4,808.60 on 2026-11-30 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹4,532.00 is 3.8% above the first base's pivot ₹4,365.40 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 5.8% down from the top, 0.1 months from the start (2026-11-30) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.0 weeks, 2026-11-30 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the base is too short to read a trend in the RS line | — n/a |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 7.8% under its 52-week high (2026-10-09) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +34.8%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-19 | Breakout on 2026-11-30 over the pivot ₹4,747.00 on volume +24.1% vs normal; last close ₹4,650.40, -2.0% from the pivot | no | flat depth, breakout volume |
| Double bottom | 2026-09-23 | Breakout on 2026-11-12 over the pivot ₹4,613.00 on volume +87.0% vs normal; last close ₹4,650.40, +0.8% from the pivot (another base of the same kind, from 2026-08-19, broke out the same day) | no | base length, second bottom, rs in base |
| Cup with handle | 2026-09-23 | Breakout on 2026-11-04 over the pivot ₹4,365.40 on volume +93.3% vs normal; last close ₹4,650.40, +6.5% from the pivot | no | rounded, base length, upper half, above 10wk, rs in base |
| Base on top of base | 2026-07-06 | Breakout on 2026-07-28 over the pivot ₹4,201.00 on volume +373.6% vs normal; last close ₹4,650.40, +10.7% from the pivot | no | second length, market new lows, consolidation |
| Flat base | 2026-05-20 | Breakout on 2026-06-18 over the pivot ₹3,679.00 on volume +163.1% vs normal; last close ₹4,650.40, +26.4% from the pivot | no | flat length, rs in base |
| Base on top of base | 2026-04-29 | Breakout on 2026-05-19 over the pivot ₹3,532.90 on volume +41.1% vs normal; last close ₹4,650.40, +31.6% from the pivot | no | clear uptrend, short advance, second length, market new lows, consolidation |
| Double bottom | 2025-12-30 | Breakout on 2026-04-16 over the pivot ₹2,921.00 on volume +136.6% vs normal; last close ₹4,650.40, +59.2% from the pivot | no | vs market, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Flat base | 2026-03-11 | Breakout on 2026-04-16 over the pivot ₹2,921.00 on volume +136.6% vs normal; last close ₹4,650.40, +59.2% from the pivot | no | clear uptrend, flat length, rs recovery, rs outperform |
| Cup with handle | 2026-03-11 | Breakout on 2026-04-08 over the pivot ₹2,761.00 on volume -5.5% vs normal; last close ₹4,650.40, +68.4% from the pivot | no | clear uptrend, rounded, base length, shakeout, upper half, above 10wk, breakout volume, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
