# MINDACORP — Minda Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-14 over the pivot ₹762.85 on volume +2064.9% vs normal; last close ₹797.55, +4.5% from the pivot.** Does not qualify — fails vs market, rounded.

**§11:** +4.5% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MINDACORP.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +37.2%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2014-10-16 (12.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹468.50 on 2026-03-12, with the Nifty 500 in a correction, and is +70.2% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 3.35x the average day of the 10 weeks before them — heavier — week by week 1.01x → 0.82x → 15.51x (mixed), while the price went +12.1%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (312,185 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 313,923 | 1.01x | -0.6% |
| 2026-12-11 | 5 | 255,722 | 0.82x | +2.3% |
| 2026-12-15 (in progress) | 2 | 4,842,696 | 15.51x | +10.2% |
| **The 3 weeks** | 12 | 1,044,468 | **3.35x** | **+12.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹797.55 | ₹814.00 | ₹468.50 | 2.0% | ₹701.69 | ₹688.58 | 502,099 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹769.00 | 2026-08-14 | ₹769.00 |
| cup low −25% ₹580.00 | 2026-10-23 | ₹580.00 |
| Pivot | 2026-11-19 | ₹762.85 |
| Breakout | 2026-12-14 | ₹780.60 |
| Last close | 2026-12-15 | ₹797.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 72.8% from ₹445.05 (2025-08-11) to ₹769.00 (2026-08-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 14.0%, 5.6%, 8.2%, 7.7%, 4.8%, 5.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 50.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.6% from the left peak ₹769.00 (2026-08-14) to the low ₹580.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.6% against the Nifty 500's 9.2% over the same weeks: 2.7x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 13 weekly closes (23.1%) in its lower third (≤ ₹643.00) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.0 months, 2026-08-14 to 2026-12-14 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹696.00 on 2026-12-07, 2.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 69.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹696.00 against the base's midpoint ₹674.50 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹696.00 against the 10-week average ₹683.12 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.8% from the pivot ₹762.85 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹762.85 is 0.8% below the left peak ₹769.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +2064.9% against the 50-day average on 2026-12-14 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹780.60, +2.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.6% down from the top, 2.3 months from the start (2026-08-14) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.4 weeks, 2026-08-14 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 99 (first third = 100); -2.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.0% under its 52-week high (2026-11-20) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +14.4%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-19 | Breakout on 2026-12-14 over the pivot ₹762.85 on volume +2064.9% vs normal; last close ₹797.55, +4.5% from the pivot | no | flat length, consolidation |
| Flat base | 2026-07-02 | Breakout on 2026-08-03 over the pivot ₹714.75 on volume +20.1% vs normal; last close ₹797.55, +11.6% from the pivot | no | flat length, breakout volume |
| Base on top of base | 2026-06-04 | Breakout on 2026-06-30 over the pivot ₹691.00 on volume +33.1% vs normal; last close ₹797.55, +15.4% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Cup with handle | 2026-02-05 | Breakout on 2026-05-22 over the pivot ₹554.50 on volume +694.6% vs normal; last close ₹797.55, +43.8% from the pivot (another base of the same kind, from 2026-03-25, broke out the same day) | no | vs market, rounded, handle length, upper half, above 10wk, no wedge, rs in base, rs outperform |
| Double bottom | 2026-03-25 | Breakout on 2026-05-22 over the pivot ₹551.75 on volume +694.6% vs normal; last close ₹797.55, +44.5% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, rs outperform |
| Flat base | 2026-03-25 | Breakout on 2026-05-22 over the pivot ₹554.50 on volume +694.6% vs normal; last close ₹797.55, +43.8% from the pivot | no | clear uptrend, prior uptrend, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
