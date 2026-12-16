# HIKAL — HIKAL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-12-09 over the pivot ₹235.00 on volume +144.1% vs normal; last close ₹247.77, +5.4% from the pivot.** Does not qualify — fails vs market, shakeout, upper half, rs in base.

**§11:** +5.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/HIKAL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,065). It ranks 1,065 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +6.2%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2001-02-14 (25.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 7.34x the average day of the 10 weeks before them — heavier — week by week 0.31x → 14.76x → 6.34x (mixed), while the price went +7.3%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (539,495 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 169,483 | 0.31x | -1.3% |
| 2026-12-11 | 5 | 7,962,325 | 14.76x | +12.9% |
| 2026-12-15 (in progress) | 2 | 3,419,224 | 6.34x | -3.6% |
| **The 3 weeks** | 12 | 3,958,124 | **7.34x** | **+7.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹247.77 | ₹266.48 | ₹146.25 | 7.0% | ₹224.82 | ₹218.63 | 1,295,715 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹257.00 | 2026-09-07 | ₹257.00 |
| 1st bottom | 2026-09-15 | ₹210.15 |
| middle of the W | 2026-09-23 | ₹240.88 |
| 2nd bottom -1.4% | 2026-09-29 | ₹207.21 |
| Pivot | 2026-11-27 | ₹235.00 |
| Breakout | 2026-12-09 | ₹235.19 |
| Last close | 2026-12-15 | ₹247.77 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.1% under the year's high ₹282.70 (2025-09-24); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 75.7% from ₹146.25 (2026-03-30) to ₹257.00 (2026-09-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 10.9%, 5.1%, 5.4%, 8.5%, 5.9%, 17.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 13.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-11); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 19.4% from the peak ₹257.00 (2026-09-07) to the low ₹207.21 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.4% against the Nifty 500's 4.6% over the same weeks: 4.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.1 months, 2026-09-07 to 2026-12-09 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹207.21 (2026-09-29) is -1.4% against the first ₹210.15 (2026-09-15) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹240.88 (2026-09-23) is 6.3% below the peak ₹257.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹235.00 (2026-11-27) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-11-27 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹220.45 on 2026-11-30, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 25.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹220.45 against the base's midpoint ₹232.11 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹220.45 against the 10-week average ₹216.90 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.2% from the pivot ₹235.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +144.1% against the 50-day average on 2026-12-09 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹235.19, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.4% down from the top, 0.7 months from the start (2026-09-07) to the second bottom (2026-09-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.6 weeks, 2026-09-07 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 96 (first third = 100); -5.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.2% over 7 weeks (2026-07-10 → 2026-08-28) and has improved for 15 weeks since; still 10.9% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +26.1%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-03 | Breakout on 2026-12-09 over the pivot ₹235.00 on volume +144.1% vs normal; last close ₹247.77, +5.4% from the pivot | no | clear uptrend |
| Double bottom | 2026-07-13 | Breakout on 2026-09-03 over the pivot ₹239.90 on volume +3261.7% vs normal; last close ₹247.77, +3.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs in base, rs recovery |
| Cup with handle | 2026-05-27 | Breakout on 2026-07-08 over the pivot ₹227.00 on volume +2654.9% vs normal; last close ₹247.77, +9.1% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-02-12 | Breakout on 2026-05-26 over the pivot ₹218.00 on volume +52.8% vs normal; last close ₹247.77, +13.7% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, no wedge, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
