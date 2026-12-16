# SAIL — Steel Authority of India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-02-06 over the pivot ₹160.00 on volume +52.1% vs normal; last close ₹155.99, -2.5% from the pivot (the same base also meets the ascending base rules).** Qualifies — every core rule passes.

**§11:** -2.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SAIL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +20.8%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-07-06 (31.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.57x the average day of the 10 weeks before them — heavier — week by week 0.55x → 2.65x → 1.44x (mixed), while the price went -4.9%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (16,500,723 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 9,015,007 | 0.55x | -2.9% |
| 2026-12-11 | 5 | 43,707,198 | 2.65x | -1.4% |
| 2026-12-15 (in progress) | 2 | 23,775,159 | 1.44x | -0.6% |
| **The 3 weeks** | 12 | 25,930,112 | **1.57x** | **-4.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹155.99 | ₹209.70 | ₹124.00 | 25.6% | ₹164.38 | ₹173.63 | 18,235,477 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-12-30 | ₹141.02 |
| top +8% | 2026-01-05 | ₹151.25 |
| 2nd base low | 2026-02-02 | ₹141.30 |
| Pivot | 2026-01-29 | ₹160.00 |
| Breakout | 2026-02-06 | ₹160.52 |
| Last close | 2026-12-15 | ₹155.99 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-11-13): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-11-13): up 47.2% from ₹99.15 (2025-02-12) to ₹145.90 (2025-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 6.6%, 6.3%, 8.5%, 12.2%, 12.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-16) traded 59.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-01-02); 1 such down week(s) (2026-02-01) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2025-12-30 over ₹139.65 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.3% over that pivot, to ₹151.25 on 2026-01-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹141.30 is 1.2% above the first base's pivot ₹139.65 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 23 sessions (4.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-02-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-02-06 the stock closed at a 52-week high; the Nifty 500 stood 2.8% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +52.1% against the 50-day average on 2026-02-06 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹160.52, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.6% down from the top, 0.9 months from the start (2026-01-05) to the low (2026-02-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-01-05 to 2026-02-05 — a square box (4–7 weeks, 6.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-01-09, 2026-02-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 105 then 108 (first third = 100); +9.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-02-05) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-02-05: the stock +26.3%, the Nifty 500 +2.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +21.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-14 | Right side of the W forming for 148 sessions; pivot ₹200.96 is 28.8% above the last close ₹155.99 | no | vs market, base length, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-08-28 | Right side of the W forming for 74 sessions; pivot ₹191.36 is 22.7% above the last close ₹155.99 | no | rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-12 | Flat base forming for 23 sessions; pivot ₹181.20 is 16.2% above the last close ₹155.99 | no | clear uptrend, flat length, flat depth, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-04-28 | Breakout on 2026-05-13 over the pivot ₹190.50 on volume +570.8% vs normal; last close ₹155.99, -18.1% from the pivot — since fallen below the base's last low | no | second length, market new lows, consolidation, rs in base |
| Flat base | 2026-03-02 | Breakout on 2026-04-17 over the pivot ₹172.07 on volume +2.0% vs normal; last close ₹155.99, -9.3% from the pivot | no | flat depth, breakout volume |
| Double bottom | 2026-03-02 | Breakout on 2026-04-06 over the pivot ₹158.54 on volume +5.2% vs normal; last close ₹155.99, -1.6% from the pivot | no | base length, breakout volume, consolidation |
| Base on top of base | 2025-11-10 | Breakout on 2025-12-31 over the pivot ₹145.90 on volume +235.6% vs normal; last close ₹155.99, +6.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows |
| Double bottom | 2025-11-13 | Breakout on 2025-12-30 over the pivot ₹139.65 on volume +109.4% vs normal; last close ₹155.99, +11.7% from the pivot | no | vs market, base length, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
