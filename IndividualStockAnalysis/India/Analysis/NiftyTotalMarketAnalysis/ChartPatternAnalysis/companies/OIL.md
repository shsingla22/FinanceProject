# OIL — Oil India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 63 sessions; pivot ₹514.45 is 20.5% above the last close ₹427.00.** Does not qualify — fails flat depth, sideways, rs in base, rs outperform.

![weekly chart with the general market](../charts/OIL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +3.7%, Nifty 500 +1.6%, Nifty Midcap 150 +2.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2009-09-30 (17.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.67x the average day of the 10 weeks before them — lighter — week by week 0.81x → 0.72x → 0.50x (falling), while the price went -1.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,152,840 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,736,907 | 0.81x | +0.3% |
| 2026-12-04 | 5 | 1,542,723 | 0.72x | -1.8% |
| 2026-12-11 | 5 | 1,077,326 | 0.50x | +0.3% |
| **The 3 weeks** | 14 | 1,431,991 | **0.67x** | **-1.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹427.00 | ₹531.00 | ₹395.60 | 19.6% | ₹439.45 | ₹450.98 | 2,023,049 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹514.45 | 2026-09-10 | ₹514.45 |
| low −19% | 2026-11-25 | ₹419.05 |
| Pivot | 2026-09-10 | ₹514.45 |
| Last close | 2026-12-11 | ₹427.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.1% under the year's high ₹531.00 (2026-05-14); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 31.9% from ₹390.00 (2025-09-10) to ₹514.45 (2026-09-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 8.3%, 3.4%, 4.7%, 3.4%, 5.5%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 54.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 63 sessions (12.6 weeks) from 2026-09-10 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 18.5% from the base's high ₹514.45 to its low ₹419.05 (2026-11-25) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -10.8% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +4.5% from the cup with handle pivot ₹492.50 (breakout 2026-04-28) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.5% down from the top, 2.5 months from the start (2026-09-10) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.6 weeks, 2026-09-10 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-08); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 86 (first third = 100); -17.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.5% over 6 weeks (2026-05-15 → 2026-06-25) and has improved for 24 weeks since; still 23.4% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -0.5%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -15.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-02-04 | Breakout on 2026-05-13 over the pivot ₹506.25 on volume +53.6% vs normal; last close ₹427.00, -15.7% from the pivot — since fallen below the base's last low | no | vs market, rounded, handle length, upper half, above 10wk |
| Base on top of base | 2026-04-28 | Breakout on 2026-05-13 over the pivot ₹504.30 on volume +53.6% vs normal; last close ₹427.00, -15.3% from the pivot — since fallen below the base's last low | no | second length, market new lows, consolidation |
| Cup with handle | 2026-03-04 | Breakout on 2026-04-28 over the pivot ₹492.50 on volume +68.1% vs normal; last close ₹427.00, -13.3% from the pivot — since fallen below the base's last low | no | depth, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-03-04 | Breakout on 2026-04-28 over the pivot ₹492.50 on volume +68.1% vs normal; last close ₹427.00, -13.3% from the pivot (another base of the same kind, from 2026-02-04, broke out the same day) | no | depth, base length |
| Saucer with handle | 2025-06-16 | Breakout on 2026-01-28 over the pivot ₹467.50 on volume +1180.9% vs normal; last close ₹427.00, -8.7% from the pivot | no | clear uptrend, vs market, upper half, rs recovery |
| Base on top of base | 2025-10-30 | Breakout on 2026-01-14 over the pivot ₹449.90 on volume +522.2% vs normal; last close ₹427.00, -5.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs recovery |
| Cup with handle | 2025-11-12 | Breakout on 2026-01-13 over the pivot ₹432.45 on volume +607.9% vs normal; last close ₹427.00, -1.3% from the pivot | no | clear uptrend, depth, vs market, base length, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2025-06-16 | Breakout on 2026-01-13 over the pivot ₹432.45 on volume +607.9% vs normal; last close ₹427.00, -1.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-11-12 | Breakout on 2026-01-01 over the pivot ₹424.95 on volume -5.5% vs normal; last close ₹427.00, +0.5% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
