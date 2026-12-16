# GRAPHITE — Graphite India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-02-25 over the pivot ₹705.00 on volume +205.2% vs normal; last close ₹776.15, +10.1% from the pivot (the same base also meets the base on top of base and flat base rules).** Qualifies — every core rule passes.

**§11:** +10.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/GRAPHITE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +43.5%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-02-07 (23.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.78x the average day of the 10 weeks before them — about the same — week by week 0.99x → 0.71x → 0.46x (falling), while the price went -2.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (980,973 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 969,951 | 0.99x | +4.3% |
| 2026-12-11 | 5 | 697,326 | 0.71x | -1.2% |
| 2026-12-15 (in progress) | 2 | 447,043 | 0.46x | -4.9% |
| **The 3 weeks** | 12 | 769,206 | **0.78x** | **-2.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹776.15 | ₹874.35 | ₹516.20 | 11.2% | ₹769.39 | ₹729.10 | 826,487 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-12-31 | ₹641.70 |
| top +13% | 2026-01-06 | ₹685.00 |
| 2nd base low | 2026-02-02 | ₹574.75 |
| Pivot | 2026-02-18 | ₹705.00 |
| Breakout | 2026-02-25 | ₹719.30 |
| Last close | 2026-12-15 | ₹776.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-10-30): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-10-30): up 78.2% from ₹365.75 (2025-03-04) to ₹651.80 (2025-10-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 7.5%, 16.9%, 11.1%, 9.1%, 10.7%, 10.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-06) traded 47.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-01-02, 2026-02-27); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2025-12-31 over ₹607.30 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +12.8% over that pivot, to ₹685.00 on 2026-01-06 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹574.75 is 5.4% under the first base's pivot ₹607.30 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 35 sessions (7.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 5 new three-month low(s) during the second base (the last on 2026-02-01) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-02-25 the stock closed at a 52-week high; the Nifty 500 stood 2.9% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +205.2% against the 50-day average on 2026-02-25 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹719.30, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.1% down from the top, 0.9 months from the start (2026-01-06) to the low (2026-02-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.0 weeks, 2026-01-06 to 2026-02-24 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-01-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 109 (first third = 100); +9.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.7% under its 52-week high (2026-02-20) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-02-24: the stock +27.3%, the Nifty 500 +1.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-09 | Second base forming for 66 sessions; pivot ₹874.35 is 12.7% above the last close ₹776.15 | no | on top |
| Cup with handle | 2026-05-15 | Breakout on 2026-09-09 over the pivot ₹755.50 on volume +2537.1% vs normal; last close ₹776.15, +2.7% from the pivot | no | vs market, shakeout |
| Flat base | 2026-08-14 | Breakout on 2026-09-09 over the pivot ₹755.50 on volume +2537.1% vs normal; last close ₹776.15, +2.7% from the pivot | no | flat length, consolidation |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-15 over the pivot ₹767.60 on volume +194.9% vs normal; last close ₹776.15, +1.1% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |
| Cup with handle | 2026-02-27 | Breakout on 2026-04-15 over the pivot ₹659.85 on volume +28.2% vs normal; last close ₹776.15, +17.6% from the pivot | no | rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation, rs in base |
| Double bottom | 2026-01-06 | Breakout on 2026-02-18 over the pivot ₹677.90 on volume +175.7% vs normal; last close ₹776.15, +14.5% from the pivot | no | vs market, base length, consolidation |
| Cup with handle | 2026-01-06 | Breakout on 2026-01-28 over the pivot ₹659.75 on volume +33.4% vs normal; last close ₹776.15, +17.6% from the pivot | no | vs market, rounded, base length, upper half, breakout volume, consolidation |
| Double bottom | 2025-10-30 | Breakout on 2025-12-31 over the pivot ₹607.30 on volume +1042.8% vs normal; last close ₹776.15, +27.8% from the pivot | no | vs market, base length |
| Base on top of base | 2025-11-18 | Breakout on 2025-12-31 over the pivot ₹619.10 on volume +1042.8% vs normal; last close ₹776.15, +25.4% from the pivot | no | on top, market new lows, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
