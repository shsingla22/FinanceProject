# NMDC — NMDC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 19 sessions; pivot ₹73.07 is 7.9% above the last close ₹67.73.** Does not qualify — fails clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/NMDC.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -11.0%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2008-03-03 (18.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.87x the average day of the 10 weeks before them — about the same — week by week 0.93x → 0.94x → 0.55x (mixed), while the price went -1.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (16,719,955 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 15,560,191 | 0.93x | -1.4% |
| 2026-12-04 | 5 | 15,673,830 | 0.94x | -1.1% |
| 2026-12-08 (in progress) | 2 | 9,260,546 | 0.55x | +0.8% |
| **The 3 weeks** | 11 | 14,466,455 | **0.87x** | **-1.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹67.73 | ₹97.49 | ₹65.15 | 30.5% | ₹68.98 | ₹79.55 | 17,233,905 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹73.07 | 2026-11-11 | ₹73.07 |
| low −9% | 2026-11-25 | ₹66.28 |
| Pivot | 2026-11-11 | ₹73.07 |
| Last close | 2026-12-08 | ₹67.73 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.0% under the year's high ₹97.49 (2026-06-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 12.2% from ₹65.15 (2026-10-23) to ₹73.07 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 5.8%, 4.7%, 4.3%, 4.3%, 1.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 26.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.3% from the base's high ₹73.07 to its low ₹66.28 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.3% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.3% down from the top, 0.5 months from the start (2026-11-11) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-11-11 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 96 (first third = 100); -5.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.6% over 27 weeks (2026-06-05 → 2026-12-08) and has improved for 0 weeks since; still 32.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -24.4%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-27 | Breakout on 2026-05-14 over the pivot ₹92.77 on volume +56.2% vs normal; last close ₹67.73, -27.0% from the pivot — since fallen below the base's last low | no | second length, market new lows, consolidation |
| Double bottom | 2026-01-08 | Breakout on 2026-04-15 over the pivot ₹86.39 on volume -21.0% vs normal; last close ₹67.73, -21.6% from the pivot | no | vs market, second bottom, breakout volume |
| Base on top of base | 2026-01-07 | Breakout on 2026-04-15 over the pivot ₹86.72 on volume -21.0% vs normal; last close ₹67.73, -21.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) (another base of the same kind, from 2026-02-04, broke out the same day) | no | breakout volume |
| Double bottom | 2026-02-04 | Breakout on 2026-04-09 over the pivot ₹83.56 on volume -7.5% vs normal; last close ₹67.73, -18.9% from the pivot | no | base length, breakout volume |
| Cup with handle | 2026-01-08 | Breakout on 2026-02-04 over the pivot ₹85.05 on volume +194.3% vs normal; last close ₹67.73, -20.4% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, consolidation |
| Flat base | 2025-10-09 | Breakout on 2025-12-23 over the pivot ₹79.24 on volume +373.0% vs normal; last close ₹67.73, -14.5% from the pivot — since fallen below the base's last low | no | three bottoms |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
