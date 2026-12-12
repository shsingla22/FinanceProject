# ZYDUSWELL — Zydus Wellness Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 98 sessions; pivot ₹581.00 is 27.6% above the last close ₹455.35.** Does not qualify — fails vs market, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ZYDUSWELL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +7.0%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2009-11-13 (17.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.77x the average day of the 10 weeks before them — about the same — week by week 1.10x → 0.65x → 0.42x (falling), while the price went +1.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (227,224 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 250,203 | 1.10x | +0.5% |
| 2026-12-04 | 5 | 147,857 | 0.65x | +1.0% |
| 2026-12-08 (in progress) | 2 | 94,727 | 0.42x | +0.1% |
| **The 3 weeks** | 11 | 175,414 | **0.77x** | **+1.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹455.35 | ₹611.85 | ₹367.55 | 25.6% | ₹468.53 | ₹510.76 | 211,501 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹611.85 | 2026-07-20 | ₹611.85 |
| 1st bottom | 2026-08-24 | ₹490.00 |
| middle of the W | 2026-09-07 | ₹581.00 |
| 2nd bottom -1.6% | 2026-10-05 | ₹482.00 |
| Pivot | 2026-09-07 | ₹581.00 |
| Last close | 2026-12-08 | ₹455.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 66.5% from ₹367.55 (2026-03-02) to ₹611.85 (2026-07-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 14.9%, 4.1%, 6.8%, 7.8%, 4.6%, 2.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 11.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 21.2% from the peak ₹611.85 (2026-07-20) to the low ₹482.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.2% against the Nifty 500's 8.2% over the same weeks: 2.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.6 months, 2026-07-20 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹482.00 (2026-10-05) is -1.6% against the first ₹490.00 (2026-08-24) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹581.00 (2026-09-07) is 5.0% below the peak ₹611.85 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹581.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.2% down from the top, 2.5 months from the start (2026-07-20) to the second bottom (2026-10-05) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 19.6 weeks, 2026-07-20 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-08-14, 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 85 (first third = 100); -23.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.6% over 20 weeks (2026-07-03 → 2026-11-20) and has improved for 3 weeks since; still 27.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -13.0%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-07 | Right side of the W forming for 63 sessions; pivot ₹526.85 is 15.7% above the last close ₹455.35 | no | vs market, second bottom, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-03 | Flat base forming for 25 sessions; pivot ₹526.85 is 15.7% above the last close ₹455.35 | no | clear uptrend, flat depth, rs recovery, rs outperform |
| Base on top of base | 2026-04-06 | Breakout on 2026-06-29 over the pivot ₹552.40 on volume +2576.1% vs normal; last close ₹455.35, -17.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-05-12 | Breakout on 2026-06-22 over the pivot ₹535.45 on volume +15.4% vs normal; last close ₹455.35, -15.0% from the pivot (another base of the same kind, from 2026-04-13, broke out the same day) | no | depth, vs market, base length, second bottom, breakout volume |
| Double bottom | 2025-10-23 | Breakout on 2026-04-06 over the pivot ₹486.80 on volume +1482.8% vs normal; last close ₹455.35, -6.5% from the pivot | no | vs market, second bottom, rs outperform |
| Double bottom | 2026-01-07 | Breakout on 2026-03-25 over the pivot ₹450.65 on volume -72.1% vs normal; last close ₹455.35, +1.0% from the pivot | no | vs market, base length, second bottom, shakeout, upper half, above 10wk, breakout volume, rs outperform |
| Ascending base | 2026-02-11 | Breakout on 2026-03-25 over the pivot ₹450.65 on volume -72.1% vs normal; last close ₹455.35, +1.0% from the pivot | no | clear uptrend, three pullbacks, higher lows, market pullbacks, breakout volume, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
