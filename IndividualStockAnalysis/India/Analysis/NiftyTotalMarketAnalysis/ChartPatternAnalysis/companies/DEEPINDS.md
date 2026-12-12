# DEEPINDS — DEEP INDUSTRIES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-10-07 over the pivot ₹794.90 on volume +20.4% vs normal; last close ₹621.80, -21.8% from the pivot — since fallen below the base's last low.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, breakout volume, consolidation.

**§11:** -21.8% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/DEEPINDS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 835). It ranks 835 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +40.8%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-04-27 (5.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.45x the average day of the 10 weeks before them — lighter — week by week 0.43x → 0.47x → 0.47x (rising), while the price went -2.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (307,083 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 130,512 | 0.43x | -2.8% |
| 2026-12-04 | 5 | 142,942 | 0.47x | -0.4% |
| 2026-12-08 (in progress) | 2 | 142,944 | 0.47x | +0.9% |
| **The 3 weeks** | 11 | 138,422 | **0.45x** | **-2.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹621.80 | ₹825.00 | ₹330.00 | 24.6% | ₹662.62 | ₹618.22 | 257,495 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹825.00 | 2026-09-09 | ₹825.00 |
| cup low −17% ₹688.00 | 2026-09-16 | ₹688.00 |
| Pivot | 2026-09-29 | ₹794.90 |
| Breakout | 2026-10-07 | ₹795.60 |
| Last close | 2026-12-08 | ₹621.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 150.0% from ₹330.00 (2026-03-13) to ₹825.00 (2026-09-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.5%; the stock's usual weekly range 9.2%); ranges 9.1%, 9.9%, 10.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 59.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.6% from the left peak ₹825.00 (2026-09-09) to the low ₹688.00 (2026-09-16) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.6% against the Nifty 500's 2.1% over the same weeks: 7.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 3 weekly closes (0.0%) in its lower third (≤ ₹733.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-09-09 to 2026-10-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-09-29 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹720.70 on 2026-10-01, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 32.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹720.70 against the base's midpoint ₹756.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹720.70 against the 10-week average ₹710.13 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.3% from the pivot ₹794.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹794.90 is 3.6% below the left peak ₹825.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +20.4% against the 50-day average on 2026-10-07 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹795.60, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.6% down from the top, 0.2 months from the start (2026-09-09) to the low (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-09-09 to 2026-10-06 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 104 then 102 (first third = 100); -0.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.4% under its 52-week high (2026-09-25) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-06: the stock +70.7%, the Nifty 500 +6.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +17.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-15 | Breakout on 2026-06-02 over the pivot ₹511.50 on volume +88.3% vs normal; last close ₹621.80, +21.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs recovery |
| Double bottom | 2025-11-07 | Breakout on 2026-04-01 over the pivot ₹432.95 on volume +17.3% vs normal; last close ₹621.80, +43.6% from the pivot | no | clear uptrend, vs market, middle, breakout volume, heavy selling, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
