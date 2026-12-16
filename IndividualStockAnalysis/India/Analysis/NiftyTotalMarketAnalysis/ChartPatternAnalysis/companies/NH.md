# NH — Narayana Hrudayalaya Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-10 over the pivot ₹2,080.00 on volume +28.2% vs normal; last close ₹2,066.80, -0.6% from the pivot.** Does not qualify — fails second length, market new lows, breakout volume, consolidation, rs outperform.

**§11:** -0.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/NH.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +9.4%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-01-06 (10.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹1,589.00 on 2026-04-02, with the Nifty 500 in a correction, and is +30.1% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.88x the average day of the 10 weeks before them — about the same — week by week 0.80x → 1.13x → 0.45x (mixed), while the price went +5.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (216,663 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 174,204 | 0.80x | +3.6% |
| 2026-12-11 | 5 | 244,624 | 1.13x | +3.5% |
| 2026-12-15 (in progress) | 2 | 97,068 | 0.45x | -1.7% |
| **The 3 weeks** | 12 | 190,690 | **0.88x** | **+5.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,066.80 | ₹2,135.00 | ₹1,589.00 | 3.2% | ₹1,897.64 | ₹1,902.11 | 202,866 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-23 | ₹1,974.20 |
| top +6% | 2026-11-25 | ₹2,068.00 |
| 2nd base low | 2026-11-27 | ₹1,949.00 |
| Pivot | 2026-12-09 | ₹2,080.00 |
| Breakout | 2026-12-10 | ₹2,089.50 |
| Last close | 2026-12-15 | ₹2,066.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-29): the left peak is 0.0% under the year's high ₹2,093.30 (2025-11-17); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-29): up 31.7% from ₹1,589.00 (2026-04-02) to ₹2,092.90 (2026-07-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 6.1%, 5.4%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 79.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-23 over ₹1,949.60 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.1% over that pivot, to ₹2,068.00 on 2026-11-25 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,949.00 is 0.0% under the first base's pivot ₹1,949.60 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-10 the stock closed at a 52-week high; the Nifty 500 stood 1.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +28.2% against the 50-day average on 2026-12-10 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,089.50, +0.5% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 5.8% down from the top, 0.1 months from the start (2026-11-25) to the low (2026-11-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.2 weeks, 2026-11-25 to 2026-12-09 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 104 (first third = 100); +3.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.1% under its 52-week high (2026-06-05) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-09: the stock +6.7%, the Nifty 500 +8.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +8.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-29 | Breakout on 2026-11-23 over the pivot ₹1,949.60 on volume +42.3% vs normal; last close ₹2,066.80, +6.0% from the pivot | no | vs market, second bottom, rs outperform |
| Base on top of base | 2026-07-03 | Breakout on 2026-07-27 over the pivot ₹2,049.50 on volume +26.0% vs normal; last close ₹2,066.80, +0.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-06-03 | Breakout on 2026-07-03 over the pivot ₹2,002.30 on volume +98.5% vs normal; last close ₹2,066.80, +3.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2025-11-17 | Breakout on 2026-06-03 over the pivot ₹1,968.00 on volume +23.4% vs normal; last close ₹2,066.80, +5.0% from the pivot | no | clear uptrend, vs market, base length, second bottom, shakeout, upper half, breakout volume, rs recovery |
| Base on top of base | 2026-02-11 | Breakout on 2026-05-21 over the pivot ₹1,918.40 on volume +28.9% vs normal; last close ₹2,066.80, +7.7% from the pivot | no | clear uptrend, on top, breakout volume, rs recovery |
| Cup with handle | 2026-02-12 | Breakout on 2026-05-06 over the pivot ₹1,838.00 on volume +160.7% vs normal; last close ₹2,066.80, +12.4% from the pivot | no | clear uptrend, base length, upper half, rs recovery |
| Double bottom | 2026-01-07 | Breakout on 2026-02-11 over the pivot ₹1,821.20 on volume +63.4% vs normal; last close ₹2,066.80, +13.5% from the pivot | no | clear uptrend, base length, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
