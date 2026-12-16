# LGBBROSLTD — LG BALAKRISHNAN & BROS

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-02-11 over the pivot ₹1,975.00 on volume +510.3% vs normal; last close ₹1,579.10, -20.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** -20.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/LGBBROSLTD.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 794). It ranks 794 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -17.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-03-30 (16.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.17x the average day of the 10 weeks before them — about the same — week by week 1.61x → 0.60x → 1.48x (mixed), while the price went -3.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (21,643 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 34,938 | 1.61x | -5.2% |
| 2026-12-11 | 5 | 12,936 | 0.60x | -1.8% |
| 2026-12-15 (in progress) | 2 | 31,991 | 1.48x | +3.2% |
| **The 3 weeks** | 12 | 25,279 | **1.17x** | **-3.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,579.10 | ₹2,048.00 | ₹1,445.00 | 22.9% | ₹1,633.65 | ₹1,621.01 | 21,831 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-11-03 | ₹1,615.00 |
| top +19% | 2025-11-10 | ₹1,905.90 |
| 2nd base low | 2026-01-21 | ₹1,620.00 |
| Pivot | 2025-11-25 | ₹1,975.00 |
| Breakout | 2026-02-11 | ₹2,004.90 |
| Last close | 2026-12-15 | ₹1,579.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-09-23): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-09-23): up 35.5% from ₹1,081.00 (2025-04-09) to ₹1,465.00 (2025-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 7.8%, 8.2%, 11.7%, 6.4%, 16.5%, 15.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-01) traded 43.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2025-11-07, 2026-02-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2025-11-03 over ₹1,600.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +19.1% over that pivot, to ₹1,905.90 on 2025-11-10 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,620.00 is 1.2% above the first base's pivot ₹1,600.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 65 sessions (13.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-02-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-02-11 the stock closed at a 52-week high; the Nifty 500 stood 1.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +510.3% against the 50-day average on 2026-02-11 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,004.90, +1.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.0% down from the top, 2.4 months from the start (2025-11-10) to the low (2026-01-21) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.0 weeks, 2025-11-10 to 2026-02-10 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-01-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 98 (first third = 100); +2.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.3% under its 52-week high (2025-11-28) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-02-10: the stock +49.1%, the Nifty 500 +4.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-04-30 | Right side of the W forming for 157 sessions; pivot ₹1,800.00 is 14.0% above the last close ₹1,579.10 | no | vs market, base length, second bottom, rs recovery, rs outperform |
| Double bottom | 2026-10-27 | Right side of the W forming for 35 sessions; pivot ₹1,665.00 is 5.4% above the last close ₹1,579.10 | no | clear uptrend, vs market, base length, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-08-26 | Second base forming for 76 sessions; pivot ₹1,800.00 is 14.0% above the last close ₹1,579.10 (the same base also meets the flat base rules) | no | clear uptrend, rs in base, rs recovery, rs outperform |
| Flat base | 2026-07-03 | Breakout on 2026-08-26 over the pivot ₹1,629.20 on volume +275.0% vs normal; last close ₹1,579.10, -3.1% from the pivot | no | clear uptrend, rs recovery, rs outperform |
| Double bottom | 2025-11-25 | Breakout on 2026-02-11 over the pivot ₹1,953.00 on volume +510.3% vs normal; last close ₹1,579.10, -19.1% from the pivot — since fallen below the base's last low | no | depth, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
