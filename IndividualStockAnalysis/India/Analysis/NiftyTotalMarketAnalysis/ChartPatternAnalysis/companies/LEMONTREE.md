# LEMONTREE — Lemon Tree Hotels Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 208 sessions; pivot ₹129.99 is 5.4% above the last close ₹123.29.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom, three bottoms, rs recovery.

![weekly chart with the general market](../charts/LEMONTREE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -25.2%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-04-09 (8.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.55x the average day of the 10 weeks before them — lighter — week by week 0.58x → 0.61x → 0.35x (mixed), while the price went -0.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,011,523 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 2,893,107 | 0.58x | +0.4% |
| 2026-12-11 | 5 | 3,073,769 | 0.61x | +0.1% |
| 2026-12-15 (in progress) | 2 | 1,737,789 | 0.35x | -0.7% |
| **The 3 weeks** | 12 | 2,775,830 | **0.55x** | **-0.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹123.29 | ₹166.88 | ₹99.61 | 26.1% | ₹119.46 | ₹113.45 | 4,312,085 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹135.40 | 2026-02-11 | ₹135.40 |
| 1st bottom | 2026-03-16 | ₹99.61 |
| middle of the W | 2026-04-21 | ₹128.38 |
| 2nd bottom +1.3% | 2026-09-16 | ₹100.88 |
| Pivot | 2026-11-25 | ₹129.99 |
| Last close | 2026-12-15 | ₹123.29 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.1% under the year's high ₹180.68 (2025-09-08) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.2% from ₹117.51 (2025-03-03) to ₹135.40 (2026-02-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 7.7%, 5.0%, 5.7%, 5.0%, 3.0%, 3.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 37.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-01, 2026-10-30, 2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.4% from the peak ₹135.40 (2026-02-11) to the low ₹99.61 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.4% against the Nifty 500's 10.1% over the same weeks: 2.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 10.1 months, 2026-02-11 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹100.88 (2026-09-16) is +1.3% against the first ₹99.61 (2026-03-16) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹128.38 (2026-04-21) is 5.2% below the peak ₹135.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹129.99 (2026-11-25) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹122.20 on 2026-12-09, 0.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 50.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹122.20 against the base's midpoint ₹117.50 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹122.20 against the 10-week average ₹118.07 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.0% from the pivot ₹129.99 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 26.4% down from the top, 7.1 months from the start (2026-02-11) to the second bottom (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 41.6 weeks, 2026-02-11 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 3 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13, 2026-05-22, 2026-07-24), each after a weekly close back above its midpoint and 3+ weeks after the one before | ❌ **fail** |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 99 (first third = 100); -6.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 33.6% over 36 weeks (2025-12-26 → 2026-09-04) and has improved for 15 weeks since; still 25.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +11.4%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-20 | Second base forming for 17 sessions; pivot ₹129.99 is 5.4% above the last close ₹123.29 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery |
| Base on top of base | 2026-11-06 | Breakout on 2026-11-20 over the pivot ₹125.60 on volume +51.1% vs normal; last close ₹123.29, -1.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Double bottom | 2026-07-07 | Breakout on 2026-11-06 over the pivot ₹115.68 on volume +77.6% vs normal; last close ₹123.29, +6.6% from the pivot | no | clear uptrend, prior uptrend, vs market, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
