# MSTCLTD — MSTC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-09-07 over the pivot ₹763.00 on volume +104.9% vs normal; last close ₹611.55, -19.8% from the pivot — since fallen below the base's last low.** Does not qualify — fails vs market, base length, shakeout.

**§11:** -19.9% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MSTCLTD.png)

**The market around it.** It ranks 816 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +26.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-03-29 (7.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.41x the average day of the 10 weeks before them — lighter — week by week 0.50x → 0.36x → 0.29x (falling), while the price went -7.1%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (455,654 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 228,619 | 0.50x | -1.8% |
| 2026-12-11 | 5 | 163,212 | 0.36x | -3.0% |
| 2026-12-15 (in progress) | 2 | 130,464 | 0.29x | -2.4% |
| **The 3 weeks** | 12 | 185,007 | **0.41x** | **-7.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹611.55 | ₹805.00 | ₹362.15 | 24.0% | ₹633.61 | ₹645.50 | 429,950 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹743.90 | 2026-07-06 | ₹743.90 |
| cup low −23% ₹570.00 | 2026-08-11 | ₹570.00 |
| Pivot | 2026-08-31 | ₹763.00 |
| Breakout | 2026-09-07 | ₹785.65 |
| Last close | 2026-12-15 | ₹611.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 105.4% from ₹362.15 (2026-03-30) to ₹743.90 (2026-07-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.8%; the stock's usual weekly range 8.1%); ranges 14.1%, 8.0%, 7.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-07) traded 33.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.4% from the left peak ₹743.90 (2026-07-06) to the low ₹570.00 (2026-08-11) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.4% against the Nifty 500's 2.2% over the same weeks: 10.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 7 weekly closes (71.4%) in its lower third (≤ ₹627.97) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.1 months, 2026-07-06 to 2026-09-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-08-31 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹708.55 on 2026-09-02, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 37.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹708.55 against the base's midpoint ₹656.95 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹708.55 against the 10-week average ₹656.38 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.1% from the pivot ₹763.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹763.00 is -2.6% ABOVE the left peak ₹743.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +104.9% against the 50-day average on 2026-09-07 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹785.65, +3.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.4% down from the top, 1.2 months from the start (2026-07-06) to the low (2026-08-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.0 weeks, 2026-07-06 to 2026-09-04 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-17), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 114 (first third = 100); +9.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-04) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-04: the stock +63.1%, the Nifty 500 +1.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +19.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-02-11 | Breakout on 2026-06-04 over the pivot ₹493.00 on volume +5650.5% vs normal; last close ₹611.55, +24.0% from the pivot | no | clear uptrend, prior uptrend, rounded, handle length, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Double bottom | 2026-04-17 | Breakout on 2026-06-04 over the pivot ₹464.00 on volume +5650.5% vs normal; last close ₹611.55, +31.8% from the pivot | no | clear uptrend, vs market, base length, consolidation, rs recovery, rs outperform |
| Flat base | 2026-04-17 | Breakout on 2026-06-04 over the pivot ₹493.00 on volume +5650.5% vs normal; last close ₹611.55, +24.0% from the pivot | no | clear uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
