# BLUSPRING — BLUSPRING ENTERPRISES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 40 sessions; pivot ₹172.03 is 10.6% above the last close ₹155.54.** Does not qualify — fails vs market, base length, second bottom, rs in base, rs recovery.

![weekly chart with the general market](../charts/BLUSPRING.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,155). It ranks 1,155 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +130.3%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-06-11 (1.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹43.98 on 2026-03-23, with the Nifty 500 in a correction, and is +253.7% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.56x the average day of the 10 weeks before them — lighter — week by week 0.74x → 0.54x → 0.44x (falling), while the price went -1.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (645,575 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 477,070 | 0.74x | -10.7% |
| 2026-12-04 | 5 | 351,722 | 0.54x | +7.3% |
| 2026-12-11 | 5 | 283,175 | 0.44x | +3.1% |
| **The 3 weeks** | 14 | 363,055 | **0.56x** | **-1.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹155.54 | ₹181.90 | ₹43.98 | 14.5% | ₹153.71 | ₹127.34 | 585,726 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹181.90 | 2026-10-15 | ₹181.90 |
| 1st bottom | 2026-10-26 | ₹141.75 |
| middle of the W | 2026-11-11 | ₹172.03 |
| 2nd bottom -5.8% | 2026-11-30 | ₹133.53 |
| Pivot | 2026-11-11 | ₹172.03 |
| Last close | 2026-12-11 | ₹155.54 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 313.6% from ₹43.98 (2026-03-23) to ₹181.90 (2026-10-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 6.8%; the stock's usual weekly range 11.3%); ranges 12.2%, 10.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 45.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.6% from the peak ₹181.90 (2026-10-15) to the low ₹133.53 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.6% against the Nifty 500's 3.8% over the same weeks: 7.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.9 months, 2026-10-15 to 2026-12-11 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹133.53 (2026-11-30) is -5.8% against the first ₹141.75 (2026-10-26) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹172.03 (2026-11-11) is 5.4% below the peak ₹181.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹172.03 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 26.6% down from the top, 1.5 months from the start (2026-10-15) to the second bottom (2026-11-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.0 weeks, 2026-10-15 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-16, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 88 (first third = 100); -13.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.9% over 6 weeks (2026-10-16 → 2026-11-27) and has improved for 2 weeks since; still 13.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +85.7%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-04 | Breakout on 2026-09-24 over the pivot ₹139.80 on volume +200.4% vs normal; last close ₹155.54, +11.3% from the pivot | no | second length, consolidation |
| High tight flag | 2026-07-03 | Breakout on 2026-08-24 over the pivot ₹131.82 on volume +80.3% vs normal; last close ₹155.54, +18.0% from the pivot | no | pole weeks |
| Double bottom | 2026-07-03 | Breakout on 2026-08-21 over the pivot ₹124.74 on volume +158.2% vs normal; last close ₹155.54, +24.7% from the pivot | no | vs market, base length, shakeout, upper half, above 10wk, no wedge, handle drop |
| Flat base | 2026-04-15 | Breakout on 2026-05-20 over the pivot ₹71.88 on volume +113.3% vs normal; last close ₹155.54, +116.4% from the pivot | no | clear uptrend, flat length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
