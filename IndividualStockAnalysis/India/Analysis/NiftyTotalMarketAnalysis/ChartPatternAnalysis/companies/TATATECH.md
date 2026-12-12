# TATATECH — Tata Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 15 sessions; pivot ₹735.75 is 6.8% above the last close ₹688.95.** Does not qualify — fails vs market, base length, shakeout, upper half, above 10wk, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TATATECH.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +3.4%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-11-30 (3.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.53x the average day of the 10 weeks before them — lighter — week by week 0.65x → 0.36x → 0.60x (mixed), while the price went -5.4%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,232,830 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 796,046 | 0.65x | -3.1% |
| 2026-12-04 | 5 | 441,599 | 0.36x | +0.6% |
| 2026-12-11 | 5 | 739,241 | 0.60x | -2.9% |
| **The 3 weeks** | 14 | 649,171 | **0.53x** | **-5.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹688.95 | ₹891.00 | ₹507.40 | 22.7% | ₹691.74 | ₹734.99 | 1,115,859 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹807.55 | 2026-10-15 | ₹807.55 |
| cup low −21% ₹641.50 | 2026-10-30 | ₹641.50 |
| Pivot | 2026-11-20 | ₹735.75 |
| Last close | 2026-12-11 | ₹688.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.4% under the year's high ₹891.00 (2026-08-11); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 59.2% from ₹507.40 (2026-03-30) to ₹807.55 (2026-10-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 12.0%, 6.3%, 3.4%, 6.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 29.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.6% from the left peak ₹807.55 (2026-10-15) to the low ₹641.50 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.6% against the Nifty 500's 3.8% over the same weeks: 5.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 6 weekly closes (66.7%) in its lower third (≤ ₹696.85) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.9 months, 2026-10-15 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-20 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹687.15 on 2026-12-11, 0.1% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 40.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹687.15 against the base's midpoint ₹724.52 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹687.15 against the 10-week average ₹691.74 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.6% from the pivot ₹735.75 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹735.75 is 8.9% below the left peak ₹807.55 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 20.6% down from the top, 0.5 months from the start (2026-10-15) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.0 weeks, 2026-10-15 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 94 (first third = 100); -12.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.4% over 14 weeks (2026-08-07 → 2026-11-13) and has improved for 4 weeks since; still 22.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -5.8%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-20 | Flat base forming for 15 sessions; pivot ₹735.75 is 6.8% above the last close ₹688.95 | no | clear uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-06-09 | Breakout on 2026-08-06 over the pivot ₹777.00 on volume +518.5% vs normal; last close ₹688.95, -11.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, above 10wk, no wedge |
| Base on top of base | 2026-06-08 | Breakout on 2026-08-06 over the pivot ₹784.00 on volume +518.5% vs normal; last close ₹688.95, -12.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Cup with handle | 2026-01-08 | Breakout on 2026-05-19 over the pivot ₹659.80 on volume +157.0% vs normal; last close ₹688.95, +4.4% from the pivot | no | clear uptrend, prior uptrend, rounded, shakeout, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
