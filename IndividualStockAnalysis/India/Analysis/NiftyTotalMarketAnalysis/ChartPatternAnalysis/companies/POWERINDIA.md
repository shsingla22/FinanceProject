# POWERINDIA — Hitachi Energy India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-01 over the pivot ₹32,250.00 on volume +52.2% vs normal; last close ₹31,780.00, -1.5% from the pivot.** Does not qualify — fails vs market, rounded, upper half, above 10wk, no wedge, rs in base, rs recovery, rs outperform.

**§11:** -1.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/POWERINDIA.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +39.7%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-03-30 (6.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.86x the average day of the 10 weeks before them — about the same — week by week 0.80x → 0.97x → 0.70x (mixed), while the price went +5.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (162,695 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 129,662 | 0.80x | +3.2% |
| 2026-12-04 | 5 | 158,090 | 0.97x | +3.7% |
| 2026-12-08 (in progress) | 2 | 113,294 | 0.70x | -1.5% |
| **The 3 weeks** | 11 | 139,608 | **0.86x** | **+5.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹31,780.00 | ₹38,785.00 | ₹16,111.00 | 18.1% | ₹29,786.50 | ₹32,226.67 | 168,682 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹36,590.00 | 2026-08-11 | ₹36,590.00 |
| cup low −31% ₹25,420.00 | 2026-10-23 | ₹25,420.00 |
| Pivot | 2026-11-13 | ₹32,250.00 |
| Breakout | 2026-12-01 | ₹33,150.00 |
| Last close | 2026-12-08 | ₹31,780.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 5.7% under the year's high ₹38,785.00 (2026-06-01); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 127.1% from ₹16,111.00 (2026-01-16) to ₹36,590.00 (2026-08-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 13.5%, 7.5%, 6.0%, 7.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 90.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 30.5% from the left peak ₹36,590.00 (2026-08-11) to the low ₹25,420.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 30.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.5% against the Nifty 500's 9.5% over the same weeks: 3.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 14 weekly closes (28.6%) in its lower third (≤ ₹29,143.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.7 months, 2026-08-11 to 2026-12-01 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-11-13 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹29,425.00 on 2026-11-25, 1.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 103.0% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹29,425.00 against the base's midpoint ₹31,005.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹29,425.00 against the 10-week average ₹29,480.00 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.8% from the pivot ₹32,250.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹32,250.00 is 11.9% below the left peak ₹36,590.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +52.2% against the 50-day average on 2026-12-01 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹33,150.00, +2.8% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 30.5% down from the top, 2.4 months from the start (2026-08-11) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.2 weeks, 2026-08-11 to 2026-11-30 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 90 (first third = 100); -13.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.2% over 23 weeks (2026-05-29 → 2026-11-08) and has improved for 4 weeks since; still 22.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-30: the stock -16.7%, the Nifty 500 +7.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-10-28 | Breakout on 2026-12-01 over the pivot ₹32,250.00 on volume +52.2% vs normal; last close ₹31,780.00, -1.5% from the pivot | no | clear uptrend, three pullbacks, higher lows, market pullbacks, rs recovery, rs outperform |
| Base on top of base | 2026-03-06 | Breakout on 2026-04-09 over the pivot ₹26,325.00 on volume +73.9% vs normal; last close ₹31,780.00, +20.7% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, short advance |
| Flat base | 2026-01-07 | Breakout on 2026-02-06 over the pivot ₹20,500.00 on volume +519.7% vs normal; last close ₹31,780.00, +55.0% from the pivot | no | clear uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
