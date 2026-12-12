# NEWGEN — Newgen Software Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 197 sessions; pivot ₹607.00 is 41.2% above the last close ₹430.00.** Does not qualify — fails clear uptrend, vs market, base length, rs recovery, rs outperform.

![weekly chart with the general market](../charts/NEWGEN.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -50.7%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-01-29 (8.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.82x the average day of the 10 weeks before them — about the same — week by week 0.81x → 0.57x → 1.42x (mixed), while the price went +4.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (858,185 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 698,658 | 0.81x | +1.5% |
| 2026-12-04 | 5 | 492,822 | 0.57x | -2.1% |
| 2026-12-08 (in progress) | 2 | 1,219,130 | 1.42x | +4.7% |
| **The 3 weeks** | 11 | 699,728 | **0.82x** | **+4.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹430.00 | ₹918.00 | ₹401.05 | 53.2% | ₹440.07 | ₹481.28 | 850,287 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹637.50 | 2026-02-19 | ₹637.50 |
| 1st bottom | 2026-03-30 | ₹401.05 |
| middle of the W | 2026-07-13 | ₹607.00 |
| 2nd bottom +0.6% | 2026-11-19 | ₹403.50 |
| Pivot | 2026-07-13 | ₹607.00 |
| Last close | 2026-12-08 | ₹430.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 53.7% under the year's high ₹1,377.15 (2025-05-20) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 39.0% from ₹458.65 (2026-02-17) to ₹637.50 (2026-02-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 9.3%, 6.1%, 4.4%, 6.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-29) traded 12.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05, 2026-07-10, 2026-07-17); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 37.1% from the peak ₹637.50 (2026-02-19) to the low ₹401.05 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 37.1% against the Nifty 500's 12.6% over the same weeks: 2.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 9.6 months, 2026-02-19 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹403.50 (2026-11-19) is +0.6% against the first ₹401.05 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹607.00 (2026-07-13) is 4.8% below the peak ₹637.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹607.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 37.1% down from the top, 9.0 months from the start (2026-02-19) to the second bottom (2026-11-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 39.4 weeks, 2026-02-19 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-02-27); 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-02-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 106 then 94 (first third = 100); -25.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 51.6% over 49 weeks (2025-12-26 → 2026-12-04) and has improved for 1 weeks since; still 49.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -10.1%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -12.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-04-30 | Breakout on 2026-07-13 over the pivot ₹542.90 on volume +1033.0% vs normal; last close ₹430.00, -20.8% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, rs recovery, rs outperform |
| Cup with handle | 2026-06-03 | Breakout on 2026-07-10 over the pivot ₹514.90 on volume +1187.7% vs normal; last close ₹430.00, -16.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-06-03 | Breakout on 2026-07-10 over the pivot ₹514.90 on volume +1187.7% vs normal; last close ₹430.00, -16.5% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
