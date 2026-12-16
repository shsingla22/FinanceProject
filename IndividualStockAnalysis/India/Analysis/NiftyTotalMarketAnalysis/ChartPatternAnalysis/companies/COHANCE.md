# COHANCE — Cohance Lifesciences Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-03 over the pivot ₹520.00 on volume +1254.0% vs normal; last close ₹545.75, +5.0% from the pivot (the same base also meets the base on top of base and base on top of base and flat base rules).** Does not qualify — fails clear uptrend, on top, three bottoms.

**§11:** +5.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/COHANCE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +2.0%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-03-09 (6.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹266.70 on 2026-03-09, with the Nifty 500 in a correction, and is +104.6% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.66x the average day of the 10 weeks before them — heavier — week by week 3.49x → 2.19x → 1.75x (falling), while the price went +9.7%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,287,265 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 4,495,689 | 3.49x | +3.6% |
| 2026-12-11 | 5 | 2,822,853 | 2.19x | +11.2% |
| 2026-12-15 (in progress) | 2 | 2,250,996 | 1.75x | -4.8% |
| **The 3 weeks** | 12 | 3,424,559 | **2.66x** | **+9.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹545.75 | ₹585.15 | ₹266.70 | 6.7% | ₹485.31 | ₹456.09 | 1,700,599 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-20 | ₹475.55 |
| top +2% | 2026-08-20 | ₹484.00 |
| 2nd base low | 2026-11-08 | ₹415.00 |
| Pivot | 2026-11-25 | ₹520.00 |
| Breakout | 2026-12-03 | ₹520.45 |
| Last close | 2026-12-15 | ₹545.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-17): the left peak is 57.7% under the year's high ₹1,121.15 (2025-07-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-17): up 77.6% from ₹266.70 (2026-03-09) to ₹473.70 (2026-07-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.3%; the stock's usual weekly range 8.9%); ranges 11.5%, 9.8%, 10.2%, 4.4%, 13.0%, 10.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 43.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-21, 2026-09-25, 2026-11-27, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-08-20 over ₹474.70 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.0% over that pivot, to ₹484.00 on 2026-08-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹415.00 is 12.6% under the first base's pivot ₹474.70 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 71 sessions (14.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-03 the stock did not close at a 52-week high; the Nifty 500 stood 1.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +1254.0% against the 50-day average on 2026-12-03 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹520.45, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.3% down from the top, 2.6 months from the start (2026-08-20) to the low (2026-11-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 14.2 weeks, 2026-08-20 to 2026-12-02 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 3 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18, 2026-10-16, 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ❌ **fail** |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 105 then 101 (first third = 100); +2.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 45.3% over 11 weeks (2025-12-19 → 2026-03-06) and has improved for 39 weeks since; still 11.1% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-02: the stock +13.3%, the Nifty 500 +6.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-20 | Breakout on 2026-10-29 over the pivot ₹476.50 on volume +26.3% vs normal; last close ₹545.75, +14.5% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Cup with handle | 2026-09-21 | Breakout on 2026-10-27 over the pivot ₹471.55 on volume +2.1% vs normal; last close ₹545.75, +15.7% from the pivot | no | clear uptrend, depth, rounded, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2026-09-21 | Breakout on 2026-10-27 over the pivot ₹471.55 on volume +2.1% vs normal; last close ₹545.75, +15.7% from the pivot | no | clear uptrend, depth, base length, upper half, above 10wk, breakout volume |
| Cup with handle | 2026-07-17 | Breakout on 2026-08-20 over the pivot ₹474.70 on volume +359.6% vs normal; last close ₹545.75, +15.0% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, rs recovery |
| Double bottom | 2026-06-23 | Breakout on 2026-08-20 over the pivot ₹474.70 on volume +359.6% vs normal; last close ₹545.75, +15.0% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
