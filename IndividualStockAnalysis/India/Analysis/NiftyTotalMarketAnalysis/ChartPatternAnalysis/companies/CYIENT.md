# CYIENT — Cyient Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-03 over the pivot ₹1,277.00 on volume +474.9% vs normal; last close ₹1,421.20, +11.3% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, on top, market new lows, consolidation.

**§11:** +11.3% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/CYIENT.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +20.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-09-30 (28.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.01x the average day of the 10 weeks before them — about the same — week by week 0.27x → 1.54x → 1.14x (mixed), while the price went +23.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,147,568 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 313,292 | 0.27x | +0.1% |
| 2026-12-04 | 5 | 1,765,935 | 1.54x | +15.1% |
| 2026-12-08 (in progress) | 2 | 1,306,790 | 1.14x | +6.7% |
| **The 3 weeks** | 11 | 1,154,220 | **1.01x** | **+23.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,421.20 | ₹1,440.00 | ₹750.30 | 1.3% | ₹1,202.38 | ₹1,025.53 | 1,256,271 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-23 | ₹1,233.00 |
| top +4% | 2026-10-23 | ₹1,268.00 |
| 2nd base low | 2026-11-18 | ₹1,065.80 |
| Pivot | 2026-10-26 | ₹1,277.00 |
| Breakout | 2026-12-03 | ₹1,320.40 |
| Last close | 2026-12-08 | ₹1,421.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-01): the left peak is 5.1% under the year's high ₹1,284.70 (2025-09-17); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-01): up 62.5% from ₹750.30 (2026-03-30) to ₹1,219.00 (2026-09-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 14.7%, 6.1%, 4.8%, 9.6%, 4.5%, 14.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 28.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-23, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-23 over ₹1,224.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.6% over that pivot, to ₹1,268.00 on 2026-10-23 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,065.80 is 13.0% under the first base's pivot ₹1,224.40 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 28 sessions (5.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-03 the stock closed at a 52-week high; the Nifty 500 stood 1.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +474.9% against the 50-day average on 2026-12-03 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,320.40, +3.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.9% down from the top, 0.9 months from the start (2026-10-23) to the low (2026-11-18) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2026-10-23 to 2026-12-02 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 94 (first third = 100); -11.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.1% over 3 weeks (2026-10-23 → 2026-11-13) and has improved for 3 weeks since; still 11.4% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-02: the stock +32.4%, the Nifty 500 +6.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-31 | Breakout on 2026-10-23 over the pivot ₹1,224.40 on volume +1657.6% vs normal; last close ₹1,421.20, +16.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance |
| Flat base | 2026-04-17 | Breakout on 2026-08-26 over the pivot ₹989.50 on volume +1556.0% vs normal; last close ₹1,421.20, +43.6% from the pivot | no | clear uptrend, flat depth, three bottoms, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-05-26 | Breakout on 2026-08-25 over the pivot ₹912.80 on volume +684.3% vs normal; last close ₹1,421.20, +55.7% from the pivot (another base of the same kind, from 2026-04-17, broke out the same day) | no | clear uptrend, prior uptrend, depth, vs market, rs recovery, rs outperform |
| Double bottom | 2025-10-23 | Breakout on 2026-01-16 over the pivot ₹1,181.60 on volume -11.7% vs normal; last close ₹1,421.20, +20.3% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
