# FEDFINA — Fedbank Financial Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-12 over the pivot ₹163.08 on volume +5.0% vs normal; last close ₹131.66, -19.3% from the pivot — since fallen below the base's last low.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation, rs in base, rs outperform.

**§11:** -19.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/FEDFINA.png)

**The market around it.** It ranks 786 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -11.0%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-11-30 (3.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.60x the average day of the 10 weeks before them — heavier — week by week 1.61x → 1.43x → 2.01x (mixed), while the price went -7.2%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,067,067 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,720,974 | 1.61x | -2.3% |
| 2026-12-04 | 5 | 1,529,765 | 1.43x | -7.5% |
| 2026-12-08 (in progress) | 2 | 2,143,570 | 2.01x | +2.7% |
| **The 3 weeks** | 11 | 1,710,896 | **1.60x** | **-7.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹131.66 | ₹178.48 | ₹119.07 | 26.2% | ₹145.86 | ₹152.00 | 1,246,592 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹165.10 | 2026-10-19 | ₹165.10 |
| cup low −14% ₹142.30 | 2026-10-30 | ₹142.30 |
| Pivot | 2026-11-05 | ₹163.08 |
| Breakout | 2026-11-12 | ₹164.06 |
| Last close | 2026-12-08 | ₹131.66 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.5% under the year's high ₹178.48 (2026-01-14); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.7% from ₹119.07 (2026-03-09) to ₹165.10 (2026-10-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 13.2%, 6.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 85.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.8% from the left peak ₹165.10 (2026-10-19) to the low ₹142.30 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.8% against the Nifty 500's 2.8% over the same weeks: 5.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 3 weekly closes (66.7%) in its lower third (≤ ₹149.90) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-10-19 to 2026-11-12 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹152.81 on 2026-11-06, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 37.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹152.81 against the base's midpoint ₹153.70 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹152.81 against the 10-week average ₹153.47 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.3% from the pivot ₹163.08 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹163.08 is 1.2% below the left peak ₹165.10 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +5.0% against the 50-day average on 2026-11-12 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹164.06, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.8% down from the top, 0.4 months from the start (2026-10-19) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-10-19 to 2026-11-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 99 (first third = 100); -4.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 8.1% under its 52-week high (2026-10-16) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-11: the stock +6.2%, the Nifty 500 +6.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-07 | Breakout on 2026-10-14 over the pivot ₹156.90 on volume +174.7% vs normal; last close ₹131.66, -16.1% from the pivot | no | base length, second bottom, consolidation, rs in base |
| Cup with handle | 2026-07-15 | Breakout on 2026-09-07 over the pivot ₹163.25 on volume +46.7% vs normal; last close ₹131.66, -19.4% from the pivot — since fallen below the base's last low | no | vs market, base length, upper half, above 10wk |
| Cup with handle | 2026-04-28 | Breakout on 2026-05-25 over the pivot ₹159.15 on volume +225.3% vs normal; last close ₹131.66, -17.3% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, rounded, base length, upper half, no wedge, consolidation |
| Double bottom | 2026-04-28 | Breakout on 2026-05-25 over the pivot ₹159.15 on volume +225.3% vs normal; last close ₹131.66, -17.3% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, consolidation |
| Flat base | 2026-04-28 | Breakout on 2026-05-25 over the pivot ₹161.09 on volume +225.3% vs normal; last close ₹131.66, -18.3% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, consolidation |
| Cup with handle | 2025-10-07 | Breakout on 2026-01-14 over the pivot ₹167.10 on volume +461.6% vs normal; last close ₹131.66, -21.2% from the pivot — since fallen below the base's last low | no | vs market |
| Flat base | 2025-12-01 | Breakout on 2026-01-01 over the pivot ₹153.00 on volume +75.1% vs normal; last close ₹131.66, -13.9% from the pivot — since fallen below the base's last low | no | flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
