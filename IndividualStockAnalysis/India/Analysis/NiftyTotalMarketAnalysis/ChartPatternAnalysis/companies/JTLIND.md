# JTLIND — JTL INDUSTRIES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 54 sessions; pivot ₹82.71 is 16.6% above the last close ₹70.91.** Does not qualify — fails vs market, base length, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JTLIND.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 954). It ranks 954 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +15.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-06-12 (3.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.30x the average day of the 10 weeks before them — lighter — week by week 0.40x → 0.27x → 0.15x (falling), while the price went -3.8%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,402,910 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,348,199 | 0.40x | -1.8% |
| 2026-12-11 | 5 | 926,351 | 0.27x | -0.9% |
| 2026-12-15 (in progress) | 2 | 506,744 | 0.15x | -1.2% |
| **The 3 weeks** | 12 | 1,032,186 | **0.30x** | **-3.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹70.91 | ₹94.00 | ₹40.25 | 24.6% | ₹75.40 | ₹78.66 | 2,913,386 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹93.85 | 2026-09-28 | ₹93.85 |
| 1st bottom | 2026-10-26 | ₹69.00 |
| middle of the W | 2026-11-05 | ₹82.71 |
| 2nd bottom +2.6% | 2026-12-15 | ₹70.80 |
| Pivot | 2026-11-05 | ₹82.71 |
| Last close | 2026-12-15 | ₹70.91 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 0.2% under the year's high ₹94.00 (2026-09-02); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 133.2% from ₹40.25 (2026-03-30) to ₹93.85 (2026-09-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 6.1%; the stock's usual weekly range 10.2%); ranges 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 67.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.5% from the peak ₹93.85 (2026-09-28) to the low ₹69.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.5% against the Nifty 500's 3.8% over the same weeks: 7.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.6 months, 2026-09-28 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹70.80 (2026-12-15) is +2.6% against the first ₹69.00 (2026-10-26) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹82.71 (2026-11-05) is 11.9% below the peak ₹93.85 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹82.71 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 26.5% down from the top, 2.6 months from the start (2026-09-28) to the second bottom (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.8 weeks, 2026-09-28 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 87 then 79 (first third = 100); -25.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.3% over 12 weeks (2026-09-25 → 2026-12-15) and has improved for 0 weeks since; still 27.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -7.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -12.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Flat base forming for 28 sessions; pivot ₹82.71 is 16.6% above the last close ₹70.91 | no | clear uptrend, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-09-02 | Second base forming for 71 sessions; pivot ₹94.00 is 32.6% above the last close ₹70.91 | no | on top, rs in base, rs recovery, rs outperform |
| Flat base | 2026-07-06 | Breakout on 2026-08-28 over the pivot ₹87.20 on volume +505.2% vs normal; last close ₹70.91, -18.7% from the pivot | no | flat depth |
| Double bottom | 2026-07-06 | Breakout on 2026-08-26 over the pivot ₹80.50 on volume +2.4% vs normal; last close ₹70.91, -11.9% from the pivot | no | vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
