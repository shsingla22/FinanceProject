# SAMHI — Samhi Hotels Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 63 sessions; pivot ₹171.00 is 6.6% above the last close ₹160.37 (another base of the same kind, from 2026-07-31, forming too).** Does not qualify — fails clear uptrend, vs market, second bottom, upper half, above 10wk, handle drop, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SAMHI.png)

**The market around it.** It ranks 957 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -11.4%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-09-22 (3.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹127.00 on 2026-03-30, with the Nifty 500 in a correction, and is +26.3% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.97x the average day of the 10 weeks before them — about the same — week by week 0.62x → 0.68x → 1.55x (rising), while the price went +2.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (998,836 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 622,192 | 0.62x | +0.1% |
| 2026-12-04 | 5 | 675,428 | 0.68x | -2.5% |
| 2026-12-11 | 5 | 1,543,855 | 1.55x | +5.1% |
| **The 3 weeks** | 14 | 970,370 | **0.97x** | **+2.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹160.37 | ₹203.09 | ₹127.00 | 21.0% | ₹155.37 | ₹162.15 | 874,891 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹172.50 | 2026-09-10 | ₹172.50 |
| 1st bottom | 2026-09-15 | ₹152.25 |
| middle of the W | 2026-09-21 | ₹170.00 |
| 2nd bottom -4.4% | 2026-09-29 | ₹145.55 |
| Pivot | 2026-11-08 | ₹171.00 |
| Last close | 2026-12-11 | ₹160.37 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 22.3% under the year's high ₹222.00 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 35.8% from ₹127.00 (2026-03-30) to ₹172.50 (2026-09-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 11.3%, 6.4%, 7.6%, 4.6%, 8.6%, 5.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 43.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-11); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.6% from the peak ₹172.50 (2026-09-10) to the low ₹145.55 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.6% against the Nifty 500's 3.7% over the same weeks: 4.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.0 months, 2026-09-10 to 2026-12-11 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹145.55 (2026-09-29) is -4.4% against the first ₹152.25 (2026-09-15) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹170.00 (2026-09-21) is 1.4% below the peak ₹172.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹171.00 (2026-11-08) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹150.00 on 2026-12-03, 5.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 37.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹150.00 against the base's midpoint ₹159.03 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹150.00 against the 10-week average ₹154.76 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.3% from the pivot ₹171.00 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.6% down from the top, 0.6 months from the start (2026-09-10) to the second bottom (2026-09-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.6 weeks, 2026-09-10 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11, 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 94 (first third = 100); -3.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.7% over 47 weeks (2026-01-09 → 2026-12-04) and has improved for 1 weeks since; still 20.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +0.4%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-10 | Flat base forming for 63 sessions; pivot ₹172.50 is 7.6% above the last close ₹160.37 | no | clear uptrend, flat depth, rs recovery, rs outperform |
| Base on top of base | 2026-05-26 | Breakout on 2026-06-19 over the pivot ₹173.79 on volume +124.5% vs normal; last close ₹160.37, -7.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Flat base | 2026-04-16 | Breakout on 2026-05-26 over the pivot ₹168.80 on volume +99.5% vs normal; last close ₹160.37, -5.0% from the pivot | no | clear uptrend, flat depth, sideways, rs recovery, rs outperform |
| Double bottom | 2025-10-29 | Breakout on 2026-01-07 over the pivot ₹197.31 on volume +17.0% vs normal; last close ₹160.37, -18.7% from the pivot | no | clear uptrend, vs market, base length, breakout volume, rs recovery, rs outperform |
| Flat base | 2025-11-28 | Breakout on 2026-01-07 over the pivot ₹197.31 on volume +17.0% vs normal; last close ₹160.37, -18.7% from the pivot — since fallen below the base's last low | no | clear uptrend, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2025-11-28 | Breakout on 2026-01-05 over the pivot ₹186.00 on volume -35.0% vs normal; last close ₹160.37, -13.8% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs recovery, rs outperform |
| Double bottom | 2025-11-28 | Breakout on 2026-01-05 over the pivot ₹186.00 on volume -35.0% vs normal; last close ₹160.37, -13.8% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
