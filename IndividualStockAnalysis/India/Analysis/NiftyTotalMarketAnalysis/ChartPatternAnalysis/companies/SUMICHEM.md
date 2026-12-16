# SUMICHEM — Sumitomo Chemical India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹365.05 is 7.0% above the last close ₹341.15.** Does not qualify — fails clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SUMICHEM.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -24.9%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-01-27 (6.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.73x the average day of the 10 weeks before them — lighter — week by week 0.91x → 0.56x → 0.71x (mixed), while the price went +2.8%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (532,210 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 485,598 | 0.91x | +7.9% |
| 2026-12-11 | 5 | 296,016 | 0.56x | -1.1% |
| 2026-12-15 (in progress) | 2 | 376,770 | 0.71x | -3.6% |
| **The 3 weeks** | 12 | 388,468 | **0.73x** | **+2.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹341.15 | ₹572.05 | ₹310.85 | 40.4% | ₹349.44 | ₹442.18 | 523,972 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −10% | 2026-11-26 | ₹329.05 |
| base high ₹365.05 | 2026-12-07 | ₹365.05 |
| Pivot | 2026-12-07 | ₹365.05 |
| Last close | 2026-12-15 | ₹341.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 36.5% under the year's high ₹572.05 (2026-08-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.9% from ₹310.85 (2026-10-30) to ₹363.35 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.1%); ranges 8.3%, 5.7%, 4.6%, 8.6%, 5.9%, 6.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 44.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.9% from the base's high ₹365.05 to its low ₹329.05 (2026-11-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.9% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -28.7% from the double bottom pivot ₹509.95 (breakout 2026-07-10) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.4% down from the top, 0.5 months from the start (2026-11-12) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-12 to 2026-12-15 — a square box (4–7 weeks, 9.4% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 100 (first third = 100); -3.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 42.1% over 15 weeks (2026-08-14 → 2026-11-27) and has improved for 3 weeks since; still 41.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -28.1%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-09-19 | Breakout on 2026-08-10 over the pivot ₹551.90 on volume +72.3% vs normal; last close ₹341.15, -38.2% from the pivot — since fallen below the base's last low | no | saucer shallow, vs market, upper half, above 10wk, no wedge, wide loose, heavy selling, rs recovery |
| Base on top of base | 2026-07-15 | Breakout on 2026-08-10 over the pivot ₹551.90 on volume +72.3% vs normal; last close ₹341.15, -38.2% from the pivot — since fallen below the base's last low (the same base also meets the ascending base rules) | no | clear uptrend, second length, market new lows, consolidation, rs recovery |
| Double bottom | 2026-05-07 | Breakout on 2026-07-10 over the pivot ₹509.95 on volume +108.4% vs normal; last close ₹341.15, -33.1% from the pivot | no | clear uptrend, vs market, base length, rs recovery |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-05 over the pivot ₹453.95 on volume +429.1% vs normal; last close ₹341.15, -24.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-01-06 | Breakout on 2026-04-20 over the pivot ₹443.10 on volume +31.4% vs normal; last close ₹341.15, -23.0% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, breakout volume, heavy selling, rs recovery, rs outperform |
| Flat base | 2026-02-11 | Breakout on 2026-04-20 over the pivot ₹444.70 on volume +31.4% vs normal; last close ₹341.15, -23.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-02-11 | Breakout on 2026-04-08 over the pivot ₹401.00 on volume -20.2% vs normal; last close ₹341.15, -14.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
