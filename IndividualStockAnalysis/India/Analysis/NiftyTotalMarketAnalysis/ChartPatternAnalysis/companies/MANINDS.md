# MANINDS — MAN INDUSTRIES (I) LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 53 sessions; pivot ₹916.00 is 38.9% above the last close ₹659.25.** Does not qualify — fails vs market, base length, rs in base, rs recovery.

![weekly chart with the general market](../charts/MANINDS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 669). Its size segment is the Nifty Microcap 250. Over the last year: the stock +48.9%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-06-24 (21.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.45x the average day of the 10 weeks before them — lighter — week by week 0.40x → 0.68x → 0.27x (mixed), while the price went -9.1%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,017,677 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 405,384 | 0.40x | -4.6% |
| 2026-12-04 | 5 | 690,636 | 0.68x | +2.6% |
| 2026-12-11 | 5 | 278,943 | 0.27x | -7.1% |
| **The 3 weeks** | 14 | 462,102 | **0.45x** | **-9.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹659.25 | ₹1,039.70 | ₹302.05 | 36.6% | ₹761.90 | ₹691.85 | 602,454 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,039.70 | 2026-09-25 | ₹1,039.70 |
| 1st bottom | 2026-11-02 | ₹697.05 |
| middle of the W | 2026-11-12 | ₹916.00 |
| 2nd bottom -2.0% | 2026-11-27 | ₹682.90 |
| Pivot | 2026-11-12 | ₹916.00 |
| Last close | 2026-12-11 | ₹659.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 244.2% from ₹302.05 (2026-02-02) to ₹1,039.70 (2026-09-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 6.7%; the stock's usual weekly range 11.1%); ranges 10.0%, 12.1%, 10.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 34.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 34.3% from the peak ₹1,039.70 (2026-09-25) to the low ₹682.90 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 34.3% against the Nifty 500's 5.2% over the same weeks: 6.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.5 months, 2026-09-25 to 2026-12-11 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹682.90 (2026-11-27) is -2.0% against the first ₹697.05 (2026-11-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹916.00 (2026-11-12) is 11.9% below the peak ₹1,039.70 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹916.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 34.3% down from the top, 2.1 months from the start (2026-09-25) to the second bottom (2026-11-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.6 weeks, 2026-09-25 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 83 then 70 (first third = 100); -39.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 39.7% over 11 weeks (2026-09-25 → 2026-12-11) and has improved for 0 weeks since; still 39.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +29.5%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -17.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-12 | Right side of the W forming for 21 sessions; pivot ₹784.90 is 19.1% above the last close ₹659.25 | no | clear uptrend, vs market, base length, second bottom, consolidation, rs in base, rs recovery |
| Flat base | 2026-06-18 | Breakout on 2026-08-18 over the pivot ₹638.70 on volume +30.2% vs normal; last close ₹659.25, +3.2% from the pivot | no | flat depth, breakout volume |
| Flat base | 2026-04-27 | Breakout on 2026-05-20 over the pivot ₹575.00 on volume +194.1% vs normal; last close ₹659.25, +14.7% from the pivot | no | flat length, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
