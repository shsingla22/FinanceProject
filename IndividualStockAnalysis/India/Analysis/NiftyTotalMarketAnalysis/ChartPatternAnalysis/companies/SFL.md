# SFL — Sheela Foam Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Saucer with handle: Breakout on 2026-06-08 over the pivot ₹659.00 on volume +297.0% vs normal; last close ₹556.45, -15.6% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, saucer shallow, vs market, upper half, rs recovery.

**§11:** -15.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SFL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -8.9%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-12-09 (10.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.35x the average day of the 10 weeks before them — lighter — week by week 0.43x → 0.30x → 0.31x (mixed), while the price went -7.2%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (208,567 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 89,302 | 0.43x | -3.8% |
| 2026-12-04 | 5 | 63,367 | 0.30x | -4.1% |
| 2026-12-08 (in progress) | 2 | 65,034 | 0.31x | +0.5% |
| **The 3 weeks** | 11 | 73,101 | **0.35x** | **-7.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹556.45 | ₹832.45 | ₹456.80 | 33.2% | ₹574.94 | ₹651.01 | 184,984 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹733.10 | 2025-11-04 | ₹733.10 |
| saucer low −38% ₹456.80 | 2026-03-30 | ₹456.80 |
| Pivot | 2026-05-22 | ₹659.00 |
| Breakout | 2026-06-08 | ₹671.35 |
| Last close | 2026-12-08 | ₹556.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.8% under the year's high ₹1,058.70 (2025-01-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.5% from ₹618.75 (2025-06-04) to ₹733.10 (2025-11-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 19.5%, 13.8%, 8.8%, 8.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-23) traded 29.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-15, 2026-05-22); 0 such down week(s) | ✅ pass |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 7.1 months, 2025-11-04 to 2026-06-08 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 37.7% from the left peak ₹733.10 (2025-11-04) to the low ₹456.80 (2026-03-30) | ❌ **fail** |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 12 of the saucer's 28 weekly closes (42.9%) in its lower third (≤ ₹548.90) | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 37.7% against the Nifty 500's 14.8% over the same weeks: 2.5x | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-05-22 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹590.65 on 2026-06-02, 0.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 78.3% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹590.65 against the base's midpoint ₹594.95 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹590.65 against the 10-week average ₹564.19 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.4% from the pivot ₹659.00 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹659.00 is 10.1% below the left peak ₹733.10 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +297.0% against the 50-day average on 2026-06-08 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹671.35, +1.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 37.7% down from the top, 4.8 months from the start (2025-11-04) to the low (2026-03-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 28.8 weeks, 2025-11-04 to 2026-06-05 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-01-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 100 (first third = 100); -1.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.3% over 45 weeks (2025-06-20 → 2026-04-30) and has improved for 5 weeks since; still 11.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-06-05: the stock +7.1%, the Nifty 500 -6.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +23.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-15 | Breakout on 2026-06-08 over the pivot ₹659.00 on volume +297.0% vs normal; last close ₹556.45, -15.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Ascending base | 2026-03-25 | Breakout on 2026-05-15 over the pivot ₹594.00 on volume +3624.6% vs normal; last close ₹556.45, -6.3% from the pivot | no | clear uptrend, prior uptrend, market pullbacks, rs recovery, rs outperform |
| Cup with handle | 2026-02-05 | Breakout on 2026-05-07 over the pivot ₹569.55 on volume +93.5% vs normal; last close ₹556.45, -2.3% from the pivot | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
