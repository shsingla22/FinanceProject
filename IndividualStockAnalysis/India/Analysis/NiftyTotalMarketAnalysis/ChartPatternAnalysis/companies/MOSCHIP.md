# MOSCHIP — MOSCHIP TECHNOLOGIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-15 over the pivot ₹246.00 on volume +177.5% vs normal; last close ₹165.90, -32.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, market new lows.

**§11:** -32.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MOSCHIP.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 918). It ranks 918 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -21.3%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-02-05 (1.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 3.57x the average day of the 10 weeks before them — heavier — week by week 0.60x → 7.13x → 0.61x (mixed), while the price went +2.8%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,229,672 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 740,765 | 0.60x | -0.7% |
| 2026-12-04 | 5 | 8,763,587 | 7.13x | +4.3% |
| 2026-12-08 (in progress) | 2 | 754,795 | 0.61x | -0.7% |
| **The 3 weeks** | 11 | 4,390,053 | **3.57x** | **+2.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹165.90 | ₹255.78 | ₹146.80 | 35.1% | ₹168.79 | ₹198.99 | 1,856,098 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-05-07 | ₹228.06 |
| top +10% | 2026-05-07 | ₹235.00 |
| 2nd base low | 2026-05-18 | ₹195.72 |
| Pivot | 2026-07-09 | ₹246.00 |
| Breakout | 2026-07-15 | ₹247.98 |
| Last close | 2026-12-08 | ₹165.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-23): the left peak is 26.0% under the year's high ₹288.45 (2025-10-08) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-23): up 64.2% from ₹129.98 (2025-04-07) to ₹213.40 (2026-02-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.0%; the stock's usual weekly range 10.1%); ranges 8.5%, 5.2%, 7.1%, 11.6%, 10.1%, 12.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 33.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-08, 2026-07-10, 2026-07-17); 1 such down week(s) (2026-05-15) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-05-07 over ₹213.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.1% over that pivot, to ₹235.00 on 2026-05-07 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹195.72 is 8.3% under the first base's pivot ₹213.40 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 47 sessions (9.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-15 the stock did not close at a 52-week high; the Nifty 500 stood 3.5% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +177.5% against the 50-day average on 2026-07-15 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹247.98, +0.8% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.7% down from the top, 0.4 months from the start (2026-05-07) to the low (2026-05-18) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.4 weeks, 2026-05-07 to 2026-07-14 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-05-08, 2026-06-12), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 107 (first third = 100); +5.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 36.6% over 16 weeks (2025-10-03 → 2026-01-23) and has improved for 25 weeks since; still 11.7% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-14: the stock +16.7%, the Nifty 500 -3.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-08 | Breakout on 2026-07-06 over the pivot ₹229.60 on volume +292.7% vs normal; last close ₹165.90, -27.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| Cup with handle | 2026-06-05 | Breakout on 2026-07-03 over the pivot ₹221.13 on volume +393.6% vs normal; last close ₹165.90, -25.0% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, consolidation, rs in base |
| Double bottom | 2026-06-05 | Breakout on 2026-07-03 over the pivot ₹221.13 on volume +393.6% vs normal; last close ₹165.90, -25.0% from the pivot (another base of the same kind, from 2026-05-08, broke out the same day) | no | clear uptrend, vs market, base length, consolidation, rs in base |
| Cup with handle | 2026-02-23 | Breakout on 2026-05-07 over the pivot ₹213.40 on volume +603.6% vs normal; last close ₹165.90, -22.3% from the pivot — since fallen below the base's last low | no | clear uptrend, base length, shakeout, no wedge, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
