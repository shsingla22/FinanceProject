# BLUESTARCO — Blue Star Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 203 sessions; pivot ₹1,849.80 is 6.4% above the last close ₹1,738.00.** Does not qualify — fails clear uptrend, base length, second bottom, shakeout, upper half, rs recovery.

![weekly chart with the general market](../charts/BLUESTARCO.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -0.0%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-06-15 (26.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.64x the average day of the 10 weeks before them — lighter — week by week 0.97x → 0.36x → 0.54x (mixed), while the price went +0.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (586,731 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 568,266 | 0.97x | +1.6% |
| 2026-12-11 | 5 | 213,894 | 0.36x | -0.5% |
| 2026-12-15 (in progress) | 2 | 314,823 | 0.54x | -1.0% |
| **The 3 weeks** | 12 | 378,370 | **0.64x** | **+0.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,738.00 | ₹2,029.60 | ₹1,432.30 | 14.4% | ₹1,663.07 | ₹1,604.25 | 509,649 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹2,029.60 | 2026-02-18 | ₹2,029.60 |
| 1st bottom | 2026-04-02 | ₹1,450.00 |
| middle of the W | 2026-04-28 | ₹1,928.90 |
| 2nd bottom +1.5% | 2026-08-12 | ₹1,471.30 |
| Pivot | 2026-11-25 | ₹1,849.80 |
| Last close | 2026-12-15 | ₹1,738.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.6% under the year's high ₹2,269.80 (2025-03-25) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 33.4% from ₹1,521.00 (2025-05-30) to ₹2,029.60 (2026-02-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 5.5%, 14.8%, 7.8%, 4.9%, 4.5%, 3.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 38.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-10, 2026-09-11, 2026-11-20); 2 such down week(s) (2026-04-02, 2026-08-07) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 28.6% from the peak ₹2,029.60 (2026-02-18) to the low ₹1,450.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.6% against the Nifty 500's 13.2% over the same weeks: 2.2x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 9.9 months, 2026-02-18 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,471.30 (2026-08-12) is +1.5% against the first ₹1,450.00 (2026-04-02) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,928.90 (2026-04-28) is 5.0% below the peak ₹2,029.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹1,849.80 (2026-11-25) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,715.20 on 2026-11-27, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 32.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,715.20 against the base's midpoint ₹1,739.80 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,715.20 against the 10-week average ₹1,597.33 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.3% from the pivot ₹1,849.80 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 28.6% down from the top, 5.7 months from the start (2026-02-18) to the second bottom (2026-08-12) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 40.6 weeks, 2026-02-18 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-08-07); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-04-02, 2026-05-22), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 87 then 90 (first third = 100); -14.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.4% over 25 weeks (2026-03-06 → 2026-08-28) and has improved for 16 weeks since; still 17.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +7.9%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-25 | Second base forming for 15 sessions; pivot ₹1,849.80 is 6.4% above the last close ₹1,738.00 (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation, rs in base, rs recovery |
| Double bottom | 2026-04-28 | Breakout on 2026-11-19 over the pivot ₹1,763.20 on volume +460.8% vs normal; last close ₹1,738.00, -1.4% from the pivot | no | clear uptrend, vs market, base length, rs recovery, rs outperform |
| Flat base | 2026-07-15 | Breakout on 2026-11-19 over the pivot ₹1,763.20 on volume +460.8% vs normal; last close ₹1,738.00, -1.4% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Base on top of base | 2026-10-29 | Breakout on 2026-11-19 over the pivot ₹1,673.00 on volume +460.8% vs normal; last close ₹1,738.00, +3.9% from the pivot (the same base also meets the ascending base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-07-15 | Breakout on 2026-10-29 over the pivot ₹1,624.00 on volume +21.6% vs normal; last close ₹1,738.00, +7.0% from the pivot | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, breakout volume, rs recovery, rs outperform |
| Flat base | 2026-06-22 | Breakout on 2026-07-14 over the pivot ₹1,722.30 on volume +72.1% vs normal; last close ₹1,738.00, +0.9% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |
| Double bottom | 2025-10-24 | Breakout on 2026-02-04 over the pivot ₹1,862.00 on volume +162.7% vs normal; last close ₹1,738.00, -6.7% from the pivot (another base of the same kind, from 2025-09-04, broke out the same day) | no | clear uptrend, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
