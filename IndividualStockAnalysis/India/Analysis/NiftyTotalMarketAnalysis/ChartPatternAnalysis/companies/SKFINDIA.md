# SKFINDIA — SKF India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 194 sessions; pivot ₹1,716.90 is 22.0% above the last close ₹1,407.60.** Does not qualify — fails clear uptrend, prior uptrend, base length, second bottom, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SKFINDIA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -27.8%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1999-01-27 (27.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.56x the average day of the 10 weeks before them — lighter — week by week 0.44x → 0.65x → 0.55x (mixed), while the price went -2.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (46,670 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 20,395 | 0.44x | -0.2% |
| 2026-12-04 | 5 | 30,499 | 0.65x | -1.7% |
| 2026-12-08 (in progress) | 2 | 25,814 | 0.55x | -0.8% |
| **The 3 weeks** | 11 | 25,973 | **0.56x** | **-2.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,407.60 | ₹2,007.10 | ₹1,375.00 | 29.9% | ₹1,427.58 | ₹1,521.73 | 36,188 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,914.00 | 2026-02-24 | ₹1,914.00 |
| 1st bottom | 2026-03-30 | ₹1,404.00 |
| middle of the W | 2026-05-08 | ₹1,777.10 |
| 2nd bottom +1.5% | 2026-07-22 | ₹1,425.50 |
| Pivot | 2026-08-13 | ₹1,716.90 |
| Last close | 2026-12-08 | ₹1,407.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.9% under the year's high ₹2,329.98 (2025-10-14) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.7% from ₹1,626.03 (2025-03-03) to ₹1,914.00 (2026-02-24) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 2.8%; the stock's usual weekly range 4.6%); ranges 7.6%, 4.1%, 2.5%, 2.9%, 3.5%, 2.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 43.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-08-14, 2026-08-21, 2026-11-08); 3 such down week(s) (2026-07-03, 2026-07-10, 2026-07-17) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.6% from the peak ₹1,914.00 (2026-02-24) to the low ₹1,404.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.6% against the Nifty 500's 12.5% over the same weeks: 2.1x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 9.4 months, 2026-02-24 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,425.50 (2026-07-22) is +1.5% against the first ₹1,404.00 (2026-03-30) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,777.10 (2026-05-08) is 7.2% below the peak ₹1,914.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹1,716.90 (2026-08-13) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 80 sessions (16.0 weeks) from 2026-08-13 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹1,375.00 on 2026-10-23, 11.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 37.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,375.00 against the base's midpoint ₹1,659.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,375.00 against the 10-week average ₹1,504.46 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 19.9% from the pivot ₹1,716.90 (a big base: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 26.6% down from the top, 4.9 months from the start (2026-02-24) to the second bottom (2026-07-22) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 38.8 weeks, 2026-02-24 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-07-03, 2026-07-10); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-27, 2026-07-17), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 86 (first third = 100); -22.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.7% over 47 weeks (2026-01-16 → 2026-12-08) and has improved for 0 weeks since; still 26.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -12.2%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-13 | Right side of the W forming for 80 sessions; pivot ₹1,639.80 is 16.5% above the last close ₹1,407.60 | no | clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-12 | Flat base forming for 18 sessions; pivot ₹1,490.40 is 5.9% above the last close ₹1,407.60 | no | clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-12-30 | Breakout on 2026-02-24 over the pivot ₹1,835.00 on volume +374.3% vs normal; last close ₹1,407.60, -23.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
