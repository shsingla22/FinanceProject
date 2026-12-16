# SHARDAMOTR — SHARDA MOTOR INDS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-30 over the pivot ₹1,034.40 on volume +40.9% vs normal; last close ₹1,175.00, +13.6% from the pivot.** Does not qualify — fails clear uptrend, vs market, rounded, base length, shakeout.

**§11:** +13.6% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SHARDAMOTR.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 797). It ranks 797 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +21.8%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-09-03 (11.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹700.00 on 2026-03-30, with the Nifty 500 in a correction, and is +67.9% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.07x the average day of the 10 weeks before them — about the same — week by week 1.47x → 0.87x → 0.57x (falling), while the price went +17.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (210,534 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 308,833 | 1.47x | +11.1% |
| 2026-12-11 | 5 | 183,887 | 0.87x | +3.5% |
| 2026-12-15 (in progress) | 2 | 120,927 | 0.57x | +2.1% |
| **The 3 weeks** | 12 | 225,454 | **1.07x** | **+17.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,175.00 | ₹1,184.40 | ₹700.00 | 0.8% | ₹976.63 | ₹912.52 | 237,271 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,024.95 | 2026-09-23 | ₹1,024.95 |
| cup low −23% ₹790.10 | 2026-10-26 | ₹790.10 |
| Pivot | 2026-11-17 | ₹1,034.40 |
| Breakout | 2026-11-30 | ₹1,055.15 |
| Last close | 2026-12-15 | ₹1,175.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.9% under the year's high ₹1,189.90 (2025-11-11) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 46.4% from ₹700.00 (2026-03-30) to ₹1,024.95 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 14.8%, 10.7%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 13.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.9% from the left peak ₹1,024.95 (2026-09-23) to the low ₹790.10 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.9% against the Nifty 500's 6.6% over the same weeks: 3.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 8 weekly closes (25.0%) in its lower third (≤ ₹868.38) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.2 months, 2026-09-23 to 2026-11-30 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-11-17 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹930.15 on 2026-11-18, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 62.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹930.15 against the base's midpoint ₹907.53 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹930.15 against the 10-week average ₹901.20 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.1% from the pivot ₹1,034.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,034.40 is -0.9% ABOVE the left peak ₹1,024.95 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +40.9% against the 50-day average on 2026-11-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,055.15, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.9% down from the top, 1.1 months from the start (2026-09-23) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.0 weeks, 2026-09-23 to 2026-11-27 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 100 (first third = 100); -1.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.6% under its 52-week high (2026-10-01) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-27: the stock +18.6%, the Nifty 500 +4.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-06 | Breakout on 2026-09-22 over the pivot ₹974.40 on volume +97.0% vs normal; last close ₹1,175.00, +20.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, rs recovery |
| Double bottom | 2026-08-06 | Breakout on 2026-09-18 over the pivot ₹958.15 on volume +69.9% vs normal; last close ₹1,175.00, +22.6% from the pivot | no | clear uptrend, depth, vs market, base length, rs recovery |
| Flat base | 2026-05-21 | Breakout on 2026-08-06 over the pivot ₹928.00 on volume +584.7% vs normal; last close ₹1,175.00, +26.6% from the pivot | no | clear uptrend, flat depth, rs recovery |
| Cup with handle | 2026-02-03 | Breakout on 2026-02-18 over the pivot ₹970.00 on volume +206.2% vs normal; last close ₹1,175.00, +21.1% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
