# VESUVIUS — VESUVIUS INDIA LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-02-20 over the pivot ₹537.00 on volume +20633.1% vs normal; last close ₹359.90, -33.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, on top, rs recovery, rs outperform.

**§11:** -33.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/VESUVIUS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 657). Its size segment is the Nifty Microcap 250. Over the last year: the stock -24.9%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2002-10-04 (24.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.82x the average day of the 10 weeks before them — about the same — week by week 0.28x → 0.97x → 1.55x (rising), while the price went -6.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (801,126 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 222,645 | 0.28x | -2.3% |
| 2026-12-04 | 5 | 776,329 | 0.97x | -4.1% |
| 2026-12-08 (in progress) | 2 | 1,241,056 | 1.55x | +0.3% |
| **The 3 weeks** | 11 | 659,485 | **0.82x** | **-6.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹359.90 | ₹607.90 | ₹338.00 | 40.8% | ₹378.91 | ₹421.79 | 874,596 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-11-03 | ₹503.55 |
| top +7% | 2025-11-03 | ₹535.00 |
| 2nd base low | 2026-01-21 | ₹436.65 |
| Pivot | 2026-02-10 | ₹537.00 |
| Breakout | 2026-02-20 | ₹556.55 |
| Last close | 2026-12-08 | ₹359.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-09-19): the left peak is 15.6% under the year's high ₹646.00 (2025-06-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-09-19): up 53.0% from ₹356.13 (2025-02-19) to ₹545.00 (2025-09-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 4.7%, 6.1%, 15.0%, 11.9%, 8.9%, 21.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-19) traded 65.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-20); 1 such down week(s) (2026-02-13) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2025-11-03 over ₹498.30 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.4% over that pivot, to ₹535.00 on 2025-11-03 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹436.65 is 12.4% under the first base's pivot ₹498.30 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 76 sessions (15.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-02-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-02-20 the stock did not close at a 52-week high; the Nifty 500 stood 2.9% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +20633.1% against the 50-day average on 2026-02-20 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹556.55, +3.6% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.4% down from the top, 2.6 months from the start (2025-11-03) to the low (2026-01-21) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.2 weeks, 2025-11-03 to 2026-02-19 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2025-12-19), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 105 (first third = 100); +7.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.7% over 32 weeks (2025-06-06 → 2026-01-16) and has improved for 5 weeks since; still 14.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-02-19: the stock -1.1%, the Nifty 500 +1.0% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +13.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2025-11-03 | Breakout on 2026-02-10 over the pivot ₹520.00 on volume +455.5% vs normal; last close ₹359.90, -30.8% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, shakeout, upper half, above 10wk, no wedge, handle drop, rs recovery, rs outperform |
| Double bottom | 2025-11-03 | Breakout on 2026-01-30 over the pivot ₹491.85 on volume +1.6% vs normal; last close ₹359.90, -26.8% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, upper half, above 10wk, breakout volume, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
