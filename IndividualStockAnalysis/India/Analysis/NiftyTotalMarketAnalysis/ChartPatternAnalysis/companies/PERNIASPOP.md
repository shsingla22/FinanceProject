# PERNIASPOP — PURPLE STYLE LABS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Ascending base: Ascending base forming for 26 sessions; pivot ₹575.00 is 6.0% above the last close ₹542.50.** Does not qualify — fails three pullbacks, market pullbacks.

![weekly chart with the general market](../charts/PERNIASPOP.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 891). It ranks 891 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -4.6%, Nifty 500 +4.6%, Nifty Microcap 250 -5.5%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-09-07 (0.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.27x the average day of the 10 weeks before them — heavier — week by week 0.32x → 1.18x → 2.11x (rising), while the price went +11.2%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (85,669 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 27,258 | 0.32x | -1.0% |
| 2026-12-04 | 5 | 101,227 | 1.18x | +0.1% |
| 2026-12-11 | 5 | 181,088 | 2.11x | +12.1% |
| **The 3 weeks** | 14 | 108,615 | **1.27x** | **+11.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹542.50 | ₹588.90 | ₹453.80 | 7.9% | ₹505.25 | — | 72,011 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-11-05 | ₹525.00 |
| −14% | 2026-11-26 | ₹453.80 |
| high 2 | 2026-12-02 | ₹552.25 |
| −16% | 2026-12-04 | ₹461.65 |
| high 3 | 2026-12-10 | ₹575.00 |
| −8% | 2026-12-11 | ₹526.70 |
| Pivot | 2026-12-10 | ₹575.00 |
| Last close | 2026-12-11 | ₹542.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 40 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 40 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 5.5%; the stock's usual weekly range 9.1%); ranges 18.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 32.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04, 2026-12-11); 0 such down week(s) | ✅ pass |
| Ascending base · core | Three 10%–20% pullbacks. | 13.6% (2026-11-05 → 2026-11-26); 16.4% (2026-12-02 → 2026-12-04); 8.4% (2026-12-10 → 2026-12-11) | ❌ **fail** |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹453.80 → ₹461.65 → ₹526.70 | ✅ pass |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: +3.7%; +0.0%; +0.5% | ❌ **fail** |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | no breakout from another base in the six months before | ❌ **fail** |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 5.0 weeks | ❌ **fail** |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.6% down from the top, 0.7 months from the start (2026-11-05) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.2 weeks, 2026-11-05 to 2026-12-11 — a square box (4–7 weeks, 13.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 101 (first third = 100); +5.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | under six months of RS history | — n/a |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Breakout on 2026-12-09 over the pivot ₹552.25 on volume +237.1% vs normal; last close ₹542.50, -1.8% from the pivot | no | flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
