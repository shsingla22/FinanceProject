# AEGISLOG — Aegis Logistics Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-10-14 over the pivot ₹1,481.00 on volume +336.0% vs normal; last close ₹1,404.60, -5.2% from the pivot.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, consolidation.

**§11:** -5.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/AEGISLOG.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +81.5%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-04-03 (30.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.72x the average day of the 10 weeks before them — lighter — week by week 0.57x → 0.97x → 0.38x (mixed), while the price went +18.6%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,393,182 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 797,533 | 0.57x | +9.5% |
| 2026-12-04 | 5 | 1,346,618 | 0.97x | +7.8% |
| 2026-12-08 (in progress) | 2 | 527,744 | 0.38x | +0.4% |
| **The 3 weeks** | 11 | 998,064 | **0.72x** | **+18.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,404.60 | ₹1,528.70 | ₹576.10 | 8.1% | ₹1,278.40 | ₹1,227.35 | 1,324,810 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,528.70 | 2026-09-22 | ₹1,528.70 |
| cup low −16% ₹1,279.80 | 2026-09-29 | ₹1,279.80 |
| Pivot | 2026-10-07 | ₹1,481.00 |
| Breakout | 2026-10-14 | ₹1,489.10 |
| Last close | 2026-12-08 | ₹1,404.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 165.4% from ₹576.10 (2026-03-23) to ₹1,528.70 (2026-09-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.3%; the stock's usual weekly range 8.9%); ranges 9.7%, 9.6%, 11.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 69.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-16) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.3% from the left peak ₹1,528.70 (2026-09-22) to the low ₹1,279.80 (2026-09-29) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.3% against the Nifty 500's 3.6% over the same weeks: 4.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 2 weekly closes (0.0%) in its lower third (≤ ₹1,362.77) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.7 months, 2026-09-22 to 2026-10-14 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-10-07 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,364.80 on 2026-10-13, 0.1% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 73.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,364.80 against the base's midpoint ₹1,404.25 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,364.80 against the 10-week average ₹1,355.93 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.8% from the pivot ₹1,481.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,481.00 is 3.1% below the left peak ₹1,528.70 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +336.0% against the 50-day average on 2026-10-14 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,489.10, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.3% down from the top, 0.2 months from the start (2026-09-22) to the low (2026-09-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-09-22 to 2026-10-13 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 101 (first third = 100); +4.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.7% under its 52-week high (2026-10-01) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-13: the stock +120.1%, the Nifty 500 -1.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +15.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-06 | Breakout on 2026-09-21 over the pivot ₹1,449.00 on volume +50.5% vs normal; last close ₹1,404.60, -3.1% from the pivot | no | vs market, base length, second bottom, consolidation |
| Flat base | 2026-04-17 | Breakout on 2026-06-01 over the pivot ₹774.00 on volume +167.0% vs normal; last close ₹1,404.60, +81.5% from the pivot | no | clear uptrend, flat depth, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
