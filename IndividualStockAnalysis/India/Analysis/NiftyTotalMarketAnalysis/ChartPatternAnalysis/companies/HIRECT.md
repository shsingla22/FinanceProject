# HIRECT — HIRECT LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-07-15 over the pivot ₹1,184.00 on volume +504.2% vs normal; last close ₹698.20, -41.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails vs market, base length, second bottom, upper half, above 10wk, handle drop, rs in base.

**§11:** -41.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/HIRECT.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 907). It ranks 907 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -6.2%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-12-26 (20.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.57x the average day of the 10 weeks before them — heavier — week by week 0.96x → 0.74x → 5.17x (mixed), while the price went -16.5%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (54,234 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 52,273 | 0.96x | +3.0% |
| 2026-12-11 | 5 | 40,021 | 0.74x | -5.6% |
| 2026-12-15 (in progress) | 2 | 280,324 | 5.17x | -14.2% |
| **The 3 weeks** | 12 | 85,176 | **1.57x** | **-16.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹698.20 | ₹1,399.00 | ₹565.20 | 50.1% | ₹892.82 | ₹1,094.84 | 64,808 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,212.10 | 2026-05-29 | ₹1,212.10 |
| 1st bottom | 2026-06-11 | ₹1,043.20 |
| middle of the W | 2026-06-18 | ₹1,209.90 |
| 2nd bottom +2.6% | 2026-06-29 | ₹1,070.50 |
| Pivot | 2026-07-01 | ₹1,184.00 |
| Breakout | 2026-07-15 | ₹1,273.60 |
| Last close | 2026-12-15 | ₹698.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 133.1% from ₹519.98 (2025-05-22) to ₹1,212.10 (2026-05-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 6.0%; the stock's usual weekly range 10.0%); ranges 10.4%, 11.3%, 29.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-03) traded 58.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.9% from the peak ₹1,212.10 (2026-05-29) to the low ₹1,043.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.9% against the Nifty 500's 2.4% over the same weeks: 5.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.5 months, 2026-05-29 to 2026-07-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,070.50 (2026-06-29) is +2.6% against the first ₹1,043.20 (2026-06-11) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,209.90 (2026-06-18) is 0.2% below the peak ₹1,212.10 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹1,184.00 (2026-07-01) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-07-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,001.00 on 2026-07-08, 6.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 27.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,001.00 against the base's midpoint ₹1,127.65 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,001.00 against the 10-week average ₹1,060.89 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 15.5% from the pivot ₹1,184.00 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +504.2% against the 50-day average on 2026-07-15 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,273.60, +7.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.9% down from the top, 1.0 months from the start (2026-05-29) to the second bottom (2026-06-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.4 weeks, 2026-05-29 to 2026-07-14 — a square box (4–7 weeks, 13.9% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-05-29, 2026-07-03), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 91 (first third = 100); -6.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 8.8% under its 52-week high (2026-06-05) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-14: the stock +45.8%, the Nifty 500 -3.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-27 | Breakout on 2026-07-15 over the pivot ₹1,212.10 on volume +504.2% vs normal; last close ₹698.20, -42.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, short advance, market new lows, consolidation, rs in base |
| Flat base | 2026-04-27 | Breakout on 2026-05-19 over the pivot ₹989.00 on volume +537.7% vs normal; last close ₹698.20, -29.4% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, flat depth, consolidation |
| Base on top of base | 2026-03-12 | Breakout on 2026-04-10 over the pivot ₹815.00 on volume +1403.9% vs normal; last close ₹698.20, -14.3% from the pivot | no | clear uptrend, on top, second length, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2025-12-26 | Breakout on 2026-03-12 over the pivot ₹754.00 on volume +35.4% vs normal; last close ₹698.20, -7.4% from the pivot (another base of the same kind, from 2026-02-11, broke out the same day) | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, handle drop, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-02-11 | Breakout on 2026-03-12 over the pivot ₹740.95 on volume +35.4% vs normal; last close ₹698.20, -5.8% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-02-11 | Breakout on 2026-03-12 over the pivot ₹754.00 on volume +35.4% vs normal; last close ₹698.20, -7.4% from the pivot | no | clear uptrend, flat length, flat depth, breakout volume, consolidation, rs recovery, rs outperform |
| Ascending base | 2026-02-01 | Breakout on 2026-03-12 over the pivot ₹740.95 on volume +35.4% vs normal; last close ₹698.20, -5.8% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
