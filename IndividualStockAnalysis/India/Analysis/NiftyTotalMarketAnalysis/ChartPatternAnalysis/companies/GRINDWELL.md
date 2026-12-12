# GRINDWELL — Grindwell Norton Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 79 sessions; pivot ₹2,022.00 is 15.1% above the last close ₹1,756.50.** Does not qualify — fails clear uptrend, upper half, above 10wk, handle drop, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GRINDWELL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +11.4%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-09-11 (20.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.02x the average day of the 10 weeks before them — about the same — week by week 0.59x → 1.47x → 0.77x (mixed), while the price went -3.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (55,230 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 32,718 | 0.59x | -1.9% |
| 2026-12-04 | 5 | 81,272 | 1.47x | -2.7% |
| 2026-12-08 (in progress) | 2 | 42,507 | 0.77x | +1.2% |
| **The 3 weeks** | 11 | 56,568 | **1.02x** | **-3.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,756.50 | ₹2,455.00 | ₹1,329.00 | 28.4% | ₹1,854.89 | ₹1,968.43 | 58,163 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹2,194.00 | 2026-08-14 | ₹2,194.00 |
| 1st bottom | 2026-09-15 | ₹1,813.60 |
| middle of the W | 2026-10-06 | ₹2,066.50 |
| 2nd bottom -1.5% | 2026-10-26 | ₹1,786.30 |
| Pivot | 2026-11-03 | ₹2,022.00 |
| Last close | 2026-12-08 | ₹1,756.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.6% under the year's high ₹2,455.00 (2026-07-16) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 65.1% from ₹1,329.00 (2026-03-23) to ₹2,194.00 (2026-08-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 7.3%, 4.1%, 7.6%, 5.4%, 4.6%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 46.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 1 such down week(s) (2026-12-04) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.6% from the peak ₹2,194.00 (2026-08-14) to the low ₹1,786.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.6% against the Nifty 500's 9.2% over the same weeks: 2.0x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.8 months, 2026-08-14 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,786.30 (2026-10-26) is -1.5% against the first ₹1,813.60 (2026-09-15) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹2,066.50 (2026-10-06) is 5.8% below the peak ₹2,194.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹2,022.00 (2026-11-03) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 25 sessions (5.0 weeks) from 2026-11-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,709.70 on 2026-12-07, 10.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 37.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,709.70 against the base's midpoint ₹1,990.15 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,709.70 against the 10-week average ₹1,853.80 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 15.4% from the pivot ₹2,022.00 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.6% down from the top, 2.4 months from the start (2026-08-14) to the second bottom (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.8 weeks, 2026-08-14 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-16); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11, 2026-10-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 89 (first third = 100); -21.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.2% over 23 weeks (2026-06-25 → 2026-12-04) and has improved for 1 weeks since; still 25.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -10.2%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -15.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-25 | Breakout on 2026-07-16 over the pivot ₹2,294.40 on volume +181.0% vs normal; last close ₹1,756.50, -23.4% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, consolidation, rs in base |
| Cup with handle | 2026-05-20 | Breakout on 2026-06-15 over the pivot ₹1,984.90 on volume -19.0% vs normal; last close ₹1,756.50, -11.5% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, rounded, base length, upper half, breakout volume, consolidation |
| Base on top of base | 2026-05-20 | Breakout on 2026-06-15 over the pivot ₹2,002.70 on volume -19.0% vs normal; last close ₹1,756.50, -12.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation |
| Double bottom | 2025-06-05 | Breakout on 2026-05-11 over the pivot ₹1,748.80 on volume +1456.0% vs normal; last close ₹1,756.50, +0.4% from the pivot | no | clear uptrend, vs market, base length, second bottom, heavy selling |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-08 over the pivot ₹1,681.70 on volume +13.1% vs normal; last close ₹1,756.50, +4.4% from the pivot | no | clear uptrend, prior uptrend, breakout volume, heavy selling |
| Base on top of base | 2025-12-09 | Breakout on 2026-02-03 over the pivot ₹1,625.00 on volume +42.8% vs normal; last close ₹1,756.50, +8.1% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Double bottom | 2025-10-31 | Breakout on 2025-12-09 over the pivot ₹1,597.60 on volume -24.6% vs normal; last close ₹1,756.50, +9.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, above 10wk, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
