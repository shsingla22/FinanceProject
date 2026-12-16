# INDGN — Indegene Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-03 over the pivot ₹678.90 on volume +81.3% vs normal; last close ₹702.25, +3.4% from the pivot.** Does not qualify — fails second length, market new lows, consolidation.

**§11:** +3.4% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/INDGN.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +32.8%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-05-13 (2.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹414.00 on 2026-03-23, with the Nifty 500 in a correction, and is +69.6% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.90x the average day of the 10 weeks before them — about the same — week by week 1.12x → 0.86x → 0.45x (falling), while the price went +4.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (702,538 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 786,593 | 1.12x | +1.7% |
| 2026-12-11 | 5 | 601,929 | 0.86x | +2.2% |
| 2026-12-15 (in progress) | 2 | 313,164 | 0.45x | +0.8% |
| **The 3 weeks** | 12 | 630,745 | **0.90x** | **+4.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹702.25 | ₹714.40 | ₹414.00 | 1.7% | ₹645.44 | ₹580.52 | 655,939 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-12 | ₹666.05 |
| top +6% | 2026-11-12 | ₹674.35 |
| 2nd base low | 2026-11-20 | ₹640.25 |
| Pivot | 2026-11-30 | ₹678.90 |
| Breakout | 2026-12-03 | ₹684.60 |
| Last close | 2026-12-15 | ₹702.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-29): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-29): up 51.4% from ₹414.00 (2026-03-23) to ₹627.00 (2026-09-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 9.7%, 5.1%, 4.1%, 5.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 55.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-12 over ₹638.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.7% over that pivot, to ₹674.35 on 2026-11-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹640.25 is 0.4% above the first base's pivot ₹638.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-03 the stock closed at a 52-week high; the Nifty 500 stood 1.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +81.3% against the 50-day average on 2026-12-03 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹684.60, +0.8% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 5.1% down from the top, 0.3 months from the start (2026-11-12) to the low (2026-11-20) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.8 weeks, 2026-11-12 to 2026-12-02 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 101 (first third = 100); -0.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.5% under its 52-week high (2026-11-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-02: the stock +29.5%, the Nifty 500 +6.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-29 | Breakout on 2026-11-12 over the pivot ₹638.00 on volume +564.5% vs normal; last close ₹702.25, +10.1% from the pivot | no | depth, vs market, rounded, base length, rs in base |
| Flat base | 2026-08-31 | Breakout on 2026-11-12 over the pivot ₹638.00 on volume +564.5% vs normal; last close ₹702.25, +10.1% from the pivot | no | three bottoms |
| Ascending base | 2026-06-23 | Breakout on 2026-11-12 over the pivot ₹627.00 on volume +564.5% vs normal; last close ₹702.25, +12.0% from the pivot | no | clear uptrend, three pullbacks, market pullbacks |
| Base on top of base | 2026-08-10 | Breakout on 2026-08-31 over the pivot ₹587.15 on volume +712.6% vs normal; last close ₹702.25, +19.6% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Base on top of base | 2026-05-05 | Breakout on 2026-08-10 over the pivot ₹567.80 on volume +236.1% vs normal; last close ₹702.25, +23.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery |
| Double bottom | 2026-06-23 | Breakout on 2026-07-29 over the pivot ₹523.05 on volume -4.1% vs normal; last close ₹702.25, +34.3% from the pivot (another base of the same kind, from 2026-05-05, broke out the same day) | no | clear uptrend, vs market, base length, breakout volume, rs in base, rs recovery |
| Double bottom | 2025-12-22 | Breakout on 2026-05-04 over the pivot ₹511.75 on volume +172.1% vs normal; last close ₹702.25, +37.2% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, handle length, upper half, above 10wk, no wedge, handle drop, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
