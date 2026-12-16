# MENONBE — MENON BEARINGS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-07-16 over the pivot ₹182.01 on volume -34.7% vs normal; last close ₹384.75, +111.4% from the pivot.** Does not qualify — fails vs market, base length, second bottom, breakout volume, consolidation.

**§11 — the time to sell:** +111.4% above the pivot, its RS line at a 52-week high: "the time to sell is when the stock has advanced rapidly, is extended materially from its base and is showing high relative price strength".

![weekly chart with the general market](../charts/MENONBE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,246). It ranks 1,246 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +259.8%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-03-09 (11.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.93x the average day of the 10 weeks before them — about the same — week by week 1.01x → 0.80x → 1.06x (mixed), while the price went +27.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (395,740 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 397,827 | 1.01x | +11.8% |
| 2026-12-11 | 5 | 317,194 | 0.80x | +2.0% |
| 2026-12-15 (in progress) | 2 | 418,802 | 1.06x | +11.5% |
| **The 3 weeks** | 12 | 367,726 | **0.93x** | **+27.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹384.75 | ₹389.90 | ₹101.50 | 1.3% | ₹321.02 | ₹259.68 | 445,561 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹183.00 | 2026-06-10 | ₹183.00 |
| 1st bottom | 2026-06-11 | ₹161.90 |
| middle of the W | 2026-06-17 | ₹182.01 |
| 2nd bottom -5.1% | 2026-06-29 | ₹153.62 |
| Pivot | 2026-06-17 | ₹182.01 |
| Breakout | 2026-07-16 | ₹190.17 |
| Last close | 2026-12-15 | ₹384.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 80.3% from ₹101.50 (2025-12-18) to ₹183.00 (2026-06-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.8%; the stock's usual weekly range 7.9%); ranges 10.3%, 14.0%, 14.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-03) traded 20.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 16.1% from the peak ₹183.00 (2026-06-10) to the low ₹153.62 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.1% against the Nifty 500's 1.1% over the same weeks: 14.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.2 months, 2026-06-10 to 2026-07-16 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹153.62 (2026-06-29) is -5.1% against the first ₹161.90 (2026-06-11) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹182.01 (2026-06-17) is 0.5% below the peak ₹183.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹182.01 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | -34.7% against the 50-day average on 2026-07-16 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹190.17, +4.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.1% down from the top, 0.6 months from the start (2026-06-10) to the second bottom (2026-06-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.0 weeks, 2026-06-10 to 2026-07-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-06-12, 2026-07-03), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 101 (first third = 100); +5.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-07-15) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-15: the stock +49.1%, the Nifty 500 -3.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +26.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-09 | Breakout on 2026-07-16 over the pivot ₹183.00 on volume -34.7% vs normal; last close ₹384.75, +110.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume |
| Double bottom | 2026-05-14 | Breakout on 2026-06-09 over the pivot ₹159.00 on volume +2064.3% vs normal; last close ₹384.75, +142.0% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-09 over the pivot ₹159.90 on volume +2064.3% vs normal; last close ₹384.75, +140.6% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-01-16 | Breakout on 2026-05-07 over the pivot ₹129.80 on volume +458.5% vs normal; last close ₹384.75, +196.4% from the pivot | no | second bottom, upper half |
| Cup with handle | 2026-01-16 | Breakout on 2026-03-11 over the pivot ₹124.95 on volume +101.6% vs normal; last close ₹384.75, +207.9% from the pivot | no | vs market, base length, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Flat base | 2026-02-10 | Breakout on 2026-03-11 over the pivot ₹124.95 on volume +101.6% vs normal; last close ₹384.75, +207.9% from the pivot | no | clear uptrend, flat length, rs recovery, rs outperform |
| Ascending base | 2025-01-21 | Breakout on 2026-03-11 over the pivot ₹124.70 on volume +101.6% vs normal; last close ₹384.75, +208.5% from the pivot | no | clear uptrend, prior uptrend, higher lows, market pullbacks, rs recovery, rs outperform |
| Double bottom | 2025-09-09 | Breakout on 2026-01-13 over the pivot ₹126.20 on volume +106.1% vs normal; last close ₹384.75, +204.9% from the pivot | no | vs market, second bottom, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
