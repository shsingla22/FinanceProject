# JUBLPHARMA — Jubilant Pharmova Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-11 over the pivot ₹1,091.85 on volume +488.7% vs normal; last close ₹1,129.00, +3.4% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, on top, rs in base, rs recovery.

**§11:** +3.4% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/JUBLPHARMA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +6.4%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-06-16 (23.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.49x the average day of the 10 weeks before them — heavier — week by week 0.32x → 2.65x → 1.52x (mixed), while the price went +19.4%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (237,551 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 76,119 | 0.32x | +0.7% |
| 2026-12-11 | 5 | 630,118 | 2.65x | +16.9% |
| 2026-12-15 (in progress) | 2 | 361,240 | 1.52x | +1.4% |
| **The 3 weeks** | 12 | 354,472 | **1.49x** | **+19.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,129.00 | ₹1,151.25 | ₹786.05 | 1.9% | ₹978.27 | ₹969.81 | 247,823 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-18 | ₹1,065.40 |
| top +4% | 2026-09-18 | ₹1,086.00 |
| 2nd base low | 2026-10-23 | ₹895.10 |
| Pivot | 2026-09-21 | ₹1,091.85 |
| Breakout | 2026-12-11 | ₹1,113.15 |
| Last close | 2026-12-15 | ₹1,129.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-01-07): the left peak is 11.2% under the year's high ₹1,248.00 (2025-07-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-01-07): up 38.1% from ₹802.00 (2025-04-07) to ₹1,107.80 (2026-01-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 3.9%, 6.8%, 9.3%, 3.9%, 3.3%, 18.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 29.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16, 2026-12-11); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a saucer with handle broke out on 2026-09-18 over ₹1,042.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.2% over that pivot, to ₹1,086.00 on 2026-09-18 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹895.10 is 14.1% under the first base's pivot ₹1,042.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 57 sessions (11.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-11 the stock closed at a 52-week high; the Nifty 500 stood 0.7% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +488.7% against the 50-day average on 2026-12-11 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,113.15, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.6% down from the top, 1.1 months from the start (2026-09-18) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.4 weeks, 2026-09-18 to 2026-12-10 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 90 (first third = 100); -4.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.1% over 8 weeks (2026-09-25 → 2026-11-20) and has improved for 3 weeks since; still 6.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-10: the stock +10.9%, the Nifty 500 +8.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-21 | Breakout on 2026-12-07 over the pivot ₹1,001.00 on volume +21.6% vs normal; last close ₹1,129.00, +12.8% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge, breakout volume, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-09-21 | Breakout on 2026-12-07 over the pivot ₹1,001.00 on volume +21.6% vs normal; last close ₹1,129.00, +12.8% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, rs in base, rs recovery, rs outperform |
| Saucer with handle | 2026-01-07 | Breakout on 2026-09-18 over the pivot ₹1,042.00 on volume +7.2% vs normal; last close ₹1,129.00, +8.3% from the pivot | no | clear uptrend, saucer shallow, vs market, handle length, upper half, above 10wk, handle drop, breakout volume |
| Flat base | 2026-05-11 | Breakout on 2026-09-18 over the pivot ₹1,042.00 on volume +7.2% vs normal; last close ₹1,129.00, +8.3% from the pivot | no | clear uptrend, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
