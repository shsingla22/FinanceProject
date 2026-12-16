# SBCL — SHIVALIK BIMETAL CON. LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-12-01 over the pivot ₹1,060.00 on volume -15.8% vs normal; last close ₹1,170.60, +10.4% from the pivot.** Does not qualify — fails vs market, base length, breakout volume, consolidation, rs recovery.

**§11:** +10.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SBCL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 729). Its size segment is the Nifty Microcap 250. Over the last year: the stock +166.0%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-06-24 (5.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹368.60 on 2026-03-30, with the Nifty 500 in a correction, and is +217.6% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.19x the average day of the 10 weeks before them — about the same — week by week 1.17x → 1.33x → 0.91x (mixed), while the price went +16.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (260,091 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 305,121 | 1.17x | +17.4% |
| 2026-12-11 | 5 | 344,764 | 1.33x | +6.9% |
| 2026-12-15 (in progress) | 2 | 236,509 | 0.91x | -7.3% |
| **The 3 weeks** | 12 | 310,203 | **1.19x** | **+16.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,170.60 | ₹1,284.40 | ₹368.60 | 8.9% | ₹1,054.19 | ₹951.48 | 270,552 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,144.00 | 2026-11-04 | ₹1,144.00 |
| 1st bottom | 2026-11-06 | ₹927.30 |
| middle of the W | 2026-11-12 | ₹1,060.00 |
| 2nd bottom -2.4% | 2026-11-23 | ₹905.20 |
| Pivot | 2026-11-12 | ₹1,060.00 |
| Breakout | 2026-12-01 | ₹1,096.80 |
| Last close | 2026-12-15 | ₹1,170.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 5.9% under the year's high ₹1,215.70 (2026-09-04); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 210.4% from ₹368.60 (2026-03-30) to ₹1,144.00 (2026-11-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 6.1%; the stock's usual weekly range 10.1%); ranges 12.4%, 16.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 59.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 20.9% from the peak ₹1,144.00 (2026-11-04) to the low ₹905.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.9% against the Nifty 500's 1.4% over the same weeks: 14.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.9 months, 2026-11-04 to 2026-12-01 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹905.20 (2026-11-23) is -2.4% against the first ₹927.30 (2026-11-06) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,060.00 (2026-11-12) is 7.3% below the peak ₹1,144.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,060.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | -15.8% against the 50-day average on 2026-12-01 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,096.80, +3.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 20.9% down from the top, 0.6 months from the start (2026-11-04) to the second bottom (2026-11-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-04 to 2026-11-30 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 98 (first third = 100); -0.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.7% over 8 weeks (2026-09-25 → 2026-11-20) and has improved for 2 weeks since; still 16.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-30: the stock +40.0%, the Nifty 500 +7.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-10 | Breakout on 2026-09-03 over the pivot ₹1,105.05 on volume -5.7% vs normal; last close ₹1,170.60, +5.9% from the pivot | no | flat length, flat depth, breakout volume, consolidation |
| Base on top of base | 2026-07-03 | Breakout on 2026-08-07 over the pivot ₹814.00 on volume +1362.3% vs normal; last close ₹1,170.60, +43.8% from the pivot (the same base also meets the flat base rules) | no | on top, market new lows, rs in base |
| Base on top of base | 2026-05-26 | Breakout on 2026-07-03 over the pivot ₹789.85 on volume +117.8% vs normal; last close ₹1,170.60, +48.2% from the pivot (the same base also meets the high tight flag and flat base rules) | no | clear uptrend, short advance, market new lows, consolidation |
| Flat base | 2026-04-27 | Breakout on 2026-05-20 over the pivot ₹655.40 on volume +115.5% vs normal; last close ₹1,170.60, +78.6% from the pivot | no | clear uptrend, flat length, consolidation |
| Double bottom | 2025-11-10 | Breakout on 2026-02-03 over the pivot ₹444.00 on volume +680.5% vs normal; last close ₹1,170.60, +163.6% from the pivot (another base of the same kind, from 2025-12-15, broke out the same day) | no | clear uptrend, vs market, upper half, above 10wk, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
