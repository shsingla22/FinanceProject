# CAMLINFINE — CAMLIN FINE SCIENCES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-06-05 over the pivot ₹132.70 on volume +512.2% vs normal; last close ₹81.16, -38.8% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, consolidation, rs in base, rs recovery, rs outperform.

**§11:** -38.8% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/CAMLINFINE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,204). It ranks 1,204 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -45.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-01-20 (11.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.57x the average day of the 10 weeks before them — heavier — week by week 0.69x → 2.33x → 7.90x (rising), while the price went +13.6%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (850,203 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 586,369 | 0.69x | -0.6% |
| 2026-12-11 | 5 | 1,981,370 | 2.33x | +5.9% |
| 2026-12-15 (in progress) | 2 | 6,712,412 | 7.90x | +8.0% |
| **The 3 weeks** | 12 | 2,188,627 | **2.57x** | **+13.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹81.16 | ₹192.00 | ₹68.00 | 57.7% | ₹78.32 | ₹103.92 | 1,196,401 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹140.00 | 2026-05-07 | ₹140.00 |
| 1st bottom | 2026-05-14 | ₹115.91 |
| middle of the W | 2026-05-15 | ₹132.70 |
| 2nd bottom -2.1% | 2026-06-03 | ₹113.50 |
| Pivot | 2026-05-15 | ₹132.70 |
| Breakout | 2026-06-05 | ₹135.08 |
| Last close | 2026-12-15 | ₹81.16 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 58.0% under the year's high ₹333.30 (2025-06-26) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.5% from ₹96.21 (2026-03-30) to ₹140.00 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 7.3%; the stock's usual weekly range 12.2%); ranges 19.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 42.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.9% from the peak ₹140.00 (2026-05-07) to the low ₹113.50 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.9% against the Nifty 500's 3.9% over the same weeks: 4.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.0 months, 2026-05-07 to 2026-06-05 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹113.50 (2026-06-03) is -2.1% against the first ₹115.91 (2026-05-14) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹132.70 (2026-05-15) is 5.2% below the peak ₹140.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹132.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +512.2% against the 50-day average on 2026-06-05 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹135.08, +1.8% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.9% down from the top, 0.9 months from the start (2026-05-07) to the second bottom (2026-06-03) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-05-07 to 2026-06-04 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-05-15), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 94 (first third = 100); -6.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 66.4% over 42 weeks (2025-06-27 → 2026-04-17) and has improved for 7 weeks since; still 61.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-06-04: the stock -26.9%, the Nifty 500 -6.1% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-04-01 | Breakout on 2026-04-23 over the pivot ₹112.14 on volume +3127.4% vs normal; last close ₹81.16, -27.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, consolidation, rs recovery, rs outperform |
| Double bottom | 2025-12-12 | Breakout on 2026-02-03 over the pivot ₹166.59 on volume +203.5% vs normal; last close ₹81.16, -51.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
