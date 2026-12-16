# PATANJALI — Patanjali Foods Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 203 sessions; pivot ₹435.20 is 32.1% above the last close ₹329.50.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, middle, wide loose, heavy selling, rs recovery, rs outperform.

![weekly chart with the general market](../charts/PATANJALI.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -38.9%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-01-24 (6.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.77x the average day of the 10 weeks before them — heavier — week by week 0.63x → 1.16x → 6.15x (rising), while the price went -17.7%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (4,979,211 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 3,160,757 | 0.63x | -1.8% |
| 2026-12-11 | 5 | 5,769,857 | 1.16x | -15.1% |
| 2026-12-15 (in progress) | 2 | 30,637,260 | 6.15x | -1.2% |
| **The 3 weeks** | 12 | 8,827,299 | **1.77x** | **-17.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹329.50 | ₹582.35 | ₹318.60 | 43.4% | ₹378.05 | ₹378.46 | 5,507,419 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹540.30 | 2026-02-18 | ₹540.30 |
| 1st bottom | 2026-07-15 | ₹328.20 |
| middle of the W | 2026-11-12 | ₹435.20 |
| 2nd bottom -2.9% | 2026-12-15 | ₹318.60 |
| Pivot | 2026-11-12 | ₹435.20 |
| Last close | 2026-12-15 | ₹329.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.4% under the year's high ₹670.33 (2025-04-16) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 12.6% from ₹480.00 (2026-02-02) to ₹540.30 (2026-02-18) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 13.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 39.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-15) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 41.0% from the peak ₹540.30 (2026-02-18) to the low ₹318.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 41.0% against the Nifty 500's 13.2% over the same weeks: 3.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 9.9 months, 2026-02-18 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹318.60 (2026-12-15) is -2.9% against the first ₹328.20 (2026-07-15) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹435.20 (2026-11-12) is 19.5% below the peak ₹540.30 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹435.20 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 41.0% down from the top, 9.9 months from the start (2026-02-18) to the second bottom (2026-12-15) — too deep and too long | ❌ **fail** |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 40.6 weeks, 2026-02-18 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 3 down week(s) on 2x+ the 10-week average volume (2026-06-05, 2026-07-17, 2026-12-15); 1 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-17), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 76 then 77 (first third = 100); -40.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 42.0% over 49 weeks (2026-01-09 → 2026-12-15) and has improved for 0 weeks since; still 42.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -22.6%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -23.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-22 | Breakout on 2026-11-09 over the pivot ₹420.30 on volume -5.7% vs normal; last close ₹329.50, -21.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-05-19 | Breakout on 2026-11-08 over the pivot ₹412.90 on volume -78.3% vs normal; last close ₹329.50, -20.2% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, breakout volume, heavy selling, rs recovery, rs outperform |
| Flat base | 2026-08-04 | Breakout on 2026-09-21 over the pivot ₹367.40 on volume +288.3% vs normal; last close ₹329.50, -10.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Cup with handle | 2026-01-07 | Breakout on 2026-02-18 over the pivot ₹536.65 on volume -29.3% vs normal; last close ₹329.50, -38.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
