# PAYTM — One 97 Communications Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 22 sessions; pivot ₹1,849.60 is 12.2% above the last close ₹1,649.00.** Does not qualify — fails vs market, base length, consolidation, rs in base, rs recovery.

![weekly chart with the general market](../charts/PAYTM.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +25.2%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-11-18 (5.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.02x the average day of the 10 weeks before them — about the same — week by week 1.13x → 0.86x → 1.15x (mixed), while the price went -5.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (4,197,108 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 4,744,992 | 1.13x | +0.2% |
| 2026-12-11 | 5 | 3,619,061 | 0.86x | -2.3% |
| 2026-12-15 (in progress) | 2 | 4,835,203 | 1.15x | -3.3% |
| **The 3 weeks** | 12 | 4,290,889 | **1.02x** | **-5.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,649.00 | ₹1,960.00 | ₹930.60 | 15.9% | ₹1,726.57 | ₹1,529.54 | 4,360,253 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,960.00 | 2026-11-13 | ₹1,960.00 |
| 1st bottom | 2026-11-19 | ₹1,664.30 |
| middle of the W | 2026-12-01 | ₹1,849.60 |
| 2nd bottom -2.4% | 2026-12-15 | ₹1,625.00 |
| Pivot | 2026-12-01 | ₹1,849.60 |
| Last close | 2026-12-15 | ₹1,649.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 110.6% from ₹930.60 (2026-03-30) to ₹1,960.00 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 4.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 47.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 17.1% from the peak ₹1,960.00 (2026-11-13) to the low ₹1,625.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.1% against the Nifty 500's 1.4% over the same weeks: 12.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-13 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,625.00 (2026-12-15) is -2.4% against the first ₹1,664.30 (2026-11-19) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,849.60 (2026-12-01) is 5.6% below the peak ₹1,960.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,849.60 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.1% down from the top, 1.1 months from the start (2026-11-13) to the second bottom (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-11-13 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-20); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 90 (first third = 100); -16.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.6% over 5 weeks (2026-11-13 → 2026-12-15) and has improved for 0 weeks since; still 16.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +47.0%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-13 | Second base forming for 22 sessions; pivot ₹1,960.00 is 18.9% above the last close ₹1,649.00 (the same base also meets the flat base rules) | no | market new lows, consolidation, rs in base, rs recovery |
| Flat base | 2026-09-16 | Breakout on 2026-11-12 over the pivot ₹1,855.50 on volume +134.4% vs normal; last close ₹1,649.00, -11.1% from the pivot | no | flat depth |
| Double bottom | 2026-09-16 | Breakout on 2026-11-05 over the pivot ₹1,736.70 on volume -18.1% vs normal; last close ₹1,649.00, -5.0% from the pivot | no | vs market, base length, second bottom, breakout volume, consolidation, rs in base |
| Base on top of base | 2026-07-13 | Breakout on 2026-08-03 over the pivot ₹1,407.00 on volume +156.9% vs normal; last close ₹1,649.00, +17.2% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Double bottom | 2025-12-02 | Breakout on 2026-07-09 over the pivot ₹1,250.00 on volume -24.8% vs normal; last close ₹1,649.00, +31.9% from the pivot | no | vs market, base length, second bottom, breakout volume, three bottoms, rs recovery, rs outperform |
| Flat base | 2026-05-08 | Breakout on 2026-07-07 over the pivot ₹1,231.90 on volume +18.3% vs normal; last close ₹1,649.00, +33.9% from the pivot | no | clear uptrend, flat depth, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
