# ROUTE — Route Mobile Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 240 sessions; pivot ₹649.95 is 47.8% above the last close ₹439.80.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, middle, wide loose, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ROUTE.png)

**The market around it.** It ranks 1,027 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -34.2%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-09-21 (6.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.79x the average day of the 10 weeks before them — about the same — week by week 1.09x → 0.68x → 0.45x (falling), while the price went +5.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (244,205 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 266,485 | 1.09x | +4.0% |
| 2026-12-04 | 5 | 166,778 | 0.68x | +0.5% |
| 2026-12-08 (in progress) | 2 | 109,760 | 0.45x | +0.8% |
| **The 3 weeks** | 11 | 192,668 | **0.79x** | **+5.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹439.80 | ₹769.45 | ₹407.10 | 42.8% | ₹436.10 | ₹489.05 | 202,908 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹769.45 | 2025-12-18 | ₹769.45 |
| 1st bottom | 2026-03-30 | ₹410.70 |
| middle of the W | 2026-07-23 | ₹649.95 |
| 2nd bottom +0.3% | 2026-10-08 | ₹412.10 |
| Pivot | 2026-07-23 | ₹649.95 |
| Last close | 2026-12-08 | ₹439.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 48.3% under the year's high ₹1,487.85 (2024-12-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.9% from ₹636.45 (2025-11-24) to ₹769.45 (2025-12-18) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 8.1%, 4.6%, 10.5%, 7.1%, 6.7%, 2.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 23.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17, 2026-07-24, 2026-10-16); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 46.6% from the peak ₹769.45 (2025-12-18) to the low ₹410.70 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 46.6% against the Nifty 500's 14.8% over the same weeks: 3.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.7 months, 2025-12-18 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹412.10 (2026-10-08) is +0.3% against the first ₹410.70 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹649.95 (2026-07-23) is 15.5% below the peak ₹769.45 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹649.95 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 46.6% down from the top, 9.7 months from the start (2025-12-18) to the second bottom (2026-10-08) — too deep and too long | ❌ **fail** |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 48.0 weeks, 2025-12-18 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-02-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 81 (first third = 100); -40.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 43.0% over 48 weeks (2025-12-19 → 2026-11-20) and has improved for 3 weeks since; still 40.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -13.9%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-03 | Flat base forming for 25 sessions; pivot ₹469.75 is 6.8% above the last close ₹439.80 | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Cup with handle | 2026-05-07 | Breakout on 2026-07-13 over the pivot ₹564.25 on volume +969.5% vs normal; last close ₹439.80, -22.1% from the pivot — since fallen below the base's last low (another base of the same kind, from 2026-02-10, broke out the same day) | no | clear uptrend, vs market, base length, upper half, rs recovery, rs outperform |
| Base on top of base | 2026-05-07 | Breakout on 2026-07-13 over the pivot ₹580.20 on volume +969.5% vs normal; last close ₹439.80, -24.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) (another base of the same kind, from 2026-06-19, broke out the same day) | no | clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform |
| Double bottom | 2026-05-07 | Breakout on 2026-06-19 over the pivot ₹541.95 on volume -30.5% vs normal; last close ₹439.80, -18.8% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-03-18 | Breakout on 2026-04-22 over the pivot ₹518.60 on volume -55.0% vs normal; last close ₹439.80, -15.2% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, sideways, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
