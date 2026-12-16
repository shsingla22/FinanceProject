# PIRAMALFIN — Piramal Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 66 sessions; pivot ₹2,201.00 is 21.2% above the last close ₹1,815.50.** Does not qualify — fails vs market, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/PIRAMALFIN.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +20.5%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-11-07 (1.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.87x the average day of the 10 weeks before them — about the same — week by week 1.08x → 0.72x → 0.70x (falling), while the price went -6.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (384,406 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 415,978 | 1.08x | -5.0% |
| 2026-12-11 | 5 | 278,565 | 0.72x | -2.5% |
| 2026-12-15 (in progress) | 2 | 268,848 | 0.70x | +1.1% |
| **The 3 weeks** | 12 | 334,201 | **0.87x** | **-6.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,815.50 | ₹2,326.40 | ₹1,424.10 | 22.0% | ₹1,933.78 | ₹2,055.92 | 343,656 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹2,326.40 | 2026-09-09 | ₹2,326.40 |
| 1st bottom | 2026-09-24 | ₹1,781.20 |
| middle of the W | 2026-11-06 | ₹2,201.00 |
| 2nd bottom +1.7% | 2026-12-02 | ₹1,811.30 |
| Pivot | 2026-11-06 | ₹2,201.00 |
| Last close | 2026-12-15 | ₹1,815.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 84.6% from ₹1,260.00 (2025-11-07) to ₹2,326.40 (2026-09-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 8.7%, 5.3%, 3.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 65.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 23.4% from the peak ₹2,326.40 (2026-09-09) to the low ₹1,781.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.4% against the Nifty 500's 2.1% over the same weeks: 11.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.2 months, 2026-09-09 to 2026-12-15 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,811.30 (2026-12-02) is +1.7% against the first ₹1,781.20 (2026-09-24) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹2,201.00 (2026-11-06) is 5.4% below the peak ₹2,326.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹2,201.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.4% down from the top, 2.8 months from the start (2026-09-09) to the second bottom (2026-12-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.2 weeks, 2026-09-09 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 82 (first third = 100); -23.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.4% over 12 weeks (2026-09-18 → 2026-12-11) and has improved for 1 weeks since; still 25.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -9.7%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -18.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-06 | Flat base forming for 27 sessions; pivot ₹2,201.00 is 21.2% above the last close ₹1,815.50 | no | flat depth, sideways, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-07-01 | Breakout on 2026-08-26 over the pivot ₹2,220.00 on volume +122.3% vs normal; last close ₹1,815.50, -18.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |
| Cup with handle | 2026-07-01 | Breakout on 2026-08-21 over the pivot ₹2,158.40 on volume +15.1% vs normal; last close ₹1,815.50, -15.9% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume, rs in base |
| Double bottom | 2026-04-28 | Breakout on 2026-06-19 over the pivot ₹2,031.00 on volume +265.3% vs normal; last close ₹1,815.50, -10.6% from the pivot | no | depth, vs market, base length, three bottoms |
| Base on top of base | 2026-04-28 | Breakout on 2026-06-19 over the pivot ₹2,091.00 on volume +265.3% vs normal; last close ₹1,815.50, -13.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows, three bottoms |
| Ascending base | 2026-03-27 | Breakout on 2026-06-19 over the pivot ₹2,073.20 on volume +265.3% vs normal; last close ₹1,815.50, -12.4% from the pivot — since fallen below the base's last low | no | three pullbacks, higher lows, market pullbacks |
| Base on top of base | 2026-03-20 | Breakout on 2026-04-28 over the pivot ₹1,949.00 on volume +3035.6% vs normal; last close ₹1,815.50, -6.8% from the pivot (another base of the same kind, from 2026-01-07, broke out the same day) | no | on top, rs recovery |
| Double bottom | 2026-01-19 | Breakout on 2026-03-20 over the pivot ₹1,828.50 on volume +80.0% vs normal; last close ₹1,815.50, -0.7% from the pivot | no | vs market, base length |
| Cup with handle | 2025-11-21 | Breakout on 2026-01-02 over the pivot ₹1,707.50; last close ₹1,815.50, +6.3% from the pivot | no | vs market, rounded, base length, shakeout, upper half, no wedge, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
