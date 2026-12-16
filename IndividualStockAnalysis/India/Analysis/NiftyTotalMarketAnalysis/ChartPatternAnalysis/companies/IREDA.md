# IREDA — Indian Renewable Energy Development Agency Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 234 sessions; pivot ₹142.85 is 20.2% above the last close ₹118.87.** Does not qualify — fails clear uptrend, prior uptrend, base length, three bottoms, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/IREDA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -11.6%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-11-29 (3.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.48x the average day of the 10 weeks before them — lighter — week by week 0.66x → 0.30x → 0.48x (mixed), while the price went -5.4%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (11,388,460 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 7,544,766 | 0.66x | -0.8% |
| 2026-12-11 | 5 | 3,463,421 | 0.30x | -5.2% |
| 2026-12-15 (in progress) | 2 | 5,474,414 | 0.48x | +0.7% |
| **The 3 weeks** | 12 | 5,499,147 | **0.48x** | **-5.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹118.87 | ₹149.48 | ₹98.78 | 20.5% | ₹115.69 | ₹118.11 | 10,747,038 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹149.48 | 2026-01-05 | ₹149.48 |
| 1st bottom | 2026-03-30 | ₹108.65 |
| middle of the W | 2026-04-22 | ₹142.85 |
| 2nd bottom -1.2% | 2026-09-16 | ₹107.40 |
| Pivot | 2026-04-22 | ₹142.85 |
| Last close | 2026-12-15 | ₹118.87 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 36.2% under the year's high ₹234.29 (2025-01-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.8% from ₹129.11 (2025-12-09) to ₹149.48 (2026-01-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 11.5%, 14.5%, 7.4%, 7.4%, 5.7%, 5.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 26.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-11-20); 1 such down week(s) (2026-10-01) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 28.2% from the peak ₹149.48 (2026-01-05) to the low ₹107.40 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.2% against the Nifty 500's 14.7% over the same weeks: 1.9x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.3 months, 2026-01-05 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹107.40 (2026-09-16) is -1.2% against the first ₹108.65 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹142.85 (2026-04-22) is 4.4% below the peak ₹149.48 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹142.85 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 28.2% down from the top, 8.3 months from the start (2026-01-05) to the second bottom (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 46.8 weeks, 2026-01-05 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-01-16); 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 4 bottom(s) in the lowest quarter of the base (weeks to 2026-03-06, 2026-06-12, 2026-07-24, 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ❌ **fail** |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 89 (first third = 100); -15.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.3% over 43 weeks (2026-01-02 → 2026-10-30) and has improved for 7 weeks since; still 19.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -4.8%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-19 | Right side of the W forming for 18 sessions; pivot ₹130.00 is 9.4% above the last close ₹118.87 | no | clear uptrend, depth, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-11-19 | Second base forming for 18 sessions; pivot ₹133.60 is 12.4% above the last close ₹118.87 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, short advance, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-06-22 | Breakout on 2026-11-19 over the pivot ₹123.99 on volume +1603.6% vs normal; last close ₹118.87, -4.1% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, upper half, rs in base, rs recovery, rs outperform |
| Flat base | 2026-08-25 | Breakout on 2026-11-19 over the pivot ₹123.99 on volume +1603.6% vs normal; last close ₹118.87, -4.1% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Double bottom | 2026-09-28 | Breakout on 2026-11-05 over the pivot ₹110.10 on volume +48.5% vs normal; last close ₹118.87, +8.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
