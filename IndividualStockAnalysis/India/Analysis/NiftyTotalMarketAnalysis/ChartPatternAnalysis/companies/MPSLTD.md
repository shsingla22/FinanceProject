# MPSLTD — MPS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Saucer with handle: Breakout on 2026-08-05 over the pivot ₹2,800.00 on volume -4.9% vs normal; last close ₹2,023.50, -27.7% from the pivot — since fallen below the base's last low.** Does not qualify — fails saucer shallow, vs market, shakeout, no wedge, breakout volume, wide loose, heavy selling.

**§11:** -27.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MPSLTD.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 877). It ranks 877 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -4.1%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2002-01-21 (24.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.75x the average day of the 10 weeks before them — heavier — week by week 1.31x → 2.53x → 0.91x (mixed), while the price went -3.5%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (16,475 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 21,638 | 1.31x | -5.7% |
| 2026-12-11 | 5 | 41,635 | 2.53x | +4.9% |
| 2026-12-15 (in progress) | 2 | 15,072 | 0.91x | -2.4% |
| **The 3 weeks** | 12 | 28,876 | **1.75x** | **-3.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,023.50 | ₹2,979.00 | ₹1,336.10 | 32.1% | ₹2,202.86 | ₹2,319.82 | 19,854 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,975.00 | 2025-07-15 | ₹2,975.00 |
| saucer low −55% ₹1,336.10 | 2026-03-09 | ₹1,336.10 |
| Pivot | 2026-07-24 | ₹2,800.00 |
| Breakout | 2026-08-05 | ₹2,873.70 |
| Last close | 2026-12-15 | ₹2,023.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.4% under the year's high ₹3,079.00 (2025-03-24); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 69.6% from ₹1,754.20 (2025-01-13) to ₹2,975.00 (2025-07-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 6.0%; the stock's usual weekly range 9.9%); ranges 27.1%, 7.4%, 10.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-30) traded 28.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-15, 2026-07-10, 2026-07-24); 0 such down week(s) | ✅ pass |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 12.7 months, 2025-07-15 to 2026-08-05 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 55.1% from the left peak ₹2,975.00 (2025-07-15) to the low ₹1,336.10 (2026-03-09) | ❌ **fail** |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 23 of the saucer's 54 weekly closes (42.6%) in its lower third (≤ ₹1,882.40) | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 55.1% against the Nifty 500's 8.5% over the same weeks: 6.5x | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-07-24 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,570.00 on 2026-07-28, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 79.8% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,570.00 against the base's midpoint ₹2,155.55 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,570.00 against the 10-week average ₹2,046.10 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.2% from the pivot ₹2,800.00 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,800.00 is 5.9% below the left peak ₹2,975.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -4.9% against the 50-day average on 2026-08-05 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,873.70, +2.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 55.1% down from the top, 7.8 months from the start (2025-07-15) to the low (2026-03-09) — too deep and too long | ❌ **fail** |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 52.2 weeks, 2025-07-15 to 2026-08-04 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 5 down week(s) on 2x+ the 10-week average volume (2025-11-21, 2026-01-09, 2026-02-06, 2026-02-13); 4 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-02-06), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 79 then 89 (first third = 100); +9.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.8% under its 52-week high (2026-07-24) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-04: the stock +49.6%, the Nifty 500 +2.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +46.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-04-16 | Breakout on 2026-07-06 over the pivot ₹1,979.90 on volume +837.7% vs normal; last close ₹2,023.50, +2.2% from the pivot | no | clear uptrend, vs market, rounded, base length, above 10wk, no wedge, handle drop, rs recovery, rs outperform |
| Flat base | 2026-04-16 | Breakout on 2026-07-06 over the pivot ₹1,979.90 on volume +837.7% vs normal; last close ₹2,023.50, +2.2% from the pivot | no | clear uptrend, flat depth, sideways, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
