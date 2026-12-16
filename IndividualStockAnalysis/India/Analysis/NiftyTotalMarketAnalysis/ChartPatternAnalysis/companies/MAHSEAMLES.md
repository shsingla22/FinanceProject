# MAHSEAMLES — Maharashtra Seamless Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-10 over the pivot ₹717.80 on volume +513.5% vs normal; last close ₹500.15, -30.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows.

**§11:** -30.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MAHSEAMLES.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -9.4%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-08-25 (22.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.80x the average day of the 10 weeks before them — about the same — week by week 1.12x → 0.57x → 0.60x (mixed), while the price went +6.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (463,497 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 518,452 | 1.12x | +1.7% |
| 2026-12-11 | 5 | 265,094 | 0.57x | +4.0% |
| 2026-12-15 (in progress) | 2 | 278,910 | 0.60x | +0.3% |
| **The 3 weeks** | 12 | 372,962 | **0.80x** | **+6.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹500.15 | ₹768.00 | ₹447.10 | 34.9% | ₹521.37 | ₹597.54 | 439,848 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-04-07 | ₹603.95 |
| top +11% | 2026-04-22 | ₹669.40 |
| 2nd base low | 2026-07-24 | ₹557.20 |
| Pivot | 2026-09-07 | ₹717.80 |
| Breakout | 2026-09-10 | ₹718.95 |
| Last close | 2026-12-15 | ₹500.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-12-01): the left peak is 26.4% under the year's high ₹814.30 (2024-12-11) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-12-01): up 10.8% from ₹540.50 (2025-11-06) to ₹599.00 (2025-12-01) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 5.4%, 6.3%, 8.3%, 5.4%, 7.5%, 9.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 30.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-21, 2026-08-28, 2026-09-04, 2026-09-11); 1 such down week(s) (2026-07-03) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-04-07 over ₹601.55 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.3% over that pivot, to ₹669.40 on 2026-04-22 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹557.20 is 7.4% under the first base's pivot ₹601.55 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 98 sessions (19.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-10 the stock closed at a 52-week high; the Nifty 500 stood 4.8% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +513.5% against the 50-day average on 2026-09-10 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹718.95, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.8% down from the top, 3.1 months from the start (2026-04-22) to the low (2026-07-24) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 19.6 weeks, 2026-04-22 to 2026-09-09 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-07-03); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-10), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 96 (first third = 100); +3.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.5% under its 52-week high (2026-09-04) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-09: the stock +21.7%, the Nifty 500 +2.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +22.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-06-23 | Breakout on 2026-08-28 over the pivot ₹658.90 on volume +213.7% vs normal; last close ₹500.15, -24.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, no wedge |
| Double bottom | 2026-04-23 | Breakout on 2026-08-28 over the pivot ₹661.50 on volume +213.7% vs normal; last close ₹500.15, -24.4% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, second bottom, handle length, upper half, above 10wk, no wedge, handle drop, rs in base |
| Flat base | 2025-12-01 | Breakout on 2026-04-07 over the pivot ₹601.55 on volume +9.2% vs normal; last close ₹500.15, -16.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, breakout volume, rs recovery |
| Base on top of base | 2026-02-26 | Breakout on 2026-03-25 over the pivot ₹577.85 on volume +99.5% vs normal; last close ₹500.15, -13.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, consolidation, rs recovery, rs outperform |
| Cup with handle | 2025-12-01 | Breakout on 2026-02-26 over the pivot ₹552.50 on volume +483.3% vs normal; last close ₹500.15, -9.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
