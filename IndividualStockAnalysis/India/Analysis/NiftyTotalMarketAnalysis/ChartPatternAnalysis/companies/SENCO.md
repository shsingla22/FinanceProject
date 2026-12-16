# SENCO — Senco Gold Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 98 sessions; pivot ₹377.75 is 30.3% above the last close ₹289.90.** Does not qualify — fails vs market, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SENCO.png)

**The market around it.** It ranks 802 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -7.2%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-07-14 (3.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.28x the average day of the 10 weeks before them — lighter — week by week 0.43x → 0.17x → 0.18x (mixed), while the price went -3.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,641,044 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,140,617 | 0.43x | -0.2% |
| 2026-12-11 | 5 | 447,439 | 0.17x | -2.3% |
| 2026-12-15 (in progress) | 2 | 484,110 | 0.18x | -0.8% |
| **The 3 weeks** | 12 | 742,375 | **0.28x** | **-3.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹289.90 | ₹430.00 | ₹276.00 | 32.6% | ₹310.21 | ₹336.91 | 2,483,538 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹430.00 | 2026-07-27 | ₹430.00 |
| 1st bottom | 2026-08-19 | ₹329.05 |
| middle of the W | 2026-08-24 | ₹377.75 |
| 2nd bottom -5.7% | 2026-09-28 | ₹310.15 |
| Pivot | 2026-08-24 | ₹377.75 |
| Last close | 2026-12-15 | ₹289.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 55.8% from ₹276.00 (2026-03-30) to ₹430.00 (2026-07-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 7.4%, 8.7%, 8.5%, 4.6%, 4.5%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 9.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-09); 1 such down week(s) (2026-11-20) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 27.9% from the peak ₹430.00 (2026-07-27) to the low ₹310.15 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.9% against the Nifty 500's 6.6% over the same weeks: 4.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.6 months, 2026-07-27 to 2026-12-15 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹310.15 (2026-09-28) is -5.7% against the first ₹329.05 (2026-08-19) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹377.75 (2026-08-24) is 12.2% below the peak ₹430.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹377.75 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 27.9% down from the top, 2.1 months from the start (2026-07-27) to the second bottom (2026-09-28) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 19.6 weeks, 2026-07-27 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-14), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | a head-and-shoulders bottom: shoulders 2026-10-15 ₹318.00 and 2026-11-16 ₹309.60, head 2026-10-30 ₹291.95 | ❌ **fail** |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 83 (first third = 100); -30.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.3% over 20 weeks (2026-07-31 → 2026-12-15) and has improved for 0 weeks since; still 30.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -17.2%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -12.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-08 | Right side of the W forming for 47 sessions; pivot ₹342.80 is 18.2% above the last close ₹289.90 | no | clear uptrend, vs market, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-10-08 | Flat base forming for 47 sessions; pivot ₹358.80 is 23.8% above the last close ₹289.90 | no | clear uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-05-08 | Breakout on 2026-07-13 over the pivot ₹369.00 on volume +336.6% vs normal; last close ₹289.90, -21.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows, rs in base |
| Cup with handle | 2026-05-08 | Breakout on 2026-07-10 over the pivot ₹361.60 on volume +237.2% vs normal; last close ₹289.90, -19.8% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, rs in base |
| Flat base | 2026-04-08 | Breakout on 2026-05-08 over the pivot ₹353.90 on volume +89.9% vs normal; last close ₹289.90, -18.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |
| Flat base | 2025-11-14 | Breakout on 2026-01-07 over the pivot ₹341.50 on volume +6498.0% vs normal; last close ₹289.90, -15.1% from the pivot — since fallen below the base's last low | no | clear uptrend, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
