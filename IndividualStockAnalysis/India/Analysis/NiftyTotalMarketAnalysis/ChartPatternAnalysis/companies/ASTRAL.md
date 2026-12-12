# ASTRAL — Astral Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 133 sessions; pivot ₹1,600.00 is 28.8% above the last close ₹1,242.30.** Does not qualify — fails prior uptrend, vs market, base length, heavy selling, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ASTRAL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -12.5%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-03-20 (19.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.95x the average day of the 10 weeks before them — about the same — week by week 1.11x → 0.95x → 0.63x (falling), while the price went -0.8%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (555,627 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 614,046 | 1.11x | +0.8% |
| 2026-12-04 | 5 | 527,877 | 0.95x | -2.9% |
| 2026-12-08 (in progress) | 2 | 351,434 | 0.63x | +1.3% |
| **The 3 weeks** | 11 | 527,131 | **0.95x** | **-0.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,242.30 | ₹1,768.70 | ₹1,215.50 | 29.8% | ₹1,303.35 | ₹1,411.97 | 547,492 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,614.80 | 2026-05-29 | ₹1,614.80 |
| 1st bottom | 2026-07-09 | ₹1,311.60 |
| middle of the W | 2026-08-13 | ₹1,600.00 |
| 2nd bottom +0.3% | 2026-10-01 | ₹1,316.10 |
| Pivot | 2026-08-13 | ₹1,600.00 |
| Last close | 2026-12-08 | ₹1,242.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.7% under the year's high ₹1,768.70 (2026-03-11); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.8% from ₹1,263.70 (2025-08-12) to ₹1,614.80 (2026-05-29) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 17.7%, 4.0%, 3.2%, 4.9%, 4.7%, 2.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-10) traded 70.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14); 2 such down week(s) (2026-09-04, 2026-11-08) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.8% from the peak ₹1,614.80 (2026-05-29) to the low ₹1,311.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.8% against the Nifty 500's 2.4% over the same weeks: 7.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 6.3 months, 2026-05-29 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,316.10 (2026-10-01) is +0.3% against the first ₹1,311.60 (2026-07-09) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,600.00 (2026-08-13) is 0.9% below the peak ₹1,614.80 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,600.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.8% down from the top, 4.1 months from the start (2026-05-29) to the second bottom (2026-10-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 26.6 weeks, 2026-05-29 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-07-03, 2026-09-04); 1 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-03), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 88 (first third = 100); -26.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 33.9% over 36 weeks (2026-03-27 → 2026-12-04) and has improved for 1 weeks since; still 33.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -17.8%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -16.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-29 | Breakout on 2026-08-13 over the pivot ₹1,504.40 on volume +1939.7% vs normal; last close ₹1,242.30, -17.4% from the pivot — since fallen below the base's last low | no | prior uptrend, vs market, rounded, base length, upper half, above 10wk, rs recovery, rs outperform |
| Base on top of base | 2025-11-12 | Breakout on 2026-02-16 over the pivot ₹1,615.50 on volume +135.0% vs normal; last close ₹1,242.30, -23.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Base on top of base | 2026-01-05 | Breakout on 2026-02-10 over the pivot ₹1,522.90 on volume +84.9% vs normal; last close ₹1,242.30, -18.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend |
| Double bottom | 2025-11-13 | Breakout on 2026-01-05 over the pivot ₹1,471.60 on volume +4.4% vs normal; last close ₹1,242.30, -15.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, breakout volume, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
