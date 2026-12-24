# GAUDIUMIVF — Gaudium IVF and Women Health Limited

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 33 sessions; pivot ₹106.55 is 13.1% above the last close ₹94.17.** Does not qualify — fails clear uptrend, vs market, base length, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GAUDIUMIVF.png)

**The market around it.** Not in the Nifty Total Market. Its size segment is the Nifty 500. Over the last year: the stock +17.3%, Nifty 500 +4.5%. The Nifty 500 is in uptrend today.

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.79x the average day of the 10 weeks before them — about the same — week by week 1.10x → 0.68x → 0.29x (falling), while the price went -2.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (305,723 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 335,193 | 1.10x | +1.3% |
| 2026-12-11 | 5 | 206,845 | 0.68x | -3.4% |
| 2026-12-15 (in progress) | 2 | 87,618 | 0.29x | -0.3% |
| **The 3 weeks** | 12 | 240,452 | **0.79x** | **-2.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹94.17 | ₹163.18 | ₹69.18 | 42.3% | ₹99.47 | ₹112.57 | 287,586 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹115.00 | 2026-10-29 | ₹115.00 |
| 1st bottom | 2026-11-26 | ₹95.00 |
| middle of the W | 2026-12-07 | ₹106.55 |
| 2nd bottom -3.2% | 2026-12-15 | ₹92.00 |
| Pivot | 2026-12-07 | ₹106.55 |
| Last close | 2026-12-15 | ₹94.17 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.5% under the year's high ₹163.18 (2026-07-22) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 66.2% from ₹69.18 (2026-03-23) to ₹115.00 (2026-10-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 7.0%; the stock's usual weekly range 11.6%); ranges 4.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 12.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 20.0% from the peak ₹115.00 (2026-10-29) to the low ₹92.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.0% against the Nifty 500's 1.4% over the same weeks: 14.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.5 months, 2026-10-29 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹92.00 (2026-12-15) is -3.2% against the first ₹95.00 (2026-11-26) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹106.55 (2026-12-07) is 7.3% below the peak ₹115.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹106.55 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 20.0% down from the top, 1.5 months from the start (2026-10-29) to the second bottom (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.6 weeks, 2026-10-29 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30, 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 88 then 84 (first third = 100); -19.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 41.3% over 21 weeks (2026-07-24 → 2026-12-15) and has improved for 0 weeks since; still 41.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -7.2%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -14.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-26 | Breakout on 2026-07-13 over the pivot ₹127.80 on volume +169.7% vs normal; last close ₹94.17, -26.3% from the pivot — since fallen below the base's last low | no | flat depth |
| Double bottom | 2026-04-24 | Breakout on 2026-07-10 over the pivot ₹123.00 on volume +103.3% vs normal; last close ₹94.17, -23.4% from the pivot | no | vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
