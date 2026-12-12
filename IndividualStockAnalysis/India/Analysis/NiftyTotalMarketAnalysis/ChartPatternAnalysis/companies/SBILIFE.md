# SBILIFE — SBI Life Insurance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 88 sessions; pivot ₹1,915.50 is 5.2% above the last close ₹1,821.00.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SBILIFE.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -8.1%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-10-03 (9.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.92x the average day of the 10 weeks before them — about the same — week by week 0.95x → 0.87x → 0.97x (mixed), while the price went -0.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,363,547 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,298,364 | 0.95x | +1.6% |
| 2026-12-04 | 5 | 1,188,195 | 0.87x | -1.7% |
| 2026-12-08 (in progress) | 2 | 1,316,642 | 0.97x | -0.2% |
| **The 3 weeks** | 11 | 1,251,610 | **0.92x** | **-0.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,821.00 | ₹2,132.00 | ₹1,607.70 | 14.6% | ₹1,752.29 | ₹1,777.93 | 1,351,624 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −16% | 2026-10-23 | ₹1,607.70 |
| base high ₹1,915.50 | 2026-12-01 | ₹1,915.50 |
| Pivot | 2026-12-01 | ₹1,915.50 |
| Last close | 2026-12-08 | ₹1,821.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.2% under the year's high ₹2,132.00 (2026-02-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 12.6% from ₹1,700.40 (2026-06-12) to ₹1,915.00 (2026-08-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 8.0%, 5.0%, 3.4%, 3.6%, 5.1%, 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 70.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 88 sessions (17.6 weeks) from 2026-08-03 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.1% from the base's high ₹1,915.50 to its low ₹1,607.70 (2026-10-23) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -0.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +5.2% from the cup with handle pivot ₹1,820.00 (breakout 2026-07-07) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.0% down from the top, 2.7 months from the start (2026-08-03) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.6 weeks, 2026-08-03 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 100 (first third = 100); -4.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.2% over 26 weeks (2026-03-13 → 2026-09-11) and has improved for 13 weeks since; still 15.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +3.2%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-03 | Breakout on 2026-11-12 over the pivot ₹1,791.40 on volume +64.6% vs normal; last close ₹1,821.00, +1.7% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Base on top of base | 2026-05-25 | Breakout on 2026-08-03 over the pivot ₹1,910.00 on volume -16.3% vs normal; last close ₹1,821.00, -4.7% from the pivot | no | on top, market new lows, breakout volume, rs recovery, rs outperform |
| Base on top of base | 2026-07-15 | Breakout on 2026-07-29 over the pivot ₹1,893.50 on volume +33.6% vs normal; last close ₹1,821.00, -3.8% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-05-26 | Breakout on 2026-07-07 over the pivot ₹1,820.00 on volume +51.7% vs normal; last close ₹1,821.00, +0.1% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-04-16 | Breakout on 2026-07-07 over the pivot ₹1,820.00 on volume +51.7% vs normal; last close ₹1,821.00, +0.1% from the pivot (another base of the same kind, from 2026-05-26, broke out the same day) | no | vs market, base length, upper half, above 10wk, no wedge, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-04-16 | Breakout on 2026-05-25 over the pivot ₹1,895.00 on volume -68.1% vs normal; last close ₹1,821.00, -3.9% from the pivot | no | depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs outperform |
| Double bottom | 2026-02-23 | Breakout on 2026-05-25 over the pivot ₹1,895.00 on volume -68.1% vs normal; last close ₹1,821.00, -3.9% from the pivot | no | second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume, rs in base, rs outperform |
| Base on top of base | 2025-11-20 | Breakout on 2026-01-06 over the pivot ₹2,094.90 on volume -19.2% vs normal; last close ₹1,821.00, -13.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
