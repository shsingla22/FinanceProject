# PRAJIND — Praj Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-04-15 over the pivot ₹351.85 on volume -34.0% vs normal; last close ₹255.91, -27.3% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, breakout volume, rs recovery.

**§11:** -27.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/PRAJIND.png)

**The market around it.** It ranks 776 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -19.3%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-10-11 (31.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 7.07x the average day of the 10 weeks before them — heavier — week by week 12.60x → 4.76x → 1.80x (falling), while the price went +9.4%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (740,375 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 9,328,063 | 12.60x | +9.3% |
| 2026-12-04 | 5 | 3,520,969 | 4.76x | +0.3% |
| 2026-12-08 (in progress) | 2 | 1,330,168 | 1.80x | -0.1% |
| **The 3 weeks** | 11 | 5,234,312 | **7.07x** | **+9.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹255.91 | ₹427.65 | ₹224.01 | 40.2% | ₹257.65 | ₹311.03 | 1,780,745 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹357.80 | 2025-12-16 | ₹357.80 |
| cup low −24% ₹273.00 | 2026-01-27 | ₹273.00 |
| Pivot | 2026-04-07 | ₹351.85 |
| Breakout | 2026-04-15 | ₹352.45 |
| Last close | 2026-12-08 | ₹255.91 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 59.1% under the year's high ₹875.00 (2025-01-01) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.9% from ₹293.40 (2025-12-09) to ₹357.80 (2025-12-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 8.4%, 8.7%, 8.0%, 8.1%, 6.3%, 8.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-06) traded 20.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-13, 2026-02-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.7% from the left peak ₹357.80 (2025-12-16) to the low ₹273.00 (2026-01-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.7% against the Nifty 500's 5.8% over the same weeks: 4.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 9 weekly closes (33.3%) in its lower third (≤ ₹301.27) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.9 months, 2025-12-16 to 2026-04-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-04-07 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹328.05 on 2026-04-13, 2.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 32.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹328.05 against the base's midpoint ₹315.40 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹328.05 against the 10-week average ₹319.22 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.8% from the pivot ₹351.85 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹351.85 is 1.7% below the left peak ₹357.80 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -34.0% against the 50-day average on 2026-04-15 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹352.45, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.7% down from the top, 1.4 months from the start (2025-12-16) to the low (2026-01-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.8 weeks, 2025-12-16 to 2026-04-13 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-01-23, 2026-03-06), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 112 (first third = 100); +6.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 47.3% over 41 weeks (2025-04-25 → 2026-02-06) and has improved for 10 weeks since; still 33.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-04-13: the stock -3.7%, the Nifty 500 -4.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +14.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-02-10 | Breakout on 2026-04-15 over the pivot ₹351.85 on volume -34.0% vs normal; last close ₹255.91, -27.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, breakout volume, rs recovery |
| Double bottom | 2026-02-10 | Breakout on 2026-04-06 over the pivot ₹343.65 on volume -31.2% vs normal; last close ₹255.91, -25.5% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
