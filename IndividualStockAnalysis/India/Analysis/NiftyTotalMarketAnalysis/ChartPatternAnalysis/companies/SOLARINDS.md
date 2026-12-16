# SOLARINDS — Solar Industries India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 63 sessions; pivot ₹20,880.00 is 3.9% above the last close ₹20,100.00.** Does not qualify — fails vs market, rs recovery.

![weekly chart with the general market](../charts/SOLARINDS.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +59.7%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-04-03 (20.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.75x the average day of the 10 weeks before them — about the same — week by week 0.93x → 0.63x → 0.59x (falling), while the price went +3.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (164,129 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 153,184 | 0.93x | +3.0% |
| 2026-12-11 | 5 | 103,682 | 0.63x | -0.1% |
| 2026-12-15 (in progress) | 2 | 97,482 | 0.59x | +0.4% |
| **The 3 weeks** | 12 | 123,274 | **0.75x** | **+3.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹20,100.00 | ₹22,700.00 | ₹11,646.00 | 11.5% | ₹19,345.80 | ₹19,174.17 | 138,251 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹22,700.00 | 2026-09-15 | ₹22,700.00 |
| 1st bottom | 2026-10-23 | ₹18,127.00 |
| middle of the W | 2026-11-03 | ₹20,880.00 |
| 2nd bottom -2.3% | 2026-11-06 | ₹17,711.00 |
| Pivot | 2026-11-03 | ₹20,880.00 |
| Last close | 2026-12-15 | ₹20,100.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 94.9% from ₹11,646.00 (2025-12-18) to ₹22,700.00 (2026-09-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 5.6%, 4.7%, 7.6%, 6.3%, 5.1%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 48.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-08) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 22.0% from the peak ₹22,700.00 (2026-09-15) to the low ₹17,711.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.0% against the Nifty 500's 6.6% over the same weeks: 3.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.0 months, 2026-09-15 to 2026-12-15 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹17,711.00 (2026-11-06) is -2.3% against the first ₹18,127.00 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹20,880.00 (2026-11-03) is 8.0% below the peak ₹22,700.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹20,880.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.0% down from the top, 1.7 months from the start (2026-09-15) to the second bottom (2026-11-06) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.6 weeks, 2026-09-15 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 94 (first third = 100); +2.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.3% over 10 weeks (2026-09-11 → 2026-11-20) and has improved for 4 weeks since; still 14.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +16.3%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-03 | Flat base forming for 30 sessions; pivot ₹20,880.00 is 3.9% above the last close ₹20,100.00 | no | flat depth, rs recovery |
| Double bottom | 2026-11-03 | Breakout on 2026-11-30 over the pivot ₹19,520.00 on volume +50.2% vs normal; last close ₹20,100.00, +3.0% from the pivot | no | vs market, base length, second bottom, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-08-13 | Breakout on 2026-08-27 over the pivot ₹20,422.00 on volume +33.8% vs normal; last close ₹20,100.00, -1.6% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-07-20 | Breakout on 2026-08-13 over the pivot ₹19,187.00 on volume +464.4% vs normal; last close ₹20,100.00, +4.8% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |
| Cup with handle | 2026-05-29 | Breakout on 2026-07-20 over the pivot ₹18,972.00 on volume +32.6% vs normal; last close ₹20,100.00, +5.9% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2026-05-29 | Breakout on 2026-07-20 over the pivot ₹18,972.00 on volume +32.6% vs normal; last close ₹20,100.00, +5.9% from the pivot | no | depth, vs market, base length, second bottom, upper half, above 10wk, breakout volume |
| Base on top of base | 2026-05-19 | Breakout on 2026-07-20 over the pivot ₹18,972.00 on volume +32.6% vs normal; last close ₹20,100.00, +5.9% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows, breakout volume |
| Cup with handle | 2026-03-06 | Breakout on 2026-05-08 over the pivot ₹15,995.00 on volume -26.5% vs normal; last close ₹20,100.00, +25.7% from the pivot | no | clear uptrend, vs market, base length, shakeout, no wedge, breakout volume, rs recovery |
| Saucer with handle | 2025-06-30 | Breakout on 2026-05-08 over the pivot ₹15,995.00 on volume -26.5% vs normal; last close ₹20,100.00, +25.7% from the pivot | no | saucer shallow, vs market, shakeout, no wedge, breakout volume, rs recovery |
| Base on top of base | 2026-01-28 | Breakout on 2026-03-04 over the pivot ₹14,130.00 on volume +309.9% vs normal; last close ₹20,100.00, +42.3% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows, rs recovery, rs outperform |
| Cup with handle | 2025-11-12 | Breakout on 2026-01-28 over the pivot ₹13,739.00 on volume +130.4% vs normal; last close ₹20,100.00, +46.3% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
