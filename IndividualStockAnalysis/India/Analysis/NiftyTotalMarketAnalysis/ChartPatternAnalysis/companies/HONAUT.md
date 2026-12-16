# HONAUT — Honeywell Automation India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-06-18 over the pivot ₹37,150.00 on volume -51.2% vs normal; last close ₹28,400.00, -23.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery.

**§11:** -23.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/HONAUT.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -16.9%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-07-18 (23.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.72x the average day of the 10 weeks before them — lighter — week by week 1.06x → 0.41x → 0.63x (mixed), while the price went -2.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (4,473 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 4,742 | 1.06x | -0.2% |
| 2026-12-11 | 5 | 1,817 | 0.41x | -0.7% |
| 2026-12-15 (in progress) | 2 | 2,820 | 0.63x | -1.7% |
| **The 3 weeks** | 12 | 3,203 | **0.72x** | **-2.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹28,400.00 | ₹41,495.00 | ₹26,220.00 | 31.6% | ₹30,023.50 | ₹34,319.17 | 3,909 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-05-21 | ₹34,965.00 |
| top +8% | 2026-05-21 | ₹35,735.00 |
| 2nd base low | 2026-05-25 | ₹34,000.00 |
| Pivot | 2026-06-17 | ₹37,150.00 |
| Breakout | 2026-06-18 | ₹37,170.00 |
| Last close | 2026-12-15 | ₹28,400.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-03): the left peak is 16.6% under the year's high ₹41,542.55 (2025-01-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-03): up 13.3% from ₹30,590.00 (2026-01-28) to ₹34,645.00 (2026-02-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.0%; the stock's usual weekly range 4.9%); ranges 23.7%, 7.0%, 5.6%, 6.6%, 5.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 41.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-22); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-05-21 over ₹33,100.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.0% over that pivot, to ₹35,735.00 on 2026-05-21 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹34,000.00 is 2.7% above the first base's pivot ₹33,100.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 19 sessions (3.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-06-18 the stock did not close at a 52-week high; the Nifty 500 stood 3.7% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -51.2% against the 50-day average on 2026-06-18 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹37,170.00, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 4.9% down from the top, 0.1 months from the start (2026-05-21) to the low (2026-05-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-05-21 to 2026-06-17 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-05-22, 2026-06-12), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 101 (first third = 100); +0.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.5% over 40 weeks (2025-07-04 → 2026-04-10) and has improved for 10 weeks since; still 9.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-06-17: the stock +6.8%, the Nifty 500 -1.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +20.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-02-03 | Breakout on 2026-05-21 over the pivot ₹33,100.00 on volume +2507.2% vs normal; last close ₹28,400.00, -14.2% from the pivot | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Flat base | 2026-04-20 | Breakout on 2026-05-21 over the pivot ₹33,100.00 on volume +2507.2% vs normal; last close ₹28,400.00, -14.2% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, sideways, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
