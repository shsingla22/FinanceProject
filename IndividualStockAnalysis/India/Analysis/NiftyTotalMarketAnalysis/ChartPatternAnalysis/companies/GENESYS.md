# GENESYS — GENESYS INTL CORPN LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-08 over the pivot ₹257.10 on volume +703.2% vs normal; last close ₹161.36, -37.2% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, short advance, on top, market new lows, rs recovery.

**§11:** -37.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/GENESYS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,196). It ranks 1,196 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -43.5%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-01-23 (23.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.65x the average day of the 10 weeks before them — lighter — week by week 0.55x → 0.78x → 0.57x (mixed), while the price went -0.9%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (583,962 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 320,119 | 0.55x | -0.9% |
| 2026-12-11 | 5 | 456,947 | 0.78x | +0.0% |
| 2026-12-15 (in progress) | 2 | 333,482 | 0.57x | -0.1% |
| **The 3 weeks** | 12 | 379,358 | **0.65x** | **-0.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹161.36 | ₹323.23 | ₹132.03 | 50.1% | ₹180.33 | ₹211.55 | 522,408 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-10 | ₹219.70 |
| top +20% | 2026-06-17 | ₹234.97 |
| 2nd base low | 2026-08-18 | ₹168.50 |
| Pivot | 2026-08-26 | ₹257.10 |
| Breakout | 2026-09-08 | ₹288.19 |
| Last close | 2026-12-15 | ₹161.36 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-10): the left peak is 60.6% under the year's high ₹602.07 (2025-02-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-10): up 22.9% from ₹193.10 (2026-01-29) to ₹237.40 (2026-02-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 6.4%; the stock's usual weekly range 10.7%); ranges 22.7%, 31.4%, 11.3%, 34.9%, 9.1%, 31.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 40.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-12, 2026-08-28, 2026-09-11); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-06-10 over ₹195.39 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +20.3% over that pivot, to ₹234.97 on 2026-06-17 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹168.50 is 13.8% under the first base's pivot ₹195.39 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 58 sessions (11.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-08 the stock did not close at a 52-week high; the Nifty 500 stood 4.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +703.2% against the 50-day average on 2026-09-08 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹288.19, +12.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 28.3% down from the top, 2.0 months from the start (2026-06-17) to the low (2026-08-18) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.6 weeks, 2026-06-17 to 2026-09-07 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-31, 2026-08-21), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 88 then 98 (first third = 100); +2.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 62.1% over 30 weeks (2025-10-17 → 2026-05-15) and has improved for 17 weeks since; still 36.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-07: the stock +33.2%, the Nifty 500 +3.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +34.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-22 | Breakout on 2026-08-26 over the pivot ₹234.85 on volume +2460.2% vs normal; last close ₹161.36, -31.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-02-10 | Breakout on 2026-06-10 over the pivot ₹195.39 on volume +1888.9% vs normal; last close ₹161.36, -17.4% from the pivot | no | clear uptrend, prior uptrend, vs market, middle, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
