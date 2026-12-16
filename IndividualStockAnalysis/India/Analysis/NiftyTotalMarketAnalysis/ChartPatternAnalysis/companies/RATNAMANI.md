# RATNAMANI — Ratnamani Metals & Tubes Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 151 sessions; pivot ₹2,918.40 is 33.5% above the last close ₹2,185.70.** Does not qualify — fails vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/RATNAMANI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -9.4%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-05-09 (20.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.39x the average day of the 10 weeks before them — heavier — week by week 1.30x → 4.14x → 0.73x (mixed), while the price went -4.8%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (28,582 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 37,216 | 1.30x | -2.2% |
| 2026-12-11 | 5 | 118,293 | 4.14x | -2.1% |
| 2026-12-15 (in progress) | 2 | 20,760 | 0.73x | -0.6% |
| **The 3 weeks** | 12 | 68,255 | **2.39x** | **-4.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,185.70 | ₹3,345.00 | ₹1,936.50 | 34.7% | ₹2,334.22 | ₹2,496.16 | 36,187 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹3,345.00 | 2026-05-11 | ₹3,345.00 |
| 1st bottom | 2026-08-07 | ₹2,154.60 |
| middle of the W | 2026-09-29 | ₹2,918.40 |
| 2nd bottom +0.8% | 2026-12-11 | ₹2,172.50 |
| Pivot | 2026-09-29 | ₹2,918.40 |
| Last close | 2026-12-15 | ₹2,185.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 72.7% from ₹1,936.50 (2026-02-11) to ₹3,345.00 (2026-05-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 3.6%; the stock's usual weekly range 6.1%); ranges 5.2%, 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 45.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-08-28); 2 such down week(s) (2026-08-07, 2026-12-11) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 35.6% from the peak ₹3,345.00 (2026-05-11) to the low ₹2,154.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 35.6% against the Nifty 500's 3.7% over the same weeks: 9.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.2 months, 2026-05-11 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹2,172.50 (2026-12-11) is +0.8% against the first ₹2,154.60 (2026-08-07) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹2,918.40 (2026-09-29) is 12.8% below the peak ₹3,345.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹2,918.40 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 35.6% down from the top, 7.0 months from the start (2026-05-11) to the second bottom (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 30.2 weeks, 2026-05-11 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-08-07, 2026-12-11); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-05-22, 2026-07-24), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 88 (first third = 100); -24.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.8% over 13 weeks (2026-09-18 → 2026-12-15) and has improved for 0 weeks since; still 27.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -15.6%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -12.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-29 | Right side of the W forming for 53 sessions; pivot ₹2,560.00 is 17.1% above the last close ₹2,185.70 | no | clear uptrend, vs market, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-13 | Flat base forming for 22 sessions; pivot ₹2,560.00 is 17.1% above the last close ₹2,185.70 | no | clear uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2025-10-27 | Breakout on 2026-04-24 over the pivot ₹2,582.00 on volume +28.0% vs normal; last close ₹2,185.70, -15.3% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop, breakout volume, rs recovery |
| Base on top of base | 2026-02-23 | Breakout on 2026-04-24 over the pivot ₹2,582.00 on volume +28.0% vs normal; last close ₹2,185.70, -15.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, breakout volume, rs recovery |
| Double bottom | 2026-02-23 | Breakout on 2026-04-17 over the pivot ₹2,460.00 on volume -62.1% vs normal; last close ₹2,185.70, -11.2% from the pivot | no | clear uptrend, base length, breakout volume, consolidation, rs recovery |
| Double bottom | 2025-10-27 | Breakout on 2026-02-18 over the pivot ₹2,399.90 on volume +2267.1% vs normal; last close ₹2,185.70, -8.9% from the pivot | no | clear uptrend, prior uptrend, vs market, rs in base, rs recovery, rs outperform |
| Ascending base | 2025-12-12 | Breakout on 2026-02-18 over the pivot ₹2,467.00 on volume +2267.1% vs normal; last close ₹2,185.70, -11.4% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
