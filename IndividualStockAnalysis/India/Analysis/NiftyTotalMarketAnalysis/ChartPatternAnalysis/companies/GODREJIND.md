# GODREJIND — Godrej Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 17 sessions; pivot ₹1,102.20 is 7.5% above the last close ₹1,025.30.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GODREJIND.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -1.9%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-02-25 (23.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.36x the average day of the 10 weeks before them — lighter — week by week 0.36x → 0.45x → 0.16x (mixed), while the price went -6.0%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (429,937 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 155,113 | 0.36x | -3.9% |
| 2026-12-04 | 5 | 191,787 | 0.45x | -0.8% |
| 2026-12-08 (in progress) | 2 | 67,734 | 0.16x | -1.4% |
| **The 3 weeks** | 11 | 155,896 | **0.36x** | **-6.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,025.30 | ₹1,443.00 | ₹744.20 | 28.9% | ₹1,015.05 | ₹1,127.80 | 421,359 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,177.80 | 2026-11-13 | ₹1,177.80 |
| 1st bottom | 2026-11-23 | ₹1,067.55 |
| middle of the W | 2026-12-01 | ₹1,102.20 |
| 2nd bottom -4.5% | 2026-12-08 | ₹1,020.00 |
| Pivot | 2026-12-01 | ₹1,102.20 |
| Last close | 2026-12-08 | ₹1,025.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.4% under the year's high ₹1,443.00 (2026-07-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.3% from ₹744.20 (2026-03-30) to ₹1,177.80 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 4.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.4% from the peak ₹1,177.80 (2026-11-13) to the low ₹1,020.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.4% against the Nifty 500's 1.4% over the same weeks: 9.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.8 months, 2026-11-13 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,020.00 (2026-12-08) is -4.5% against the first ₹1,067.55 (2026-11-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,102.20 (2026-12-01) is 6.4% below the peak ₹1,177.80 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,102.20 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.4% down from the top, 0.8 months from the start (2026-11-13) to the second bottom (2026-12-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-13 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 91 (first third = 100); -10.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.0% over 17 weeks (2026-07-10 → 2026-11-08) and has improved for 5 weeks since; still 30.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -0.8%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-13 | Second base forming for 17 sessions; pivot ₹1,177.80 is 14.9% above the last close ₹1,025.30 (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-10-15 | Breakout on 2026-11-13 over the pivot ₹1,105.90 on volume +3193.2% vs normal; last close ₹1,025.30, -7.3% from the pivot | no | clear uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-05-08 | Breakout on 2026-07-10 over the pivot ₹1,220.00 on volume +573.2% vs normal; last close ₹1,025.30, -16.0% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs recovery |
| Base on top of base | 2026-05-07 | Breakout on 2026-07-10 over the pivot ₹1,260.65 on volume +573.2% vs normal; last close ₹1,025.30, -18.7% from the pivot | no | clear uptrend, market new lows, rs recovery |
| Ascending base | 2026-04-01 | Breakout on 2026-07-10 over the pivot ₹1,226.85 on volume +573.2% vs normal; last close ₹1,025.30, -16.4% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs recovery |
| Cup with handle | 2026-02-19 | Breakout on 2026-05-07 over the pivot ₹1,043.40 on volume +731.3% vs normal; last close ₹1,025.30, -1.7% from the pivot | no | clear uptrend, base length, shakeout, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
