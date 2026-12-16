# SANSTAR — SANSTAR LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 21 sessions; pivot ₹105.69 is 14.2% above the last close ₹92.52.** Does not qualify — fails clear uptrend, vs market, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SANSTAR.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,153). It ranks 1,153 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +1.2%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-07-26 (2.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.68x the average day of the 10 weeks before them — lighter — week by week 0.71x → 0.75x → 0.42x (mixed), while the price went -3.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (171,004 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 121,280 | 0.71x | -2.6% |
| 2026-12-11 | 5 | 127,769 | 0.75x | -0.1% |
| 2026-12-15 (in progress) | 2 | 71,398 | 0.42x | -0.8% |
| **The 3 weeks** | 12 | 115,670 | **0.68x** | **-3.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹92.52 | ₹137.49 | ₹74.30 | 32.7% | ₹94.93 | ₹106.45 | 164,862 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹117.00 | 2026-09-18 | ₹117.00 |
| cup low −25% ₹88.27 | 2026-10-30 | ₹88.27 |
| Pivot | 2026-11-16 | ₹105.69 |
| Last close | 2026-12-15 | ₹92.52 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.9% under the year's high ₹137.49 (2026-06-24) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 57.5% from ₹74.30 (2026-04-02) to ₹117.00 (2026-09-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 10.4%, 5.0%, 5.4%, 5.7%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 87.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.6% from the left peak ₹117.00 (2026-09-18) to the low ₹88.27 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.6% against the Nifty 500's 6.6% over the same weeks: 3.7x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 10 weekly closes (50.0%) in its lower third (≤ ₹97.85) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.9 months, 2026-09-18 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹90.39 on 2026-12-15, 5.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 53.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹90.39 against the base's midpoint ₹102.63 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹90.39 against the 10-week average ₹94.93 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 14.5% from the pivot ₹105.69 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹105.69 is 9.7% below the left peak ₹117.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.6% down from the top, 1.4 months from the start (2026-09-18) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.0 weeks, 2026-09-18 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 88 then 82 (first third = 100); -24.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 29.3% over 25 weeks (2026-06-25 → 2026-12-15) and has improved for 0 weeks since; still 29.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -21.4%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-18 | Right side of the W forming for 60 sessions; pivot ₹105.69 is 14.2% above the last close ₹92.52 | no | clear uptrend, vs market, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-16 | Flat base forming for 21 sessions; pivot ₹105.69 is 14.2% above the last close ₹92.52 | no | clear uptrend, flat length, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-08-03 | Breakout on 2026-09-17 over the pivot ₹114.90 on volume +23.6% vs normal; last close ₹92.52, -19.5% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, breakout volume, consolidation, rs recovery |
| Double bottom | 2026-08-03 | Breakout on 2026-09-17 over the pivot ₹114.90 on volume +23.6% vs normal; last close ₹92.52, -19.5% from the pivot | no | vs market, base length, second bottom, breakout volume, consolidation, rs recovery |
| Base on top of base | 2026-05-21 | Breakout on 2026-06-22 over the pivot ₹121.99 on volume +308.9% vs normal; last close ₹92.52, -24.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2025-06-30 | Breakout on 2026-05-18 over the pivot ₹105.00 on volume +2532.7% vs normal; last close ₹92.52, -11.9% from the pivot | no | clear uptrend, vs market, base length, three bottoms |
| Double bottom | 2025-10-27 | Breakout on 2025-12-31 over the pivot ₹94.40 on volume +221.4% vs normal; last close ₹92.52, -2.0% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
