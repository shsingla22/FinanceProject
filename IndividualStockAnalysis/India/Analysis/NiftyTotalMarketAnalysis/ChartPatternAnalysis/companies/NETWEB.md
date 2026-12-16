# NETWEB — Netweb Technologies India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-04-22 over the pivot ₹3,997.90 on volume +28.3% vs normal; last close ₹4,410.70, +10.3% from the pivot.** Does not qualify — fails clear uptrend, on top, breakout volume, consolidation.

**§11:** +10.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/NETWEB.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +41.0%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-07-27 (3.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.58x the average day of the 10 weeks before them — lighter — week by week 0.80x → 0.48x → 0.30x (falling), while the price went +6.8%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,341,088 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,074,320 | 0.80x | +6.6% |
| 2026-12-11 | 5 | 644,380 | 0.48x | -0.7% |
| 2026-12-15 (in progress) | 2 | 395,736 | 0.30x | +0.9% |
| **The 3 weeks** | 12 | 782,081 | **0.58x** | **+6.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,410.70 | ₹5,813.00 | ₹2,942.40 | 24.1% | ₹4,277.62 | ₹4,596.78 | 1,308,170 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-02-19 | ₹3,527.90 |
| top +15% | 2026-02-27 | ₹3,994.40 |
| 2nd base low | 2026-03-09 | ₹3,030.10 |
| Pivot | 2026-04-21 | ₹3,997.90 |
| Breakout | 2026-04-22 | ₹4,019.60 |
| Last close | 2026-12-15 | ₹4,410.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-01-19): the left peak is 16.2% under the year's high ₹4,479.00 (2025-10-08) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-01-19): up 199.9% from ₹1,251.55 (2025-04-07) to ₹3,753.00 (2026-01-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.6%; the stock's usual weekly range 11.0%); ranges 7.5%, 7.5%, 5.8%, 9.9%, 16.7%, 10.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 25.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-20, 2026-02-27); 1 such down week(s) (2026-03-06) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-02-19 over ₹3,480.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.8% over that pivot, to ₹3,994.40 on 2026-02-27 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,030.10 is 12.9% under the first base's pivot ₹3,480.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 33 sessions (6.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-04-22 the stock did not close at a 52-week high; the Nifty 500 stood 4.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +28.3% against the 50-day average on 2026-04-22 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,019.60, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.1% down from the top, 0.3 months from the start (2026-02-27) to the low (2026-03-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.6 weeks, 2026-02-27 to 2026-04-21 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-03-06), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 106 (first third = 100); +1.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 33.0% over 13 weeks (2025-10-03 → 2026-01-02) and has improved for 16 weeks since; still 9.5% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-04-21: the stock +0.7%, the Nifty 500 -0.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +14.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-01-19 | Breakout on 2026-02-27 over the pivot ₹3,751.00 on volume +299.5% vs normal; last close ₹4,410.70, +17.6% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, no wedge, consolidation, rs recovery |
| Double bottom | 2025-10-08 | Breakout on 2026-02-27 over the pivot ₹3,753.00 on volume +299.5% vs normal; last close ₹4,410.70, +17.5% from the pivot | no | vs market, second bottom, middle, rs recovery |
| Flat base | 2025-12-16 | Breakout on 2026-02-27 over the pivot ₹3,753.00 on volume +299.5% vs normal; last close ₹4,410.70, +17.5% from the pivot | no | clear uptrend, flat depth, three bottoms, rs recovery |
| Double bottom | 2026-01-19 | Breakout on 2026-02-19 over the pivot ₹3,480.00 on volume +454.9% vs normal; last close ₹4,410.70, +26.7% from the pivot | no | clear uptrend, vs market, base length, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
