# PARADEEP — Paradeep Phosphates Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 24 sessions; pivot ₹157.70 is 7.6% above the last close ₹146.57.** Does not qualify — fails clear uptrend, flat length, rs recovery.

![weekly chart with the general market](../charts/PARADEEP.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -5.6%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-05-27 (4.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.84x the average day of the 10 weeks before them — heavier — week by week 0.35x → 0.46x → 15.01x (rising), while the price went +3.6%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,575,397 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 913,746 | 0.35x | -3.4% |
| 2026-12-11 | 5 | 1,191,198 | 0.46x | +0.9% |
| 2026-12-15 (in progress) | 2 | 38,659,426 | 15.01x | +6.3% |
| **The 3 weeks** | 12 | 7,320,298 | **2.84x** | **+3.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹146.57 | ₹170.50 | ₹99.70 | 14.0% | ₹139.80 | ₹143.20 | 3,851,889 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −14% | 2026-11-17 | ₹135.75 |
| base high ₹157.70 | 2026-12-14 | ₹157.70 |
| Pivot | 2026-12-14 | ₹157.70 |
| Last close | 2026-12-15 | ₹146.57 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.4% under the year's high ₹180.80 (2025-11-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 49.7% from ₹99.70 (2026-03-09) to ₹149.30 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.6%); ranges 7.9%, 5.0%, 4.7%, 4.9%, 3.8%, 14.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 22.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-15); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.9% from the base's high ₹157.70 to its low ₹135.75 (2026-11-17) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +1.2% from the double bottom pivot ₹147.60 (breakout 2026-07-29) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.1% down from the top, 0.2 months from the start (2026-11-11) to the low (2026-11-17) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-11-11 to 2026-12-15 — a square box (4–7 weeks, 9.1% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 99 (first third = 100); +2.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.4% over 14 weeks (2026-08-28 → 2026-12-04) and has improved for 2 weeks since; still 14.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +14.9%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-12-30 | Breakout on 2026-08-25 over the pivot ₹159.50 on volume +546.6% vs normal; last close ₹146.57, -8.1% from the pivot | no | clear uptrend, saucer shallow, rounded, vs market, shakeout, rs recovery |
| Base on top of base | 2026-07-29 | Breakout on 2026-08-25 over the pivot ₹159.50 on volume +546.6% vs normal; last close ₹146.57, -8.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation, rs recovery |
| Double bottom | 2026-07-03 | Breakout on 2026-07-29 over the pivot ₹147.60 on volume +4054.4% vs normal; last close ₹146.57, -0.7% from the pivot | no | clear uptrend, depth, vs market, base length, consolidation, rs recovery |
| Base on top of base | 2026-07-03 | Breakout on 2026-07-29 over the pivot ₹149.20 on volume +4054.4% vs normal; last close ₹146.57, -1.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation, rs recovery |
| Flat base | 2026-04-24 | Breakout on 2026-06-22 over the pivot ₹138.90 on volume +17.0% vs normal; last close ₹146.57, +5.5% from the pivot | no | clear uptrend, flat depth, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
