# MGL — Mahanagar Gas Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹1,178.80 is 10.4% above the last close ₹1,067.40.** Does not qualify — fails clear uptrend, rounded, upper half, above 10wk, rs recovery, rs outperform.

![weekly chart with the general market](../charts/MGL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -9.8%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-07-01 (10.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.67x the average day of the 10 weeks before them — lighter — week by week 0.58x → 0.84x → 0.43x (mixed), while the price went -4.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (207,211 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 119,872 | 0.58x | -3.4% |
| 2026-12-04 | 5 | 174,949 | 0.84x | -0.2% |
| 2026-12-08 (in progress) | 2 | 89,515 | 0.43x | -0.7% |
| **The 3 weeks** | 11 | 139,388 | **0.67x** | **-4.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,067.40 | ₹1,252.00 | ₹900.00 | 14.7% | ₹1,078.88 | ₹1,097.45 | 202,654 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,179.00 | 2026-07-31 | ₹1,179.00 |
| cup low −15% ₹1,000.00 | 2026-11-03 | ₹1,000.00 |
| Pivot | 2026-11-13 | ₹1,178.80 |
| Last close | 2026-12-08 | ₹1,067.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.6% under the year's high ₹1,504.30 (2025-07-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 31.0% from ₹900.00 (2026-03-23) to ₹1,179.00 (2026-07-31) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 12.3%, 5.6%, 6.4%, 5.1%, 3.1%, 1.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 35.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-11-20) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.2% from the left peak ₹1,179.00 (2026-07-31) to the low ₹1,000.00 (2026-11-03) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.2% against the Nifty 500's 10.0% over the same weeks: 1.5x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 15 weekly closes (33.3%) in its lower third (≤ ₹1,059.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.3 months, 2026-07-31 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-13 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,062.10 on 2026-11-25, 3.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 52.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,062.10 against the base's midpoint ₹1,089.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,062.10 against the 10-week average ₹1,075.77 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.9% from the pivot ₹1,178.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,178.80 is 0.0% below the left peak ₹1,179.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.2% down from the top, 3.1 months from the start (2026-07-31) to the low (2026-11-03) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.8 weeks, 2026-07-31 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 97 (first third = 100); -8.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.5% over 41 weeks (2026-02-27 → 2026-12-08) and has improved for 0 weeks since; still 16.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -0.2%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-22 | Right side of the W forming for 117 sessions; pivot ₹1,178.80 is 10.4% above the last close ₹1,067.40 | no | clear uptrend, vs market, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-06-22 | Second base forming for 117 sessions; pivot ₹1,252.00 is 17.3% above the last close ₹1,067.40 | no | clear uptrend, on top, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-11-11 | Second base forming for 19 sessions; pivot ₹1,178.80 is 10.4% above the last close ₹1,067.40 (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-07-31 | Breakout on 2026-11-06 over the pivot ₹1,112.00 on volume +122.6% vs normal; last close ₹1,067.40, -4.0% from the pivot | no | clear uptrend, rs outperform |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-17 over the pivot ₹1,191.00 on volume +78.8% vs normal; last close ₹1,067.40, -10.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows, rs recovery |
| Cup with handle | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹1,121.00 on volume -11.0% vs normal; last close ₹1,067.40, -4.8% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹1,121.00 on volume -11.0% vs normal; last close ₹1,067.40, -4.8% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2026-02-27 | Breakout on 2026-05-07 over the pivot ₹1,177.60 on volume -50.1% vs normal; last close ₹1,067.40, -9.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, shakeout, no wedge, breakout volume, heavy selling, rs recovery, rs outperform |
| Base on top of base | 2026-02-09 | Breakout on 2026-02-27 over the pivot ₹1,209.90 on volume +53.9% vs normal; last close ₹1,067.40, -11.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Flat base | 2025-12-22 | Breakout on 2026-02-09 over the pivot ₹1,180.00 on volume +128.9% vs normal; last close ₹1,067.40, -9.5% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
