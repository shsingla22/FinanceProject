# AURUM — AURUM PROPTECH LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 76 sessions; pivot ₹268.38 is 24.9% above the last close ₹214.88.** Does not qualify — fails flat depth, rs in base, rs recovery.

![weekly chart with the general market](../charts/AURUM.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,242). It ranks 1,242 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +27.6%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-08-19 (11.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.21x the average day of the 10 weeks before them — lighter — week by week 0.27x → 0.17x → 0.16x (falling), while the price went -3.9%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (487,477 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 133,268 | 0.27x | -1.1% |
| 2026-12-11 | 5 | 82,419 | 0.17x | -0.1% |
| 2026-12-15 (in progress) | 2 | 76,076 | 0.16x | -2.7% |
| **The 3 weeks** | 12 | 102,549 | **0.21x** | **-3.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹214.88 | ₹268.38 | ₹151.90 | 19.9% | ₹217.50 | ₹217.91 | 457,923 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹268.38 | 2026-10-16 | ₹268.38 |
| low −27% | 2026-10-30 | ₹196.81 |
| Pivot | 2026-10-16 | ₹268.38 |
| Last close | 2026-12-15 | ₹214.88 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.5% under the year's high ₹264.64 (2026-07-15); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 57.6% from ₹151.90 (2026-03-30) to ₹239.39 (2026-08-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 7.4%, 6.0%, 9.9%, 6.1%, 5.7%, 4.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 27.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 76 sessions (15.2 weeks) from 2026-08-26 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 26.7% from the base's high ₹268.38 to its low ₹196.81 (2026-10-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 26.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +32.3% from the double bottom pivot ₹180.99 (breakout 2026-04-21) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.8% down from the top, 2.1 months from the start (2026-08-26) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.2 weeks, 2026-08-26 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-16); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 92 (first third = 100); -10.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.6% over 10 weeks (2026-10-09 → 2026-12-15) and has improved for 0 weeks since; still 16.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +11.7%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-30 | Breakout on 2026-07-14 over the pivot ₹237.00 on volume +289.4% vs normal; last close ₹214.88, -9.3% from the pivot | no | clear uptrend, short advance, second length, market new lows, consolidation |
| Double bottom | 2025-07-23 | Breakout on 2026-06-24 over the pivot ₹209.80 on volume +31.7% vs normal; last close ₹214.88, +2.4% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Base on top of base | 2026-04-23 | Breakout on 2026-06-22 over the pivot ₹206.50 on volume +61.3% vs normal; last close ₹214.88, +4.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Ascending base | 2025-04-08 | Breakout on 2026-06-19 over the pivot ₹201.76 on volume +6.0% vs normal; last close ₹214.88, +6.5% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, breakout volume |
| Double bottom | 2026-01-19 | Breakout on 2026-06-17 over the pivot ₹189.99 on volume +57.5% vs normal; last close ₹214.88, +13.1% from the pivot | no | clear uptrend, vs market, second bottom |
| Double bottom | 2026-02-24 | Breakout on 2026-04-21 over the pivot ₹180.99 on volume +37.5% vs normal; last close ₹214.88, +18.7% from the pivot | no | clear uptrend, base length, second bottom, breakout volume, rs recovery |
| Base on top of base | 2025-12-24 | Breakout on 2026-01-19 over the pivot ₹196.00 on volume +1021.7% vs normal; last close ₹214.88, +9.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation, rs recovery |
| Double bottom | 2025-09-29 | Breakout on 2025-12-23 over the pivot ₹184.00 on volume +1102.8% vs normal; last close ₹214.88, +16.8% from the pivot (another base of the same kind, from 2025-09-02, broke out the same day) | no | clear uptrend, prior uptrend, vs market, shakeout, upper half, no wedge, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
