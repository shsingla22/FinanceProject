# SPAL — S. P. APPARELS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-10 over the pivot ₹205.20 on volume +981.2% vs normal; last close ₹216.75, +5.6% from the pivot.** Does not qualify — fails clear uptrend, vs market, rounded, shakeout, no wedge, rs recovery.

**§11:** +5.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SPAL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,105). It ranks 1,105 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +52.5%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-08-12 (10.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 9.05x the average day of the 10 weeks before them — heavier — week by week 8.87x → 8.60x → 10.65x (mixed), while the price went +17.6%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (206,744 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,833,129 | 8.87x | +4.6% |
| 2026-12-11 | 5 | 1,778,690 | 8.60x | +2.9% |
| 2026-12-15 (in progress) | 2 | 2,201,486 | 10.65x | +9.1% |
| **The 3 weeks** | 12 | 1,871,839 | **9.05x** | **+17.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹216.75 | ₹244.38 | ₹120.00 | 11.3% | ₹184.65 | ₹192.31 | 613,665 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹218.76 | 2026-09-07 | ₹218.76 |
| cup low −26% ₹161.36 | 2026-10-23 | ₹161.36 |
| Pivot | 2026-11-30 | ₹205.20 |
| Breakout | 2026-12-10 | ₹214.05 |
| Last close | 2026-12-15 | ₹216.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.5% under the year's high ₹244.38 (2026-07-09) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 82.3% from ₹120.00 (2026-01-20) to ₹218.76 (2026-09-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 11.7%, 4.9%, 9.6%, 21.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 37.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04, 2026-12-11); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.2% from the left peak ₹218.76 (2026-09-07) to the low ₹161.36 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.2% against the Nifty 500's 7.5% over the same weeks: 3.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 11 weekly closes (36.4%) in its lower third (≤ ₹180.49) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.1 months, 2026-09-07 to 2026-12-10 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹190.31 on 2026-12-01, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 248.3% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹190.31 against the base's midpoint ₹190.06 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹190.31 against the 10-week average ₹180.00 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.3% from the pivot ₹205.20 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹205.20 is 6.2% below the left peak ₹218.76 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +981.2% against the 50-day average on 2026-12-10 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹214.05, +4.3% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 26.2% down from the top, 1.5 months from the start (2026-09-07) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.8 weeks, 2026-09-07 to 2026-12-09 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 89 then 91 (first third = 100); -9.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.2% over 16 weeks (2026-07-10 → 2026-10-30) and has improved for 6 weeks since; still 18.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-09: the stock +19.3%, the Nifty 500 +8.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +9.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-02-13 | Breakout on 2026-06-03 over the pivot ₹167.49 on volume +62.2% vs normal; last close ₹216.75, +29.4% from the pivot | no | clear uptrend, vs market, rounded, upper half, above 10wk, handle drop |
| Saucer with handle | 2025-11-17 | Breakout on 2026-06-03 over the pivot ₹167.49 on volume +62.2% vs normal; last close ₹216.75, +29.4% from the pivot | no | clear uptrend, saucer shallow, rounded, vs market, upper half, above 10wk |
| Base on top of base | 2026-02-03 | Breakout on 2026-06-03 over the pivot ₹167.49 on volume +62.2% vs normal; last close ₹216.75, +29.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Cup with handle | 2026-05-07 | Breakout on 2026-06-02 over the pivot ₹160.74 on volume -4.8% vs normal; last close ₹216.75, +34.8% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation |
| Ascending base | 2026-02-09 | Breakout on 2026-05-06 over the pivot ₹162.76 on volume -42.1% vs normal; last close ₹216.75, +33.2% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, breakout volume, rs recovery |
| Flat base | 2025-12-23 | Breakout on 2026-02-03 over the pivot ₹149.40 on volume +1203.4% vs normal; last close ₹216.75, +45.1% from the pivot | no | clear uptrend, prior uptrend, flat depth, sideways, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
