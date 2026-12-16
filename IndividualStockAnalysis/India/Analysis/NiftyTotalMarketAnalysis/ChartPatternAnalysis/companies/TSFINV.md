# TSFINV — TSF Investments Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 107 sessions; pivot ₹467.35 is 3.7% above the last close ₹450.65.** Does not qualify — fails clear uptrend, vs market, handle length, upper half, above 10wk, no wedge, handle drop.

![weekly chart with the general market](../charts/TSFINV.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -5.0%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-03-26 (8.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹331.70 on 2026-03-30, with the Nifty 500 in a correction, and is +35.9% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.90x the average day of the 10 weeks before them — about the same — week by week 1.05x → 0.87x → 0.60x (falling), while the price went +0.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (77,431 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 81,655 | 1.05x | +0.4% |
| 2026-12-11 | 5 | 67,023 | 0.87x | -0.2% |
| 2026-12-15 (in progress) | 2 | 46,136 | 0.60x | +0.1% |
| **The 3 weeks** | 12 | 69,638 | **0.90x** | **+0.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹450.65 | ₹493.45 | ₹331.70 | 8.7% | ₹423.46 | ₹425.51 | 65,678 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹493.45 | 2026-07-14 | ₹493.45 |
| 1st bottom | 2026-07-24 | ₹424.85 |
| middle of the W | 2026-08-05 | ₹471.50 |
| 2nd bottom -3.6% | 2026-08-17 | ₹409.60 |
| Pivot | 2026-09-22 | ₹467.35 |
| Last close | 2026-12-15 | ₹450.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.7% under the year's high ₹701.50 (2025-10-14) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 48.8% from ₹331.70 (2026-03-30) to ₹493.45 (2026-07-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 8.5%, 6.1%, 7.8%, 5.8%, 4.4%, 2.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 61.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-01) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 17.0% from the peak ₹493.45 (2026-07-14) to the low ₹409.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.0% against the Nifty 500's 1.9% over the same weeks: 9.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 5.1 months, 2026-07-14 to 2026-12-15 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹409.60 (2026-08-17) is -3.6% against the first ₹424.85 (2026-07-24) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹471.50 (2026-08-05) is 4.4% below the peak ₹493.45 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹467.35 (2026-09-22) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 58 sessions (11.6 weeks) from 2026-09-22 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹373.05 on 2026-10-23, 17.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 53.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹373.05 against the base's midpoint ₹451.52 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹373.05 against the 10-week average ₹418.06 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 20.2% from the pivot ₹467.35 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.0% down from the top, 1.1 months from the start (2026-07-14) to the second bottom (2026-08-17) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 21.4 weeks, 2026-07-14 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-01); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-24, 2026-08-14), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 99 (first third = 100); -7.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 15.0% over 7 weeks (2026-07-10 → 2026-08-28) and has improved for 16 weeks since; still 8.5% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +11.4%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-09 | Second base forming for 110 sessions; pivot ₹493.45 is 9.5% above the last close ₹450.65 | no | clear uptrend, on top, rs in base |
| Base on top of base | 2026-11-27 | Second base forming for 13 sessions; pivot ₹465.35 is 3.3% above the last close ₹450.65 | no | clear uptrend, second length, market new lows, consolidation |
| Cup with handle | 2026-09-22 | Breakout on 2026-11-27 over the pivot ₹440.00 on volume +63.8% vs normal; last close ₹450.65, +2.4% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, rs in base |
| Cup with handle | 2026-02-04 | Breakout on 2026-06-29 over the pivot ₹433.65 on volume +1597.3% vs normal; last close ₹450.65, +3.9% from the pivot (another base of the same kind, from 2026-05-07, broke out the same day) | no | clear uptrend, rounded, handle length, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Double bottom | 2026-05-07 | Breakout on 2026-06-29 over the pivot ₹429.90 on volume +1597.3% vs normal; last close ₹450.65, +4.8% from the pivot | no | clear uptrend, vs market, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-04-20 | Breakout on 2026-06-29 over the pivot ₹433.65 on volume +1597.3% vs normal; last close ₹450.65, +3.9% from the pivot | no | clear uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
