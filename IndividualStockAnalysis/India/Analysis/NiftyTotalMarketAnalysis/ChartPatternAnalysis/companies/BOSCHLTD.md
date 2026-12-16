# BOSCHLTD — Bosch Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-04 over the pivot ₹50,500.00 on volume +77.3% vs normal; last close ₹58,000.00, +14.9% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** +14.8% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BOSCHLTD.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +57.7%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-05-12 (23.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.74x the average day of the 10 weeks before them — heavier — week by week 3.24x → 2.27x → 2.62x (mixed), while the price went +18.0%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (27,698 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 89,861 | 3.24x | +9.8% |
| 2026-12-11 | 5 | 62,990 | 2.27x | +5.4% |
| 2026-12-15 (in progress) | 2 | 72,645 | 2.62x | +1.9% |
| **The 3 weeks** | 12 | 75,796 | **2.74x** | **+18.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹58,000.00 | ₹58,900.00 | ₹28,610.00 | 1.5% | ₹50,446.00 | ₹45,726.50 | 40,173 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-11 | ₹45,185.00 |
| top +15% | 2026-08-31 | ₹50,000.00 |
| 2nd base low | 2026-10-09 | ₹42,675.00 |
| Pivot | 2026-11-03 | ₹50,500.00 |
| Breakout | 2026-11-04 | ₹50,925.00 |
| Last close | 2026-12-15 | ₹58,000.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-03): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-03): up 48.8% from ₹28,610.00 (2026-03-30) to ₹42,565.00 (2026-07-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.1%); ranges 7.9%, 7.6%, 5.2%, 4.6%, 8.6%, 10.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 39.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-08-11 over ₹43,650.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.5% over that pivot, to ₹50,000.00 on 2026-08-31 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹42,675.00 is 2.2% under the first base's pivot ₹43,650.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 44 sessions (8.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-04 the stock closed at a 52-week high; the Nifty 500 stood 5.5% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +77.3% against the 50-day average on 2026-11-04 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹50,925.00, +0.8% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.6% down from the top, 1.3 months from the start (2026-08-31) to the low (2026-10-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.8 weeks, 2026-08-31 to 2026-11-03 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 103 (first third = 100); +9.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-11-03) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-03: the stock +38.5%, the Nifty 500 -1.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-05 | Breakout on 2026-11-30 over the pivot ₹52,475.00 on volume +774.4% vs normal; last close ₹58,000.00, +10.5% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |
| Base on top of base | 2026-07-03 | Breakout on 2026-08-11 over the pivot ₹43,650.00 on volume +307.0% vs normal; last close ₹58,000.00, +32.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Flat base | 2026-04-22 | Breakout on 2026-06-12 over the pivot ₹38,855.00 on volume +60.4% vs normal; last close ₹58,000.00, +49.3% from the pivot | no | clear uptrend, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
