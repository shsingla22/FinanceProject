# CHENNPETRO — Chennai Petroleum Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-10-07 over the pivot ₹1,502.30 on volume +834.8% vs normal; last close ₹1,143.40, -23.9% from the pivot.** Does not qualify — fails vs market, base length, second bottom, consolidation.

**§11:** -23.9% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/CHENNPETRO.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +24.4%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-06-07 (26.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.37x the average day of the 10 weeks before them — lighter — week by week 0.37x → 0.36x → 0.40x (mixed), while the price went -15.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,363,346 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 866,737 | 0.37x | -5.2% |
| 2026-12-11 | 5 | 855,715 | 0.36x | -8.4% |
| 2026-12-15 (in progress) | 2 | 936,340 | 0.40x | -2.7% |
| **The 3 weeks** | 12 | 873,745 | **0.37x** | **-15.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,143.40 | ₹1,677.50 | ₹765.50 | 31.8% | ₹1,365.77 | ₹1,306.72 | 2,121,492 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,677.50 | 2026-09-11 | ₹1,677.50 |
| 1st bottom | 2026-09-18 | ₹1,390.10 |
| middle of the W | 2026-09-30 | ₹1,502.30 |
| 2nd bottom -4.7% | 2026-10-05 | ₹1,325.10 |
| Pivot | 2026-09-30 | ₹1,502.30 |
| Breakout | 2026-10-07 | ₹1,612.30 |
| Last close | 2026-12-15 | ₹1,143.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 144.9% from ₹685.10 (2025-09-05) to ₹1,677.50 (2026-09-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 5.7%; the stock's usual weekly range 9.5%); ranges 20.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 39.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-09); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 21.0% from the peak ₹1,677.50 (2026-09-11) to the low ₹1,325.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.0% against the Nifty 500's 4.7% over the same weeks: 4.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.9 months, 2026-09-11 to 2026-10-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,325.10 (2026-10-05) is -4.7% against the first ₹1,390.10 (2026-09-18) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,502.30 (2026-09-30) is 10.4% below the peak ₹1,677.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,502.30 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +834.8% against the 50-day average on 2026-10-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,612.30, +7.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.0% down from the top, 0.8 months from the start (2026-09-11) to the second bottom (2026-10-05) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-09-11 to 2026-10-06 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 97 (first third = 100); -8.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 8.0% under its 52-week high (2026-09-11) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-06: the stock +36.2%, the Nifty 500 +6.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +11.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-08-04 | Breakout on 2026-09-09 over the pivot ₹1,489.70 on volume +294.6% vs normal; last close ₹1,143.40, -23.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | three pullbacks, market pullbacks |
| Base on top of base | 2026-07-22 | Breakout on 2026-08-11 over the pivot ₹1,354.00 on volume +995.0% vs normal; last close ₹1,143.40, -15.6% from the pivot — since fallen below the base's last low (the same base also meets the ascending base rules) | no | second length, market new lows, consolidation |
| Base on top of base | 2026-06-09 | Breakout on 2026-07-22 over the pivot ₹1,279.70 on volume +155.8% vs normal; last close ₹1,143.40, -10.7% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-06-10 | Breakout on 2026-07-10 over the pivot ₹1,172.90 on volume +57.3% vs normal; last close ₹1,143.40, -2.5% from the pivot | no | vs market, base length |
| Base on top of base | 2026-04-29 | Breakout on 2026-06-03 over the pivot ₹1,159.70 on volume +43.7% vs normal; last close ₹1,143.40, -1.4% from the pivot (the same base also meets the flat base rules) | no | market new lows, consolidation |
| Base on top of base | 2026-03-17 | Breakout on 2026-04-29 over the pivot ₹1,103.00 on volume +175.9% vs normal; last close ₹1,143.40, +3.7% from the pivot (the same base also meets the flat base rules) | no | on top |
| Double bottom | 2026-03-23 | Breakout on 2026-04-17 over the pivot ₹1,036.00 on volume +57.3% vs normal; last close ₹1,143.40, +10.4% from the pivot | no | vs market, base length, consolidation, rs in base |
| Cup with handle | 2025-11-20 | Breakout on 2026-03-17 over the pivot ₹1,053.50 on volume +493.9% vs normal; last close ₹1,143.40, +8.5% from the pivot | no | vs market, upper half, above 10wk, handle drop |
| Base on top of base | 2026-02-09 | Breakout on 2026-02-27 over the pivot ₹938.00 on volume +282.2% vs normal; last close ₹1,143.40, +21.9% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs recovery |
| Flat base | 2026-01-16 | Breakout on 2026-02-09 over the pivot ₹918.00 on volume -25.7% vs normal; last close ₹1,143.40, +24.6% from the pivot | no | clear uptrend, flat length, breakout volume, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
