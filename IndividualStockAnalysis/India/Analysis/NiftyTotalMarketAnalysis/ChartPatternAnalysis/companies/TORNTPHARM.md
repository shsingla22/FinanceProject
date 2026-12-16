# TORNTPHARM — Torrent Pharmaceuticals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 93 sessions; pivot ₹5,250.00 is 2.8% above the last close ₹5,106.50.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/TORNTPHARM.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +35.7%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2002-11-25 (24.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.96x the average day of the 10 weeks before them — about the same — week by week 1.20x → 0.70x → 1.02x (mixed), while the price went +1.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (381,867 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 460,147 | 1.20x | -0.7% |
| 2026-12-11 | 5 | 266,641 | 0.70x | -0.2% |
| 2026-12-15 (in progress) | 2 | 389,000 | 1.02x | +2.4% |
| **The 3 weeks** | 12 | 367,662 | **0.96x** | **+1.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,106.50 | ₹5,250.00 | ₹3,695.00 | 2.7% | ₹4,795.82 | ₹4,786.76 | 376,314 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹5,250.00 | 2026-08-03 | ₹5,250.00 |
| low −15% | 2026-10-26 | ₹4,466.80 |
| Pivot | 2026-08-03 | ₹5,250.00 |
| Last close | 2026-12-15 | ₹5,106.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 50.8% from ₹3,480.60 (2025-10-14) to ₹5,250.00 (2026-08-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 3.9%, 3.0%, 7.1%, 4.8%, 2.8%, 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 60.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-27); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 93 sessions (18.6 weeks) from 2026-08-03 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 14.9% from the base's high ₹5,250.00 to its low ₹4,466.80 (2026-10-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +15.3% from the cup with handle pivot ₹4,555.10 (breakout 2026-05-25) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.9% down from the top, 2.8 months from the start (2026-08-03) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 18.6 weeks, 2026-08-03 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 97 (first third = 100); +1.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.4% under its 52-week high (2026-09-25) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +13.4%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-03 | Handle forming for 12 sessions; pivot ₹5,176.60 is 1.4% above the last close ₹5,106.50 | no | rounded |
| Base on top of base | 2026-11-30 | Second base forming for 12 sessions; pivot ₹5,176.60 is 1.4% above the last close ₹5,106.50 | no | second length, market new lows, consolidation |
| Double bottom | 2026-08-31 | Breakout on 2026-11-25 over the pivot ₹4,835.00 on volume +21.8% vs normal; last close ₹5,106.50, +5.6% from the pivot | no | depth, second bottom, breakout volume, rs in base |
| Base on top of base | 2026-07-15 | Breakout on 2026-07-31 over the pivot ₹5,085.80 on volume +169.4% vs normal; last close ₹5,106.50, +0.4% from the pivot | no | second length, market new lows, consolidation |
| Base on top of base | 2026-05-25 | Breakout on 2026-07-03 over the pivot ₹4,742.90 on volume -24.8% vs normal; last close ₹5,106.50, +7.7% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Ascending base | 2026-01-19 | Breakout on 2026-07-03 over the pivot ₹4,712.90 on volume -24.8% vs normal; last close ₹5,106.50, +8.4% from the pivot | no | market pullbacks, breakout volume |
| Cup with handle | 2026-03-13 | Breakout on 2026-05-25 over the pivot ₹4,555.10 on volume +183.8% vs normal; last close ₹5,106.50, +12.1% from the pivot | no | rounded, base length, shakeout, no wedge |
| Base on top of base | 2026-05-11 | Breakout on 2026-05-25 over the pivot ₹4,555.10 on volume +183.8% vs normal; last close ₹5,106.50, +12.1% from the pivot | no | second length, market new lows, consolidation |
| Base on top of base | 2026-02-24 | Breakout on 2026-05-11 over the pivot ₹4,482.90 on volume +52.4% vs normal; last close ₹5,106.50, +13.9% from the pivot (the same base also meets the flat base rules) | yes | — |
| Base on top of base | 2026-01-07 | Breakout on 2026-02-16 over the pivot ₹4,130.00 on volume +580.2% vs normal; last close ₹5,106.50, +23.6% from the pivot (the same base also meets the flat base rules) | yes | — |
| Base on top of base | 2025-11-10 | Breakout on 2026-01-02 over the pivot ₹3,882.20 on volume -73.7% vs normal; last close ₹5,106.50, +31.5% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
