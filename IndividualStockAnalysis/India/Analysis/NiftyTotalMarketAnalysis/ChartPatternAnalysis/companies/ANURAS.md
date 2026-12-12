# ANURAS — Anupam Rasayan India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-13 over the pivot ₹1,273.90 on volume +263.8% vs normal; last close ₹1,413.60, +11.0% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, three bottoms, rs in base, rs recovery, rs outperform.

**§11:** +11.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ANURAS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +16.8%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-03-24 (5.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹1,067.80 on 2026-10-22, with the Nifty 500 in a correction, and is +32.4% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.79x the average day of the 10 weeks before them — about the same — week by week 0.71x → 0.76x → 1.06x (rising), while the price went +6.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (581,719 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 413,344 | 0.71x | -0.5% |
| 2026-12-04 | 5 | 440,571 | 0.76x | +4.8% |
| 2026-12-08 (in progress) | 2 | 613,762 | 1.06x | +2.0% |
| **The 3 weeks** | 11 | 462,159 | **0.79x** | **+6.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,413.60 | ₹1,421.00 | ₹1,067.80 | 0.5% | ₹1,249.19 | ₹1,249.85 | 451,201 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,273.90 | 2026-08-24 | ₹1,273.90 |
| low −16% | 2026-10-22 | ₹1,067.80 |
| Pivot | 2026-08-24 | ₹1,273.90 |
| Breakout | 2026-11-13 | ₹1,300.60 |
| Last close | 2026-12-08 | ₹1,413.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.0% under the year's high ₹1,415.00 (2026-05-07); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.9% from ₹1,045.20 (2025-09-30) to ₹1,273.90 (2026-08-24) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.2%); ranges 8.5%, 4.8%, 9.3%, 8.5%, 5.4%, 10.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 73.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 56 sessions (11.2 weeks) from 2026-08-24 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.2% from the base's high ₹1,273.90 to its low ₹1,067.80 (2026-10-22) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -9.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -6.0% from the double bottom pivot ₹1,355.10 (breakout 2026-05-08) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +263.8% against the 50-day average on 2026-11-13 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,300.60, +2.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.2% down from the top, 1.9 months from the start (2026-08-24) to the low (2026-10-22) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.2 weeks, 2026-08-24 to 2026-11-12 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-09-25); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 3 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18, 2026-10-09, 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ❌ **fail** |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 96 (first third = 100); -6.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.5% over 26 weeks (2026-05-15 → 2026-11-12) and has improved for 0 weeks since; still 17.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-12: the stock -12.6%, the Nifty 500 +6.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-02-12 | Breakout on 2026-05-08 over the pivot ₹1,355.10 on volume +70.5% vs normal; last close ₹1,413.60, +4.3% from the pivot | no | vs market, second bottom |
| Base on top of base | 2025-11-21 | Breakout on 2025-12-09 over the pivot ₹1,272.00 on volume +45.6% vs normal; last close ₹1,413.60, +11.1% from the pivot | no | second length, market new lows, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
