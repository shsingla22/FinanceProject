# GEOJITFSL — GEOJIT FINANCIAL SER L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-08-13 over the pivot ₹79.80 on volume +122.3% vs normal; last close ₹78.47, -1.7% from the pivot.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, consolidation, rs recovery.

**§11:** -1.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/GEOJITFSL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,128). It ranks 1,128 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +10.1%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-07-01 (21.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 18.40x the average day of the 10 weeks before them — heavier — week by week 44.93x → 4.06x → 1.17x (falling), while the price went +10.6%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (251,964 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 11,320,573 | 44.93x | +10.3% |
| 2026-12-04 | 5 | 1,022,633 | 4.06x | +4.3% |
| 2026-12-08 (in progress) | 2 | 295,802 | 1.17x | -3.9% |
| **The 3 weeks** | 11 | 4,635,187 | **18.40x** | **+10.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹78.47 | ₹86.50 | ₹50.86 | 9.3% | ₹74.02 | ₹77.03 | 1,200,267 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹83.92 | 2026-07-20 | ₹83.92 |
| cup low −14% ₹72.10 | 2026-07-28 | ₹72.10 |
| Pivot | 2026-08-06 | ₹79.80 |
| Breakout | 2026-08-13 | ₹79.90 |
| Last close | 2026-12-08 | ₹78.47 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 2.5% under the year's high ₹86.04 (2025-07-10); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 65.0% from ₹50.86 (2026-03-30) to ₹83.92 (2026-07-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 5.1%, 8.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 84.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.1% from the left peak ₹83.92 (2026-07-20) to the low ₹72.10 (2026-07-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.1% against the Nifty 500's 1.9% over the same weeks: 7.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 3 weekly closes (0.0%) in its lower third (≤ ₹76.04) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-07-20 to 2026-08-13 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-08-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹74.67 on 2026-08-12, 2.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 54.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹74.67 against the base's midpoint ₹78.01 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹74.67 against the 10-week average ₹77.98 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.4% from the pivot ₹79.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹79.80 is 4.9% below the left peak ₹83.92 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +122.3% against the 50-day average on 2026-08-13 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹79.90, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.1% down from the top, 0.3 months from the start (2026-07-20) to the low (2026-07-28) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-07-20 to 2026-08-12 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-24), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 100 (first third = 100); -1.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.6% over 26 weeks (2025-09-26 → 2026-03-27) and has improved for 20 weeks since; still 5.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-12: the stock +8.6%, the Nifty 500 +1.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.8% over the base's last 6 weeks | ❌ **fail** |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
