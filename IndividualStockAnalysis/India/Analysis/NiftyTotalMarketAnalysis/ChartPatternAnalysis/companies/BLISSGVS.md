# BLISSGVS — BLISS GVS PHARMA LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-12-11 over the pivot ₹698.00 on volume +28.2% vs normal; last close ₹718.65, +3.0% from the pivot.** Does not qualify — fails vs market, base length, upper half, above 10wk, handle drop, breakout volume, rs in base, rs recovery.

**§11:** +3.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BLISSGVS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 681). Its size segment is the Nifty Microcap 250. Over the last year: the stock +343.1%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-07-26 (16.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.47x the average day of the 10 weeks before them — lighter — week by week 0.36x → 0.53x → 0.59x (rising), while the price went +11.2%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (273,266 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 98,676 | 0.36x | -1.1% |
| 2026-12-11 | 5 | 144,018 | 0.53x | +10.9% |
| 2026-12-15 (in progress) | 2 | 162,548 | 0.59x | +1.3% |
| **The 3 weeks** | 12 | 128,214 | **0.47x** | **+11.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹718.65 | ₹739.90 | ₹140.80 | 2.9% | ₹657.45 | ₹586.01 | 180,333 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹739.90 | 2026-09-28 | ₹739.90 |
| 1st bottom | 2026-10-21 | ₹597.20 |
| middle of the W | 2026-10-29 | ₹680.90 |
| 2nd bottom -2.0% | 2026-11-08 | ₹585.15 |
| Pivot | 2026-11-16 | ₹698.00 |
| Breakout | 2026-12-11 | ₹709.35 |
| Last close | 2026-12-15 | ₹718.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 527.0% from ₹118.00 (2025-11-10) to ₹739.90 (2026-09-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.8%; the stock's usual weekly range 11.4%); ranges 10.5%, 10.8%, 9.7%, 9.6%, 6.7%, 12.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 50.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 20.9% from the peak ₹739.90 (2026-09-28) to the low ₹585.15 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.9% against the Nifty 500's 3.8% over the same weeks: 5.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.4 months, 2026-09-28 to 2026-12-11 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹585.15 (2026-11-08) is -2.0% against the first ₹597.20 (2026-10-21) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹680.90 (2026-10-29) is 8.0% below the peak ₹739.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹698.00 (2026-11-16) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹608.55 on 2026-11-23, 6.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 22.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹608.55 against the base's midpoint ₹662.52 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹608.55 against the 10-week average ₹657.02 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.8% from the pivot ₹698.00 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +28.2% against the 50-day average on 2026-12-11 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹709.35, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 20.9% down from the top, 1.3 months from the start (2026-09-28) to the second bottom (2026-11-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.2 weeks, 2026-09-28 to 2026-12-10 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 91 (first third = 100); -9.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 15.7% over 12 weeks (2026-09-11 → 2026-12-04) and has improved for 1 weeks since; still 9.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-10: the stock +61.6%, the Nifty 500 +8.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-16 | Breakout on 2026-12-11 over the pivot ₹698.00 on volume +28.2% vs normal; last close ₹718.65, +3.0% from the pivot | no | flat length, breakout volume, consolidation, rs recovery |
| Cup with handle | 2026-11-16 | Breakout on 2026-12-10 over the pivot ₹672.80 on volume -22.8% vs normal; last close ₹718.65, +6.8% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, breakout volume, consolidation, rs recovery |
| High tight flag | 2026-06-30 | Breakout on 2026-08-19 over the pivot ₹553.00 on volume +61.2% vs normal; last close ₹718.65, +30.0% from the pivot (the same base also meets the flat base rules) | no | pole weeks |
| Double bottom | 2026-06-30 | Breakout on 2026-08-13 over the pivot ₹511.95 on volume +16.1% vs normal; last close ₹718.65, +40.4% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk, breakout volume, consolidation |
| Base on top of base | 2026-04-22 | Breakout on 2026-05-14 over the pivot ₹285.00 on volume +151.2% vs normal; last close ₹718.65, +152.2% from the pivot | no | short advance, second length, market new lows, consolidation |
| Double bottom | 2026-02-17 | Breakout on 2026-04-01 over the pivot ₹228.00 on volume +8.6% vs normal; last close ₹718.65, +215.2% from the pivot | no | base length, second bottom, breakout volume, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
