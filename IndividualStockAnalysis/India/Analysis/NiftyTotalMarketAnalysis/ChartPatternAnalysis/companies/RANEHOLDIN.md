# RANEHOLDIN — RANE HOLDINGS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 87 sessions; pivot ₹1,720.00 is 13.8% above the last close ₹1,512.00.** Does not qualify — fails vs market, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/RANEHOLDIN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,131). It ranks 1,131 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +9.3%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1997-09-24 (29.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.20x the average day of the 10 weeks before them — lighter — week by week 0.21x → 0.18x → 0.21x (mixed), while the price went -0.4%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (62,876 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 13,482 | 0.21x | -0.8% |
| 2026-12-04 | 5 | 11,444 | 0.18x | +4.2% |
| 2026-12-08 (in progress) | 2 | 13,138 | 0.21x | -3.6% |
| **The 3 weeks** | 11 | 12,493 | **0.20x** | **-0.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,512.00 | ₹1,894.50 | ₹981.00 | 20.2% | ₹1,512.43 | ₹1,586.85 | 59,717 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,894.50 | 2026-08-04 | ₹1,894.50 |
| 1st bottom | 2026-09-02 | ₹1,538.10 |
| middle of the W | 2026-09-04 | ₹1,740.00 |
| 2nd bottom -0.5% | 2026-09-18 | ₹1,530.90 |
| Pivot | 2026-11-12 | ₹1,720.00 |
| Last close | 2026-12-08 | ₹1,512.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 93.1% from ₹981.00 (2026-03-30) to ₹1,894.50 (2026-08-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 9.2%, 13.6%, 6.8%, 5.7%, 5.4%, 4.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 10.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 19.2% from the peak ₹1,894.50 (2026-08-04) to the low ₹1,530.90 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.2% against the Nifty 500's 5.3% over the same weeks: 3.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.1 months, 2026-08-04 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,530.90 (2026-09-18) is -0.5% against the first ₹1,538.10 (2026-09-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,740.00 (2026-09-04) is 8.2% below the peak ₹1,894.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹1,720.00 (2026-11-12) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,432.60 on 2026-11-25, 7.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 78.8% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,432.60 against the base's midpoint ₹1,712.70 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,432.60 against the 10-week average ₹1,509.64 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 16.7% from the pivot ₹1,720.00 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.2% down from the top, 1.5 months from the start (2026-08-04) to the second bottom (2026-09-18) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.4 weeks, 2026-08-04 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-21), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 90 (first third = 100); -16.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.0% over 22 weeks (2026-07-10 → 2026-12-08) and has improved for 0 weeks since; still 19.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +6.1%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-12 | Second base forming for 18 sessions; pivot ₹1,720.00 is 13.8% above the last close ₹1,512.00 (the same base also meets the flat base rules) | no | clear uptrend, on top, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-10-16 | Breakout on 2026-11-12 over the pivot ₹1,601.60 on volume +17644.5% vs normal; last close ₹1,512.00, -5.6% from the pivot | no | clear uptrend, flat length, consolidation, rs recovery |
| Base on top of base | 2026-06-19 | Breakout on 2026-08-03 over the pivot ₹1,837.70 on volume +268.9% vs normal; last close ₹1,512.00, -17.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Saucer with handle | 2025-10-06 | Breakout on 2026-06-17 over the pivot ₹1,584.00 on volume -14.9% vs normal; last close ₹1,512.00, -4.5% from the pivot | no | clear uptrend, saucer shallow, rounded, vs market, upper half, no wedge, breakout volume, rs recovery |
| Ascending base | 2026-05-07 | Breakout on 2026-06-17 over the pivot ₹1,584.00 on volume -14.9% vs normal; last close ₹1,512.00, -4.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market pullbacks, breakout volume, rs recovery |
| Cup with handle | 2026-05-19 | Breakout on 2026-06-16 over the pivot ₹1,511.00 on volume -0.8% vs normal; last close ₹1,512.00, +0.1% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, breakout volume, consolidation, rs recovery |
| Double bottom | 2026-05-19 | Breakout on 2026-06-16 over the pivot ₹1,511.00 on volume -0.8% vs normal; last close ₹1,512.00, +0.1% from the pivot | no | clear uptrend, vs market, base length, breakout volume, consolidation, rs recovery |
| Ascending base | 2026-03-25 | Breakout on 2026-05-05 over the pivot ₹1,148.50 on volume -40.3% vs normal; last close ₹1,512.00, +31.6% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, breakout volume, rs recovery, rs outperform |
| Flat base | 2026-01-05 | Breakout on 2026-02-11 over the pivot ₹1,499.00 on volume +100.7% vs normal; last close ₹1,512.00, +0.9% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
