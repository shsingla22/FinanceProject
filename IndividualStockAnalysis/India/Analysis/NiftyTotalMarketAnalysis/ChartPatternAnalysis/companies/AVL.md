# AVL — Aditya Vision Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 60 sessions; pivot ₹625.00 is 28.2% above the last close ₹487.45.** Does not qualify — fails vs market, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/AVL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -3.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-11-06 (2.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.24x the average day of the 10 weeks before them — about the same — week by week 1.02x → 1.13x → 2.03x (rising), while the price went -8.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (159,963 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 163,631 | 1.02x | +1.2% |
| 2026-12-11 | 5 | 181,281 | 1.13x | -6.9% |
| 2026-12-15 (in progress) | 2 | 324,148 | 2.03x | -2.7% |
| **The 3 weeks** | 12 | 197,738 | **1.24x** | **-8.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹487.45 | ₹705.00 | ₹436.55 | 30.9% | ₹535.78 | ₹583.02 | 179,243 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹642.00 | 2026-09-18 | ₹642.00 |
| 1st bottom | 2026-10-01 | ₹560.90 |
| middle of the W | 2026-10-07 | ₹625.00 |
| 2nd bottom -5.5% | 2026-10-23 | ₹530.00 |
| Pivot | 2026-10-07 | ₹625.00 |
| Last close | 2026-12-15 | ₹487.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.9% under the year's high ₹705.00 (2026-06-25); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 47.1% from ₹436.55 (2026-03-16) to ₹642.00 (2026-09-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 10.7%, 7.4%, 4.4%, 8.8%, 9.9%, 5.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 29.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 17.4% from the peak ₹642.00 (2026-09-18) to the low ₹530.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.4% against the Nifty 500's 6.6% over the same weeks: 2.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.9 months, 2026-09-18 to 2026-12-15 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹530.00 (2026-10-23) is -5.5% against the first ₹560.90 (2026-10-01) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹625.00 (2026-10-07) is 2.6% below the peak ₹642.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹625.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.4% down from the top, 1.1 months from the start (2026-09-18) to the second bottom (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.0 weeks, 2026-09-18 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 89 then 80 (first third = 100); -27.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 29.5% over 25 weeks (2026-06-25 → 2026-12-15) and has improved for 0 weeks since; still 29.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -14.1%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 22 sessions; pivot ₹578.80 is 18.7% above the last close ₹487.45 | no | clear uptrend, flat length, flat depth, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-06-25 | Second base forming for 119 sessions; pivot ₹705.00 is 44.6% above the last close ₹487.45 | no | clear uptrend, short advance, on top, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-05-05 | Breakout on 2026-06-16 over the pivot ₹570.85 on volume +167.1% vs normal; last close ₹487.45, -14.6% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-05-11 | Breakout on 2026-06-15 over the pivot ₹562.40 on volume +107.4% vs normal; last close ₹487.45, -13.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, rs in base |
| Double bottom | 2026-05-11 | Breakout on 2026-06-15 over the pivot ₹562.40 on volume +107.4% vs normal; last close ₹487.45, -13.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk, rs in base |
| Flat base | 2026-02-12 | Breakout on 2026-04-28 over the pivot ₹534.85 on volume +45.1% vs normal; last close ₹487.45, -8.9% from the pivot | no | clear uptrend, flat depth, rs outperform |
| Cup with handle | 2026-02-12 | Breakout on 2026-04-13 over the pivot ₹493.00 on volume +41.4% vs normal; last close ₹487.45, -1.1% from the pivot | no | clear uptrend, base length, upper half, above 10wk, no wedge, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
