# VOLTAS — Voltas Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 10 sessions; pivot ₹1,262.40 is 0.9% above the last close ₹1,251.00.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, no wedge, rs recovery, rs outperform.

![weekly chart with the general market](../charts/VOLTAS.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -7.5%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-04-12 (31.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.17x the average day of the 10 weeks before them — about the same — week by week 1.19x → 1.28x → 0.87x (mixed), while the price went +1.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,129,720 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,343,678 | 1.19x | -3.9% |
| 2026-12-04 | 5 | 1,445,163 | 1.28x | +0.6% |
| 2026-12-08 (in progress) | 2 | 980,034 | 0.87x | +4.7% |
| **The 3 weeks** | 11 | 1,323,690 | **1.17x** | **+1.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,251.00 | ₹1,582.50 | ₹930.50 | 20.9% | ₹1,109.77 | ₹1,202.14 | 1,234,359 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,403.00 | 2026-07-16 | ₹1,403.00 |
| cup low −34% ₹930.50 | 2026-10-28 | ₹930.50 |
| Pivot | 2026-11-25 | ₹1,262.40 |
| Last close | 2026-12-08 | ₹1,251.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.3% under the year's high ₹1,582.50 (2026-02-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.2% from ₹1,186.80 (2026-04-02) to ₹1,403.00 (2026-07-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.6%; the stock's usual weekly range 6.1%); ranges 10.9%, 7.5%, 6.7%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 78.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 33.7% from the left peak ₹1,403.00 (2026-07-16) to the low ₹930.50 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 33.7% deep | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 33.7% against the Nifty 500's 10.0% over the same weeks: 3.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 6 of the cup's 19 weekly closes (31.6%) in its lower third (≤ ₹1,088.00) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.8 months, 2026-07-16 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,163.30 on 2026-12-01, 0.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 57.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,163.30 against the base's midpoint ₹1,166.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,163.30 against the 10-week average ₹1,088.95 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.9% from the pivot ₹1,262.40 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,262.40 is 10.0% below the left peak ₹1,403.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 33.7% down from the top, 3.4 months from the start (2026-07-16) to the low (2026-10-28) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.0 weeks, 2026-07-16 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 88 then 90 (first third = 100); -10.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.2% over 34 weeks (2026-02-27 → 2026-10-23) and has improved for 7 weeks since; still 23.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -2.0%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +9.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-01-07 | Breakout on 2026-02-12 over the pivot ₹1,530.00 on volume +106.6% vs normal; last close ₹1,251.00, -18.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, consolidation |
| Base on top of base | 2025-09-02 | Breakout on 2026-01-05 over the pivot ₹1,470.00 on volume +84.2% vs normal; last close ₹1,251.00, -14.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs in base |
| Cup with handle | 2025-09-04 | Breakout on 2026-01-02 over the pivot ₹1,425.90 on volume +34.3% vs normal; last close ₹1,251.00, -12.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, breakout volume, three bottoms, rs in base |
| Double bottom | 2025-10-23 | Breakout on 2026-01-02 over the pivot ₹1,425.90 on volume +34.3% vs normal; last close ₹1,251.00, -12.3% from the pivot — since fallen below the base's last low (another base of the same kind, from 2025-09-04, broke out the same day) | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
