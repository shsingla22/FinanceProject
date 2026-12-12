# JUSTDIAL — Justdial Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 101 sessions; pivot ₹802.00 is 13.8% above the last close ₹704.75.** Does not qualify — fails clear uptrend, vs market, second bottom, handle length, upper half, above 10wk, handle drop, rs recovery.

![weekly chart with the general market](../charts/JUSTDIAL.png)

**The market around it.** It ranks 784 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -4.4%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2013-06-05 (13.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹480.50 on 2026-03-30, with the Nifty 500 in a correction, and is +46.7% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.31x the average day of the 10 weeks before them — lighter — week by week 0.35x → 0.24x → 0.38x (mixed), while the price went +8.2%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (752,316 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 262,054 | 0.35x | +5.7% |
| 2026-12-04 | 5 | 180,349 | 0.24x | +1.0% |
| 2026-12-08 (in progress) | 2 | 287,139 | 0.38x | +1.4% |
| **The 3 weeks** | 11 | 229,476 | **0.31x** | **+8.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹704.75 | ₹838.30 | ₹480.50 | 15.9% | ₹682.51 | ₹647.73 | 736,732 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹838.30 | 2026-07-15 | ₹838.30 |
| 1st bottom | 2026-07-24 | ₹700.10 |
| middle of the W | 2026-07-29 | ₹777.75 |
| 2nd bottom -4.2% | 2026-08-10 | ₹671.00 |
| Pivot | 2026-10-19 | ₹802.00 |
| Last close | 2026-12-08 | ₹704.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.5% under the year's high ₹957.90 (2025-07-15) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 74.5% from ₹480.50 (2026-03-30) to ₹838.30 (2026-07-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.2%; the stock's usual weekly range 5.3%); ranges 7.7%, 4.5%, 6.7%, 7.9%, 8.1%, 5.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 3.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-23) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 20.0% from the peak ₹838.30 (2026-07-15) to the low ₹671.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.0% against the Nifty 500's 1.9% over the same weeks: 10.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.8 months, 2026-07-15 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹671.00 (2026-08-10) is -4.2% against the first ₹700.10 (2026-07-24) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹777.75 (2026-07-29) is 7.2% below the peak ₹838.30 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹802.00 (2026-10-19) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 35 sessions (7.0 weeks) from 2026-10-19 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹640.00 on 2026-10-30, 7.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹640.00 against the base's midpoint ₹754.65 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹640.00 against the 10-week average ₹676.90 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 20.2% from the pivot ₹802.00 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 20.0% down from the top, 0.9 months from the start (2026-07-15) to the second bottom (2026-08-10) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.2 weeks, 2026-07-15 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-23); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-17), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 95 (first third = 100); -11.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.9% over 4 weeks (2026-10-23 → 2026-11-20) and has improved for 3 weeks since; still 11.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +36.3%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-19 | Second base forming for 35 sessions; pivot ₹802.00 is 13.8% above the last close ₹704.75 (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs recovery |
| Double bottom | 2026-08-31 | Breakout on 2026-10-13 over the pivot ₹672.00 on volume -48.7% vs normal; last close ₹704.75, +4.9% from the pivot | no | clear uptrend, base length, upper half, above 10wk, breakout volume |
| Flat base | 2026-04-10 | Breakout on 2026-07-13 over the pivot ₹588.80 on volume +10229.9% vs normal; last close ₹704.75, +19.7% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Double bottom | 2026-04-10 | Breakout on 2026-07-07 over the pivot ₹552.95 on volume +33.6% vs normal; last close ₹704.75, +27.5% from the pivot | no | clear uptrend, prior uptrend, vs market, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
