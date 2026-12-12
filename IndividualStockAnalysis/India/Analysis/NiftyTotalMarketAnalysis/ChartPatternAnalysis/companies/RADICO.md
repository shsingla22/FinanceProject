# RADICO — Radico Khaitan Ltd

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-30 over the pivot ₹4,747.00 on volume +24.1% vs normal; last close ₹4,718.00, -0.6% from the pivot.** Does not qualify — fails flat depth, breakout volume.

**§11:** -0.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/RADICO.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +46.9%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-06-18 (23.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.02x the average day of the 10 weeks before them — about the same — week by week 0.84x → 1.19x → 0.96x (mixed), while the price went +1.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (403,274 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 340,394 | 0.84x | -0.4% |
| 2026-12-04 | 5 | 479,855 | 1.19x | -1.0% |
| 2026-12-08 (in progress) | 2 | 387,377 | 0.96x | +2.6% |
| **The 3 weeks** | 11 | 412,328 | **1.02x** | **+1.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,718.00 | ₹4,808.60 | ₹2,500.00 | 1.9% | ₹4,500.08 | ₹4,259.78 | 419,919 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹4,747.00 | 2026-08-19 | ₹4,747.00 |
| low −15% | 2026-10-23 | ₹4,025.00 |
| Pivot | 2026-08-19 | ₹4,747.00 |
| Breakout | 2026-11-30 | ₹4,808.60 |
| Last close | 2026-12-08 | ₹4,718.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 89.9% from ₹2,500.00 (2026-03-02) to ₹4,747.00 (2026-08-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 11.5%, 6.8%, 11.5%, 5.6%, 4.4%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 72.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 69 sessions (13.8 weeks) from 2026-08-19 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 15.2% from the base's high ₹4,747.00 to its low ₹4,025.00 (2026-10-23) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -0.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +71.9% from the cup with handle pivot ₹2,761.00 (breakout 2026-04-08) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +24.1% against the 50-day average on 2026-11-30 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,808.60, +1.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.2% down from the top, 2.1 months from the start (2026-08-19) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.8 weeks, 2026-08-19 to 2026-11-27 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-30); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 98 (first third = 100); -1.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 6.8% under its 52-week high (2026-10-09) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-27: the stock +35.1%, the Nifty 500 +4.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-23 | Breakout on 2026-11-12 over the pivot ₹4,613.00 on volume +87.0% vs normal; last close ₹4,718.00, +2.3% from the pivot (another base of the same kind, from 2026-08-19, broke out the same day) | no | base length, second bottom, rs in base |
| Cup with handle | 2026-09-23 | Breakout on 2026-11-04 over the pivot ₹4,365.40 on volume +93.3% vs normal; last close ₹4,718.00, +8.1% from the pivot | no | rounded, base length, upper half, above 10wk, rs in base |
| Base on top of base | 2026-07-06 | Breakout on 2026-07-28 over the pivot ₹4,201.00 on volume +373.6% vs normal; last close ₹4,718.00, +12.3% from the pivot | no | second length, market new lows, consolidation |
| Flat base | 2026-05-20 | Breakout on 2026-06-18 over the pivot ₹3,679.00 on volume +163.1% vs normal; last close ₹4,718.00, +28.2% from the pivot | no | flat length, rs in base |
| Base on top of base | 2026-04-29 | Breakout on 2026-05-19 over the pivot ₹3,532.90 on volume +41.1% vs normal; last close ₹4,718.00, +33.5% from the pivot | no | clear uptrend, short advance, second length, market new lows, consolidation |
| Double bottom | 2025-12-30 | Breakout on 2026-04-16 over the pivot ₹2,921.00 on volume +136.6% vs normal; last close ₹4,718.00, +61.5% from the pivot | no | vs market, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Flat base | 2026-03-11 | Breakout on 2026-04-16 over the pivot ₹2,921.00 on volume +136.6% vs normal; last close ₹4,718.00, +61.5% from the pivot | no | clear uptrend, flat length, rs recovery, rs outperform |
| Cup with handle | 2026-03-11 | Breakout on 2026-04-08 over the pivot ₹2,761.00 on volume -5.5% vs normal; last close ₹4,718.00, +70.9% from the pivot | no | clear uptrend, rounded, base length, shakeout, upper half, above 10wk, breakout volume, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
