# ABSLAMC — Aditya Birla Sun Life AMC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-06-15 over the pivot ₹1,123.50 on volume +110.3% vs normal; last close ₹890.25, -20.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails market new lows, three bottoms.

**§11:** -20.8% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ABSLAMC.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +21.5%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-10-11 (5.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.97x the average day of the 10 weeks before them — about the same — week by week 0.66x → 1.09x → 1.46x (rising), while the price went -9.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (233,160 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 154,487 | 0.66x | -7.5% |
| 2026-12-11 | 5 | 255,030 | 1.09x | -1.5% |
| 2026-12-15 (in progress) | 2 | 339,280 | 1.46x | -0.6% |
| **The 3 weeks** | 12 | 227,179 | **0.97x** | **-9.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹890.25 | ₹1,224.90 | ₹710.30 | 27.3% | ₹907.26 | ₹1,014.95 | 240,285 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-04-15 | ₹1,047.75 |
| top +3% | 2026-04-17 | ₹1,073.95 |
| 2nd base low | 2026-05-18 | ₹979.10 |
| Pivot | 2026-05-07 | ₹1,123.50 |
| Breakout | 2026-06-15 | ₹1,146.10 |
| Last close | 2026-12-15 | ₹890.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-03-10): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-03-10): up 88.1% from ₹556.45 (2025-04-07) to ₹1,046.55 (2026-03-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 11.8%, 5.6%, 6.2%, 8.7%, 5.6%, 8.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 48.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-04-24) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-04-15 over ₹1,046.55 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.6% over that pivot, to ₹1,073.95 on 2026-04-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹979.10 is 6.4% under the first base's pivot ₹1,046.55 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 39 sessions (7.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-06-15 the stock closed at a 52-week high; the Nifty 500 stood 5.0% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +110.3% against the 50-day average on 2026-06-15 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,146.10, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.8% down from the top, 1.0 months from the start (2026-04-17) to the low (2026-05-18) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.8 weeks, 2026-04-17 to 2026-06-12 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 3 bottom(s) in the lowest quarter of the base (weeks to 2026-04-17, 2026-05-08, 2026-05-29), each after a weekly close back above its midpoint and 3+ weeks after the one before | ❌ **fail** |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 103 (first third = 100); +4.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-06-12) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-06-12: the stock +51.6%, the Nifty 500 -5.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +8.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-07 | Breakout on 2026-06-10 over the pivot ₹1,089.50 on volume +41.0% vs normal; last close ₹890.25, -18.3% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, no wedge |
| Flat base | 2026-03-10 | Breakout on 2026-04-15 over the pivot ₹1,046.55 on volume +2.4% vs normal; last close ₹890.25, -14.9% from the pivot | no | flat length, flat depth, breakout volume, consolidation |
| Base on top of base | 2026-02-18 | Breakout on 2026-03-10 over the pivot ₹934.60 on volume +1306.6% vs normal; last close ₹890.25, -4.7% from the pivot | no | second length, consolidation |
| Double bottom | 2025-08-20 | Breakout on 2026-02-18 over the pivot ₹884.25 on volume +118.0% vs normal; last close ₹890.25, +0.7% from the pivot | no | vs market, second bottom, three bottoms, rs outperform |
| Flat base | 2026-01-06 | Breakout on 2026-02-12 over the pivot ₹870.90 on volume +72.8% vs normal; last close ₹890.25, +2.2% from the pivot | no | flat depth, rs recovery, rs outperform |
| Double bottom | 2026-01-06 | Breakout on 2026-02-11 over the pivot ₹850.50 on volume +104.8% vs normal; last close ₹890.25, +4.7% from the pivot | no | vs market, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
