# TEMPSENS — TEMPSENS INST (INDIA) LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-10 over the pivot ₹568.00 on volume +30.3% vs normal; last close ₹554.70, -2.3% from the pivot.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, handle drop, breakout volume, rs in base.

**§11:** -2.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/TEMPSENS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 884). It ranks 884 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -5.4%, Nifty 500 +3.0%, Nifty Microcap 250 -5.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-08-28 (0.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.77x the average day of the 10 weeks before them — about the same — week by week 0.25x → 1.29x → 0.66x (mixed), while the price went +8.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,886,061 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 468,735 | 0.25x | -6.6% |
| 2026-12-04 | 5 | 2,434,579 | 1.29x | +8.7% |
| 2026-12-11 | 5 | 1,235,900 | 0.66x | +6.3% |
| **The 3 weeks** | 14 | 1,444,810 | **0.77x** | **+8.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹554.70 | ₹634.85 | ₹470.50 | 12.6% | ₹525.25 | — | 1,685,201 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹615.00 | 2026-10-13 | ₹615.00 |
| cup low −23% ₹470.50 | 2026-11-02 | ₹470.50 |
| Pivot | 2026-11-03 | ₹568.00 |
| Breakout | 2026-12-10 | ₹573.85 |
| Last close | 2026-12-11 | ₹554.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 30 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 30 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 43.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.5% from the left peak ₹615.00 (2026-10-13) to the low ₹470.50 (2026-11-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.5% against the Nifty 500's 3.8% over the same weeks: 6.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹518.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.9 months, 2026-10-13 to 2026-12-10 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 26 sessions (5.2 weeks) from 2026-11-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹476.30 on 2026-11-27, 2.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | — | — n/a |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹476.30 against the base's midpoint ₹542.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹476.30 against the 10-week average ₹521.25 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 16.1% from the pivot ₹568.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹568.00 is 7.6% below the left peak ₹615.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +30.3% against the 50-day average on 2026-12-10 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹573.85, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.5% down from the top, 0.7 months from the start (2026-10-13) to the low (2026-11-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.0 weeks, 2026-10-13 to 2026-12-09 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 92 (first third = 100); -9.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | under six months of RS history | — n/a |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-13 | Breakout on 2026-12-10 over the pivot ₹568.00 on volume +30.3% vs normal; last close ₹554.70, -2.3% from the pivot | no | vs market, base length, second bottom, breakout volume, rs in base |
| Flat base | 2026-11-03 | Breakout on 2026-12-10 over the pivot ₹568.00 on volume +30.3% vs normal; last close ₹554.70, -2.3% from the pivot | no | flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
