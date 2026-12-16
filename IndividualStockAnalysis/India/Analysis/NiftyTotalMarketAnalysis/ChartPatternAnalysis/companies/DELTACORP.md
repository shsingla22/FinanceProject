# DELTACORP — DELTA CORP LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Saucer with handle: Handle forming for 7 sessions; pivot ₹89.40 is 18.1% above the last close ₹75.73.** Does not qualify — fails clear uptrend, saucer shallow, vs market, above 10wk, handle drop, rs recovery.

![weekly chart with the general market](../charts/DELTACORP.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,167). It ranks 1,167 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +5.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-11-02 (19.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.40x the average day of the 10 weeks before them — heavier — week by week 1.91x → 1.36x → 0.23x (falling), while the price went +6.2%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (12,507,064 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 23,838,285 | 1.91x | +8.3% |
| 2026-12-11 | 5 | 17,053,768 | 1.36x | +3.1% |
| 2026-12-15 (in progress) | 2 | 2,873,449 | 0.23x | -4.9% |
| **The 3 weeks** | 12 | 17,517,264 | **1.40x** | **+6.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹75.73 | ₹89.40 | ₹48.30 | 15.3% | ₹77.08 | ₹68.85 | 11,275,086 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹86.40 | 2026-05-27 | ₹86.40 |
| saucer low −40% ₹51.66 | 2026-09-16 | ₹51.66 |
| Pivot | 2026-12-07 | ₹89.40 |
| Last close | 2026-12-15 | ₹75.73 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.6% under the year's high ₹98.80 (2025-08-20) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 78.9% from ₹48.30 (2026-03-30) to ₹86.40 (2026-05-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 14.3%, 14.9%, 11.5%, 17.6%, 16.0%, 9.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 10.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-25, 2026-10-09, 2026-12-04); 1 such down week(s) (2026-10-01) | ✅ pass |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 6.6 months, 2026-05-27 to 2026-12-15 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 40.2% from the left peak ₹86.40 (2026-05-27) to the low ₹51.66 (2026-09-16) | ❌ **fail** |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 8 of the saucer's 18 weekly closes (44.4%) in its lower third (≤ ₹63.24) | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 40.2% against the Nifty 500's 5.6% over the same weeks: 7.2x | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-12-07 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹75.24 on 2026-12-15, 1.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 31.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹75.24 against the base's midpoint ₹69.03 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹75.24 against the 10-week average ₹77.08 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 15.8% from the pivot ₹89.40 (a big base: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹89.40 is -3.5% ABOVE the left peak ₹86.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 40.2% down from the top, 3.7 months from the start (2026-05-27) to the low (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 27.8 weeks, 2026-05-27 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-01); 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-21), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 117 (first third = 100); +1.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.9% over 7 weeks (2026-10-09 → 2026-11-27) and has improved for 3 weeks since; still 15.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +16.0%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-06 | Right side of the W forming for 49 sessions; pivot ₹89.40 is 18.1% above the last close ₹75.73 | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk, handle drop, three bottoms, rs in base, rs recovery |
| Flat base | 2026-11-11 | Flat base forming for 24 sessions; pivot ₹89.40 is 18.1% above the last close ₹75.73 | no | flat length, flat depth, consolidation, rs recovery |
| Cup with handle | 2026-11-11 | Breakout on 2026-12-07 over the pivot ₹85.60 on volume +327.2% vs normal; last close ₹75.73, -11.5% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
