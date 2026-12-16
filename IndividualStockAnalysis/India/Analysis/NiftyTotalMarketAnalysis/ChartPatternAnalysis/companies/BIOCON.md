# BIOCON — Biocon Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-05-15 over the pivot ₹424.95 on volume +97.4% vs normal; last close ₹421.00, -0.9% from the pivot.** Qualifies — every core rule passes.

**§11:** -0.9% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BIOCON.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +9.7%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-04-07 (22.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.86x the average day of the 10 weeks before them — heavier — week by week 1.76x → 1.84x → 2.17x (rising), while the price went +16.3%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,031,047 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 5,340,102 | 1.76x | +4.1% |
| 2026-12-11 | 5 | 5,584,218 | 1.84x | +7.9% |
| 2026-12-15 (in progress) | 2 | 6,572,908 | 2.17x | +3.5% |
| **The 3 weeks** | 12 | 5,647,285 | **1.86x** | **+16.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹421.00 | ₹447.15 | ₹318.40 | 5.9% | ₹368.70 | ₹395.52 | 3,725,218 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-10-30 | ₹376.60 |
| top +13% | 2025-11-13 | ₹423.10 |
| 2nd base low | 2026-04-07 | ₹337.70 |
| Pivot | 2025-11-18 | ₹424.95 |
| Breakout | 2026-05-15 | ₹430.10 |
| Last close | 2026-12-15 | ₹421.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-07-18): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-07-18): up 39.5% from ₹291.00 (2025-03-03) to ₹406.00 (2025-07-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 6.7%, 5.8%, 4.7%, 4.9%, 9.8%, 14.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-24) traded 56.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2025-11-14, 2026-05-15); 3 such down week(s) (2025-11-21, 2025-12-05, 2026-04-10) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2025-10-30 over ₹373.85 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.2% over that pivot, to ₹423.10 on 2025-11-13 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹337.70 is 9.7% under the first base's pivot ₹373.85 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 123 sessions (24.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 13 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-05-15 the stock closed at a 52-week high; the Nifty 500 stood 6.5% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +97.4% against the 50-day average on 2026-05-15 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹430.10, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 20.2% down from the top, 4.8 months from the start (2025-11-13) to the low (2026-04-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 24.6 weeks, 2025-11-13 to 2026-05-14 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2025-12-05); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-01-23, 2026-04-02), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | a head-and-shoulders bottom: shoulders 2026-03-04 ₹375.35 and 2026-05-11 ₹371.75, head 2026-04-07 ₹337.70 | ❌ **fail** |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 100 (first third = 100); +7.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-05-14) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-05-14: the stock +10.1%, the Nifty 500 -3.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +10.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-09 | Breakout on 2026-12-03 over the pivot ₹375.45 on volume +89.8% vs normal; last close ₹421.00, +12.1% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-05-26 | Breakout on 2026-07-14 over the pivot ₹432.15 on volume +1819.6% vs normal; last close ₹421.00, -2.6% from the pivot | no | depth, vs market, base length, rs in base |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
