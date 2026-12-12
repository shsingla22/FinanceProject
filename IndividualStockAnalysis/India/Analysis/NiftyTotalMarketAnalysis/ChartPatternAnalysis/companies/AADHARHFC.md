# AADHARHFC — Aadhar Housing Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 33 sessions; pivot ₹433.60 is 2.6% above the last close ₹422.60.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, base length, shakeout, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/AADHARHFC.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -12.9%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-05-15 (2.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.86x the average day of the 10 weeks before them — about the same — week by week 0.99x → 0.91x → 0.47x (falling), while the price went +1.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (373,173 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 368,501 | 0.99x | +1.4% |
| 2026-12-04 | 5 | 341,314 | 0.91x | -0.4% |
| 2026-12-08 (in progress) | 2 | 174,896 | 0.47x | +0.4% |
| **The 3 weeks** | 11 | 320,942 | **0.86x** | **+1.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹422.60 | ₹563.00 | ₹409.00 | 24.9% | ₹430.23 | ₹468.75 | 335,685 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹462.85 | 2026-10-22 | ₹462.85 |
| 1st bottom | 2026-11-02 | ₹416.05 |
| middle of the W | 2026-11-05 | ₹448.80 |
| 2nd bottom -1.7% | 2026-11-23 | ₹409.00 |
| Pivot | 2026-11-25 | ₹433.60 |
| Last close | 2026-12-08 | ₹422.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.8% under the year's high ₹563.00 (2026-07-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 8.3% from ₹427.30 (2026-09-29) to ₹462.85 (2026-10-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 5.8%, 3.5%, 3.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 69.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 11.6% from the peak ₹462.85 (2026-10-22) to the low ₹409.00 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.6% against the Nifty 500's 1.4% over the same weeks: 8.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.5 months, 2026-10-22 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹409.00 (2026-11-23) is -1.7% against the first ₹416.05 (2026-11-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹448.80 (2026-11-05) is 3.0% below the peak ₹462.85 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹433.60 (2026-11-25) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹413.30 on 2026-12-07, 0.2% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 42.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹413.30 against the base's midpoint ₹435.93 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹413.30 against the 10-week average ₹429.73 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 4.7% from the pivot ₹433.60 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.6% down from the top, 1.1 months from the start (2026-10-22) to the second bottom (2026-11-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.6 weeks, 2026-10-22 to 2026-12-08 — a square box (4–7 weeks, 11.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-20); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30, 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 90 (first third = 100); -15.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.4% over 20 weeks (2026-07-03 → 2026-11-20) and has improved for 3 weeks since; still 27.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -8.2%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-22 | Flat base forming for 33 sessions; pivot ₹462.85 is 9.5% above the last close ₹422.60 | no | clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-05-05 | Breakout on 2026-07-03 over the pivot ₹542.00 on volume +169.3% vs normal; last close ₹422.60, -22.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | on top, market new lows |
| Double bottom | 2026-05-05 | Breakout on 2026-06-15 over the pivot ₹486.40 on volume +74.2% vs normal; last close ₹422.60, -13.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, rs in base |
| Saucer with handle | 2025-09-24 | Breakout on 2026-05-05 over the pivot ₹506.70 on volume +121.6% vs normal; last close ₹422.60, -16.6% from the pivot — since fallen below the base's last low | no | rounded, vs market, shakeout, upper half, no wedge |
| Double bottom | 2026-01-06 | Breakout on 2026-05-05 over the pivot ₹506.70 on volume +121.6% vs normal; last close ₹422.60, -16.6% from the pivot — since fallen below the base's last low | no | vs market, second bottom, shakeout, no wedge |
| Base on top of base | 2026-04-17 | Breakout on 2026-05-05 over the pivot ₹506.70 on volume +121.6% vs normal; last close ₹422.60, -16.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |
| Double bottom | 2026-03-09 | Breakout on 2026-04-16 over the pivot ₹482.45 on volume -18.2% vs normal; last close ₹422.60, -12.4% from the pivot | no | base length, breakout volume, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
