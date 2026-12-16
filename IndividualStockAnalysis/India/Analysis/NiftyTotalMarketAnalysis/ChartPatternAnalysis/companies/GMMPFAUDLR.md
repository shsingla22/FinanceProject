# GMMPFAUDLR — GMM Pfaudler Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-14 over the pivot ₹1,553.50 on volume +180.2% vs normal; last close ₹1,601.50, +3.1% from the pivot.** Does not qualify — fails vs market, shakeout, rs recovery.

**§11:** +3.1% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/GMMPFAUDLR.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +50.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-03-05 (8.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹735.00 on 2026-06-11, with the Nifty 500 in a correction, and is +117.9% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.77x the average day of the 10 weeks before them — heavier — week by week 4.16x → 1.21x → 3.17x (mixed), while the price went +28.9%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (236,336 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 982,123 | 4.16x | +15.8% |
| 2026-12-11 | 5 | 287,052 | 1.21x | +5.1% |
| 2026-12-15 (in progress) | 2 | 749,102 | 3.17x | +5.8% |
| **The 3 weeks** | 12 | 653,673 | **2.77x** | **+28.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,601.50 | ₹1,622.90 | ₹735.00 | 1.3% | ₹1,312.24 | ₹1,110.27 | 308,806 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,533.60 | 2026-09-21 | ₹1,533.60 |
| cup low −28% ₹1,111.10 | 2026-11-06 | ₹1,111.10 |
| Pivot | 2026-12-07 | ₹1,553.50 |
| Breakout | 2026-12-14 | ₹1,571.00 |
| Last close | 2026-12-15 | ₹1,601.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 108.7% from ₹735.00 (2026-06-11) to ₹1,533.60 (2026-09-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 19.9%, 10.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 42.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 27.5% from the left peak ₹1,533.60 (2026-09-21) to the low ₹1,111.10 (2026-11-06) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 27.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.5% against the Nifty 500's 6.6% over the same weeks: 4.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 6 of the cup's 11 weekly closes (54.5%) in its lower third (≤ ₹1,251.93) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.8 months, 2026-09-21 to 2026-12-14 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-07 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,450.10 on 2026-12-11, -4.2% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 61.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,450.10 against the base's midpoint ₹1,322.35 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,450.10 against the 10-week average ₹1,282.07 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.7% from the pivot ₹1,553.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,553.50 is -1.3% ABOVE the left peak ₹1,533.60 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +180.2% against the 50-day average on 2026-12-14 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,571.00, +1.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 27.5% down from the top, 1.5 months from the start (2026-09-21) to the low (2026-11-06) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.4 weeks, 2026-09-21 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 85 then 89 (first third = 100); -6.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.7% over 8 weeks (2026-09-25 → 2026-11-20) and has improved for 3 weeks since; still 6.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +105.0%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +12.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-04 | Breakout on 2026-12-01 over the pivot ₹1,348.00 on volume +742.9% vs normal; last close ₹1,601.50, +18.8% from the pivot | no | clear uptrend, flat length, flat depth, consolidation, rs recovery |
| Flat base | 2026-06-22 | Breakout on 2026-07-27 over the pivot ₹828.75 on volume -17.1% vs normal; last close ₹1,601.50, +93.2% from the pivot | no | clear uptrend, prior uptrend, flat length, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-02-03 | Breakout on 2026-04-13 over the pivot ₹913.85 on volume -75.0% vs normal; last close ₹1,601.50, +75.2% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
