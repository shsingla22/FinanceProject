# YATHARTH — Yatharth Hospital & Trauma Care Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-03 over the pivot ₹1,138.70 on volume -0.0% vs normal; last close ₹1,084.00, -4.8% from the pivot.** Does not qualify — fails vs market, rounded, base length, shakeout, no wedge, breakout volume, rs recovery.

**§11:** -4.8% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/YATHARTH.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +54.2%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-08-07 (3.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.53x the average day of the 10 weeks before them — lighter — week by week 0.60x → 0.52x → 0.38x (falling), while the price went +0.7%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (372,998 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 223,098 | 0.60x | +6.4% |
| 2026-12-11 | 5 | 192,295 | 0.52x | -4.1% |
| 2026-12-15 (in progress) | 2 | 143,500 | 0.38x | -1.3% |
| **The 3 weeks** | 12 | 196,997 | **0.53x** | **+0.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,084.00 | ₹1,184.00 | ₹538.25 | 8.5% | ₹1,046.02 | ₹953.02 | 302,028 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,184.00 | 2026-09-18 | ₹1,184.00 |
| cup low −25% ₹891.00 | 2026-10-23 | ₹891.00 |
| Pivot | 2026-11-25 | ₹1,138.70 |
| Breakout | 2026-12-03 | ₹1,146.00 |
| Last close | 2026-12-15 | ₹1,084.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 120.0% from ₹538.25 (2026-01-27) to ₹1,184.00 (2026-09-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 13.6%, 4.8%, 7.1%, 7.8%, 8.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 44.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.7% from the left peak ₹1,184.00 (2026-09-18) to the low ₹891.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.7% against the Nifty 500's 6.6% over the same weeks: 3.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 8 weekly closes (25.0%) in its lower third (≤ ₹988.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-18 to 2026-12-03 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,055.05 on 2026-11-26, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 23.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,055.05 against the base's midpoint ₹1,037.50 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,055.05 against the 10-week average ₹1,031.25 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.3% from the pivot ₹1,138.70 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,138.70 is 3.8% below the left peak ₹1,184.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -0.0% against the 50-day average on 2026-12-03 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,146.00, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.7% down from the top, 1.1 months from the start (2026-09-18) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.2 weeks, 2026-09-18 to 2026-12-02 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18, 2026-10-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 93 (first third = 100); -8.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 15.1% over 6 weeks (2026-09-18 → 2026-10-30) and has improved for 5 weeks since; still 8.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-02: the stock +34.5%, the Nifty 500 +6.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-10 | Breakout on 2026-08-25 over the pivot ₹919.50 on volume +181.8% vs normal; last close ₹1,084.00, +17.9% from the pivot (the same base also meets the ascending base rules) | no | second length, market new lows, consolidation |
| Cup with handle | 2026-05-25 | Breakout on 2026-08-10 over the pivot ₹883.40 on volume +277.4% vs normal; last close ₹1,084.00, +22.7% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Flat base | 2026-05-25 | Breakout on 2026-08-10 over the pivot ₹889.90 on volume +277.4% vs normal; last close ₹1,084.00, +21.8% from the pivot | no | clear uptrend |
| Cup with handle | 2026-07-03 | Breakout on 2026-08-06 over the pivot ₹868.55 on volume +17.1% vs normal; last close ₹1,084.00, +24.8% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-07-03 | Breakout on 2026-08-06 over the pivot ₹868.55 on volume +17.1% vs normal; last close ₹1,084.00, +24.8% from the pivot (another base of the same kind, from 2026-05-25, broke out the same day) | no | depth, vs market, base length, second bottom, breakout volume |
| Base on top of base | 2026-04-15 | Breakout on 2026-04-29 over the pivot ₹799.00 on volume +65.4% vs normal; last close ₹1,084.00, +35.7% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs outperform |
| Double bottom | 2026-02-23 | Breakout on 2026-04-10 over the pivot ₹707.00 on volume +52.6% vs normal; last close ₹1,084.00, +53.3% from the pivot | no | clear uptrend, base length, consolidation, rs recovery, rs outperform |
| Flat base | 2026-02-23 | Breakout on 2026-04-10 over the pivot ₹729.00 on volume +52.6% vs normal; last close ₹1,084.00, +48.7% from the pivot | no | clear uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
