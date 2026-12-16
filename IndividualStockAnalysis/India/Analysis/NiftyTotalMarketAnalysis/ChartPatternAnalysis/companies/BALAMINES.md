# BALAMINES — Balaji Amines Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-09-04 over the pivot ₹2,506.00 on volume +105.7% vs normal; last close ₹1,771.80, -29.3% from the pivot — since fallen below the base's last low.** Does not qualify — fails flat depth.

**§11:** -29.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BALAMINES.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +55.1%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-04-05 (19.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.90x the average day of the 10 weeks before them — about the same — week by week 1.73x → 0.29x → 0.34x (mixed), while the price went -1.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (233,018 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 404,013 | 1.73x | +6.3% |
| 2026-12-11 | 5 | 67,752 | 0.29x | -4.5% |
| 2026-12-15 (in progress) | 2 | 79,272 | 0.34x | -2.6% |
| **The 3 weeks** | 12 | 209,781 | **0.90x** | **-1.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,771.80 | ₹2,629.80 | ₹968.10 | 32.6% | ₹1,846.21 | ₹2,054.50 | 241,681 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −21% | 2026-08-05 | ₹1,977.30 |
| base high ₹2,506.00 | 2026-09-02 | ₹2,506.00 |
| Pivot | 2026-09-02 | ₹2,506.00 |
| Breakout | 2026-09-04 | ₹2,525.20 |
| Last close | 2026-12-15 | ₹1,771.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 152.4% from ₹968.10 (2026-03-30) to ₹2,443.60 (2026-07-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 15.1%, 9.2%, 8.5%, 5.3%, 15.7%, 10.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 38.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 39 sessions (7.8 weeks) from 2026-07-13 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 21.1% from the base's high ₹2,506.00 to its low ₹1,977.30 (2026-08-05) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 21.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +83.3% from the double bottom pivot ₹1,333.10 (breakout 2026-04-30) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +105.7% against the 50-day average on 2026-09-04 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,525.20, +0.8% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.1% down from the top, 0.8 months from the start (2026-07-13) to the low (2026-08-05) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.8 weeks, 2026-07-13 to 2026-09-03 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-07), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 109 (first third = 100); +6.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-03) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-03: the stock +122.3%, the Nifty 500 +0.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +9.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-06-18 | Breakout on 2026-07-09 over the pivot ₹2,320.00 on volume +99.1% vs normal; last close ₹1,771.80, -23.6% from the pivot — since fallen below the base's last low | no | pole weeks |
| Double bottom | 2025-09-18 | Breakout on 2026-04-30 over the pivot ₹1,333.10 on volume +28.2% vs normal; last close ₹1,771.80, +32.9% from the pivot | no | clear uptrend, vs market, base length, breakout volume, heavy selling, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
