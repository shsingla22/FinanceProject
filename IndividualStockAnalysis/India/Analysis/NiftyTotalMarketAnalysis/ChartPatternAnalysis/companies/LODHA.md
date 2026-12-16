# LODHA — Lodha Developers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-28 over the pivot ₹1,225.20 on volume +336.9% vs normal; last close ₹1,248.00, +1.9% from the pivot.** Does not qualify — fails clear uptrend, short advance, second length, market new lows, consolidation, rs recovery.

**§11:** +1.9% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/LODHA.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +16.0%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-04-19 (5.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹650.80 on 2026-04-02, with the Nifty 500 in a correction, and is +91.8% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.23x the average day of the 10 weeks before them — about the same — week by week 1.52x → 0.76x → 1.70x (mixed), while the price went -0.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,599,861 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 2,426,365 | 1.52x | -0.6% |
| 2026-12-11 | 5 | 1,218,920 | 0.76x | -3.1% |
| 2026-12-15 (in progress) | 2 | 2,713,884 | 1.70x | +3.5% |
| **The 3 weeks** | 12 | 1,971,183 | **1.23x** | **-0.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,248.00 | ₹1,344.95 | ₹650.80 | 7.2% | ₹1,162.08 | ₹1,129.01 | 1,613,491 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-01 | ₹992.30 |
| top +26% | 2026-07-10 | ₹1,225.20 |
| 2nd base low | 2026-07-24 | ₹1,124.00 |
| Pivot | 2026-07-10 | ₹1,225.20 |
| Breakout | 2026-07-28 | ₹1,301.40 |
| Last close | 2026-12-15 | ₹1,248.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-08): the left peak is 36.3% under the year's high ₹1,531.00 (2025-06-09) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-08): up 49.8% from ₹650.80 (2026-04-02) to ₹974.90 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 14.4%, 6.4%, 7.1%, 15.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 42.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03, 2026-07-10, 2026-07-31); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-07-01 over ₹969.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +26.4% over that pivot, to ₹1,225.20 on 2026-07-10 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,124.00 is 16.0% above the first base's pivot ₹969.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-28 the stock did not close at a 52-week high; the Nifty 500 stood 4.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +336.9% against the 50-day average on 2026-07-28 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,301.40, +6.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.3% down from the top, 0.5 months from the start (2026-07-10) to the low (2026-07-24) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.4 weeks, 2026-07-10 to 2026-07-27 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-10), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 100 (first third = 100); -1.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 39.4% over 32 weeks (2025-08-22 → 2026-04-02) and has improved for 17 weeks since; still 5.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-27: the stock +22.4%, the Nifty 500 +0.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +30.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-08 | Breakout on 2026-07-01 over the pivot ₹969.00 on volume +17.6% vs normal; last close ₹1,248.00, +28.8% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, rs recovery, rs outperform |
| Ascending base | 2026-03-11 | Breakout on 2026-07-01 over the pivot ₹974.90 on volume +17.6% vs normal; last close ₹1,248.00, +28.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three pullbacks, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
