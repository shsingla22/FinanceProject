# GOKULAGRO — Gokul Agro Resources Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 76 sessions; pivot ₹234.37 is 18.6% above the last close ₹197.57.** Does not qualify — fails vs market, second bottom, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GOKULAGRO.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +1.6%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-03-11 (10.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.43x the average day of the 10 weeks before them — lighter — week by week 0.51x → 0.35x → 0.42x (mixed), while the price went -3.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (326,456 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 165,737 | 0.51x | -0.3% |
| 2026-12-11 | 5 | 112,794 | 0.35x | -2.4% |
| 2026-12-15 (in progress) | 2 | 138,730 | 0.42x | -0.6% |
| **The 3 weeks** | 12 | 139,176 | **0.43x** | **-3.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹197.57 | ₹259.80 | ₹151.00 | 23.9% | ₹209.26 | ₹218.97 | 272,129 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹259.80 | 2026-08-26 | ₹259.80 |
| 1st bottom | 2026-09-16 | ₹213.01 |
| middle of the W | 2026-09-24 | ₹236.50 |
| 2nd bottom -4.2% | 2026-10-05 | ₹204.10 |
| Pivot | 2026-11-16 | ₹234.37 |
| Last close | 2026-12-15 | ₹197.57 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 72.1% from ₹151.00 (2026-01-27) to ₹259.80 (2026-08-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 5.1%; the stock's usual weekly range 8.4%); ranges 4.5%, 10.2%, 6.9%, 2.8%, 3.7%, 4.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 43.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 21.4% from the peak ₹259.80 (2026-08-26) to the low ₹204.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.4% against the Nifty 500's 7.2% over the same weeks: 3.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.6 months, 2026-08-26 to 2026-12-15 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹204.10 (2026-10-05) is -4.2% against the first ₹213.01 (2026-09-16) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹236.50 (2026-09-24) is 9.0% below the peak ₹259.80 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹234.37 (2026-11-16) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹194.65 on 2026-12-15, 10.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 28.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹194.65 against the base's midpoint ₹231.95 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹194.65 against the 10-week average ₹209.26 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 16.9% from the pivot ₹234.37 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.4% down from the top, 1.3 months from the start (2026-08-26) to the second bottom (2026-10-05) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.2 weeks, 2026-08-26 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 85 (first third = 100); -21.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.4% over 31 weeks (2026-05-15 → 2026-12-15) and has improved for 0 weeks since; still 23.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -11.5%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -14.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-16 | Flat base forming for 21 sessions; pivot ₹234.37 is 18.6% above the last close ₹197.57 | no | flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-03-17 | Breakout on 2026-04-16 over the pivot ₹206.00 on volume -82.1% vs normal; last close ₹197.57, -4.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, breakout volume, consolidation |
| Flat base | 2026-02-10 | Breakout on 2026-03-17 over the pivot ₹180.00 on volume +13621.4% vs normal; last close ₹197.57, +9.8% from the pivot | no | clear uptrend, flat length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
