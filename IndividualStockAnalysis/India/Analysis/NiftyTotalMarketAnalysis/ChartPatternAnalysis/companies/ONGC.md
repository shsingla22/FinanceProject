# ONGC — Oil & Natural Gas Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 100 sessions; pivot ₹236.78 is 8.6% above the last close ₹218.00 (another base of the same kind, from 2026-09-11, forming too).** Does not qualify — fails clear uptrend, prior uptrend, second bottom, upper half, above 10wk, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ONGC.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -9.1%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-07-19 (31.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.96x the average day of the 10 weeks before them — about the same — week by week 1.04x → 1.03x → 0.60x (falling), while the price went -2.8%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (12,211,202 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 12,666,976 | 1.04x | -1.0% |
| 2026-12-11 | 5 | 12,555,329 | 1.03x | -1.3% |
| 2026-12-15 (in progress) | 2 | 7,282,486 | 0.60x | -0.6% |
| **The 3 weeks** | 12 | 11,723,042 | **0.96x** | **-2.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹218.00 | ₹307.50 | ₹217.95 | 29.1% | ₹224.19 | ₹234.74 | 12,455,256 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹254.20 | 2026-07-23 | ₹254.20 |
| 1st bottom | 2026-08-26 | ₹230.79 |
| middle of the W | 2026-09-11 | ₹243.16 |
| 2nd bottom -5.3% | 2026-10-08 | ₹218.53 |
| Pivot | 2026-11-09 | ₹236.78 |
| Last close | 2026-12-15 | ₹218.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.3% under the year's high ₹307.50 (2026-04-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.7% from ₹227.65 (2026-06-30) to ₹254.20 (2026-07-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 2.3%; the stock's usual weekly range 3.8%); ranges 5.7%, 2.3%, 2.4%, 2.5%, 3.8%, 1.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 63.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-11-13) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.0% from the peak ₹254.20 (2026-07-23) to the low ₹218.53 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.0% against the Nifty 500's 9.2% over the same weeks: 1.5x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.8 months, 2026-07-23 to 2026-12-15 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹218.53 (2026-10-08) is -5.3% against the first ₹230.79 (2026-08-26) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹243.16 (2026-09-11) is 4.3% below the peak ₹254.20 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹236.78 (2026-11-09) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 25 sessions (5.0 weeks) from 2026-11-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹217.95 on 2026-12-11, 2.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 83.0% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹217.95 against the base's midpoint ₹236.37 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹217.95 against the 10-week average ₹224.52 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.0% from the pivot ₹236.78 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.0% down from the top, 2.5 months from the start (2026-07-23) to the second bottom (2026-10-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.0 weeks, 2026-07-23 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 92 (first third = 100); -17.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.3% over 37 weeks (2026-04-02 → 2026-12-15) and has improved for 0 weeks since; still 34.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -10.5%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-23 | Flat base forming for 100 sessions; pivot ₹254.20 is 16.6% above the last close ₹218.00 | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Cup with handle | 2026-03-02 | Breakout on 2026-04-28 over the pivot ₹293.00 on volume +117.0% vs normal; last close ₹218.00, -25.6% from the pivot — since fallen below the base's last low | no | depth, rounded, base length, upper half, above 10wk |
| Base on top of base | 2026-01-29 | Breakout on 2026-04-28 over the pivot ₹293.00 on volume +117.0% vs normal; last close ₹218.00, -25.6% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | prior uptrend |
| Base on top of base | 2025-10-24 | Breakout on 2026-01-28 over the pivot ₹258.50 on volume +745.7% vs normal; last close ₹218.00, -15.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rs recovery |
| Cup with handle | 2025-11-03 | Breakout on 2026-01-14 over the pivot ₹246.80 on volume +294.0% vs normal; last close ₹218.00, -11.7% from the pivot — since fallen below the base's last low | no | prior uptrend, depth, vs market, base length, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2025-11-03 | Breakout on 2026-01-14 over the pivot ₹246.80 on volume +294.0% vs normal; last close ₹218.00, -11.7% from the pivot | no | prior uptrend, depth, vs market, base length, second bottom, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
