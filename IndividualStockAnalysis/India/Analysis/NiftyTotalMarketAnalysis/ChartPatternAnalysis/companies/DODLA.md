# DODLA — DODLA DAIRY LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-07 over the pivot ₹1,105.95 on volume +103.7% vs normal; last close ₹1,024.20, -7.4% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, rs recovery, rs outperform.

**§11:** -7.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/DODLA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 751). It ranks 751 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -16.0%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-06-28 (5.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.61x the average day of the 10 weeks before them — lighter — week by week 0.55x → 0.73x → 0.44x (mixed), while the price went -0.9%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (141,579 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 77,336 | 0.55x | +1.9% |
| 2026-12-11 | 5 | 103,462 | 0.73x | +1.9% |
| 2026-12-15 (in progress) | 2 | 61,956 | 0.44x | -4.6% |
| **The 3 weeks** | 12 | 85,658 | **0.61x** | **-0.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,024.20 | ₹1,270.00 | ₹923.70 | 19.4% | ₹1,007.07 | ₹1,054.57 | 148,857 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,113.00 | 2026-10-15 | ₹1,113.00 |
| cup low −17% ₹923.70 | 2026-10-19 | ₹923.70 |
| Pivot | 2026-11-27 | ₹1,105.95 |
| Breakout | 2026-12-07 | ₹1,123.50 |
| Last close | 2026-12-15 | ₹1,024.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.2% under the year's high ₹1,377.10 (2025-10-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.4% from ₹964.10 (2026-03-16) to ₹1,113.00 (2026-10-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 6.6%, 7.0%, 5.6%, 4.0%, 13.7%, 5.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 9.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 1 such down week(s) (2026-10-23) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.0% from the left peak ₹1,113.00 (2026-10-15) to the low ₹923.70 (2026-10-19) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.0% against the Nifty 500's 1.0% over the same weeks: 16.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 2 weekly closes (50.0%) in its lower third (≤ ₹986.80) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.7 months, 2026-10-15 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-27 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,021.20 on 2026-11-30, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 164.5% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,021.20 against the base's midpoint ₹1,018.35 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,021.20 against the 10-week average ₹998.34 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.7% from the pivot ₹1,105.95 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,105.95 is 0.6% below the left peak ₹1,113.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +103.7% against the 50-day average on 2026-12-07 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,123.50, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.0% down from the top, 0.1 months from the start (2026-10-15) to the low (2026-10-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.0 weeks, 2026-10-15 to 2026-12-04 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-23); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 96 (first third = 100); -2.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.9% over 41 weeks (2026-02-01 → 2026-11-13) and has improved for 3 weeks since; still 17.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-04: the stock -3.8%, the Nifty 500 +7.0% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-15 | Breakout on 2026-12-07 over the pivot ₹1,113.00 on volume +103.7% vs normal; last close ₹1,024.20, -8.0% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Cup with handle | 2026-07-06 | Breakout on 2026-08-20 over the pivot ₹1,137.00 on volume +108.0% vs normal; last close ₹1,024.20, -9.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, rs recovery, rs outperform |
| Double bottom | 2026-07-06 | Breakout on 2026-08-20 over the pivot ₹1,137.00 on volume +108.0% vs normal; last close ₹1,024.20, -9.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge, rs recovery, rs outperform |
| Double bottom | 2026-02-10 | Breakout on 2026-07-06 over the pivot ₹1,153.90 on volume +90.8% vs normal; last close ₹1,024.20, -11.2% from the pivot | no | clear uptrend, handle length, upper half, above 10wk, no wedge, handle drop, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-22 over the pivot ₹1,131.90 on volume -40.1% vs normal; last close ₹1,024.20, -9.5% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-01-01 | Breakout on 2026-02-10 over the pivot ₹1,223.90 on volume -46.0% vs normal; last close ₹1,024.20, -16.3% from the pivot — since fallen below the base's last low | no | clear uptrend, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs outperform |
| Double bottom | 2026-01-01 | Breakout on 2026-02-10 over the pivot ₹1,227.60 on volume -46.0% vs normal; last close ₹1,024.20, -16.6% from the pivot — since fallen below the base's last low (another base of the same kind, from 2025-11-28, broke out the same day) | no | clear uptrend, base length, second bottom, shakeout, upper half, above 10wk, breakout volume, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
