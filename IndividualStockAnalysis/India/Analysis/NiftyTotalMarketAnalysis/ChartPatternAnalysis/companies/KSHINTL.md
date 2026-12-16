# KSHINTL — KSH INTERNATIONAL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-04 over the pivot ₹1,097.00 on volume +3845.9% vs normal; last close ₹1,042.00, -5.0% from the pivot (another base of the same kind, from 2026-11-05, broke out the same day).** Does not qualify — fails vs market, rounded, upper half, above 10wk.

**§11:** -5.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/KSHINTL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 703). Its size segment is the Nifty Microcap 250. Over the last year: the stock +193.5%, Nifty 500 +1.3%, Nifty Microcap 250 +10.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-12-23 (1.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 4.15x the average day of the 10 weeks before them — heavier — week by week 7.85x → 1.92x → 0.44x (falling), while the price went +2.3%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (282,125 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 2,216,001 | 7.85x | +8.8% |
| 2026-12-11 | 5 | 541,052 | 1.92x | -0.5% |
| 2026-12-15 (in progress) | 2 | 125,480 | 0.44x | -5.5% |
| **The 3 weeks** | 12 | 1,169,685 | **4.15x** | **+2.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,042.00 | ₹1,198.00 | ₹330.00 | 13.0% | ₹1,007.23 | ₹959.92 | 502,450 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,198.00 | 2026-09-09 | ₹1,198.00 |
| cup low −29% ₹850.00 | 2026-10-23 | ₹850.00 |
| Pivot | 2026-11-05 | ₹1,097.00 |
| Breakout | 2026-12-04 | ₹1,107.90 |
| Last close | 2026-12-15 | ₹1,042.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 263.0% from ₹330.00 (2026-02-01) to ₹1,198.00 (2026-09-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 6.3%; the stock's usual weekly range 10.6%); ranges 17.5%, 10.6%, 9.1%, 6.2%, 16.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 53.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 29.0% from the left peak ₹1,198.00 (2026-09-09) to the low ₹850.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 29.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.0% against the Nifty 500's 6.7% over the same weeks: 4.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 9 weekly closes (33.3%) in its lower third (≤ ₹966.00) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.8 months, 2026-09-09 to 2026-12-04 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹970.00 on 2026-11-09, 1.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 41.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹970.00 against the base's midpoint ₹1,024.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹970.00 against the 10-week average ₹1,003.81 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.6% from the pivot ₹1,097.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,097.00 is 8.4% below the left peak ₹1,198.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +3845.9% against the 50-day average on 2026-12-04 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,107.90, +1.0% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 29.0% down from the top, 1.4 months from the start (2026-09-09) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.6 weeks, 2026-09-09 to 2026-12-03 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 90 (first third = 100); -17.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.0% over 6 weeks (2026-09-11 → 2026-10-23) and has improved for 6 weeks since; still 17.2% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-03: the stock +20.1%, the Nifty 500 +7.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-05 | Breakout on 2026-12-04 over the pivot ₹1,091.80 on volume +3845.9% vs normal; last close ₹1,042.00, -4.6% from the pivot | no | depth, vs market, base length |
| Flat base | 2026-11-05 | Breakout on 2026-12-04 over the pivot ₹1,097.00 on volume +3845.9% vs normal; last close ₹1,042.00, -5.0% from the pivot | no | flat length |
| Base on top of base | 2026-08-11 | Breakout on 2026-09-04 over the pivot ₹1,059.90 on volume +56.0% vs normal; last close ₹1,042.00, -1.7% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |
| Cup with handle | 2026-06-16 | Breakout on 2026-08-11 over the pivot ₹930.00 on volume +803.5% vs normal; last close ₹1,042.00, +12.0% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| Base on top of base | 2026-05-27 | Breakout on 2026-08-11 over the pivot ₹930.00 on volume +803.5% vs normal; last close ₹1,042.00, +12.0% from the pivot (the same base also meets the flat base rules) | no | short advance, market new lows |
| High tight flag | 2026-04-29 | Breakout on 2026-05-22 over the pivot ₹701.95 on volume +58.1% vs normal; last close ₹1,042.00, +48.4% from the pivot (the same base also meets the flat base rules) | no | flag volume |
| Cup with handle | 2026-04-29 | Breakout on 2026-05-21 over the pivot ₹679.00 on volume +38.9% vs normal; last close ₹1,042.00, +53.5% from the pivot | no | vs market, rounded, base length, upper half, breakout volume, consolidation |
| Flat base | 2026-01-06 | Breakout on 2026-03-11 over the pivot ₹403.70 on volume +112.6% vs normal; last close ₹1,042.00, +158.1% from the pivot | no | flat depth |
| Cup with handle | 2026-01-06 | Breakout on 2026-03-10 over the pivot ₹385.60 on volume +229.5% vs normal; last close ₹1,042.00, +170.2% from the pivot | no | vs market, base length, shakeout, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
