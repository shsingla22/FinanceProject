# ABB — ABB India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-07-16 over the pivot ₹7,340.00 on volume +558.6% vs normal; last close ₹7,509.50, +2.3% from the pivot.** Does not qualify — fails vs market, rounded, handle length, upper half, above 10wk.

**§11:** +2.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ABB.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +44.9%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-02-08 (31.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.88x the average day of the 10 weeks before them — about the same — week by week 0.70x → 1.18x → 0.51x (mixed), while the price went +8.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (300,213 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 210,677 | 0.70x | +1.8% |
| 2026-12-04 | 5 | 353,902 | 1.18x | +5.4% |
| 2026-12-08 (in progress) | 2 | 152,949 | 0.51x | +0.9% |
| **The 3 weeks** | 11 | 265,284 | **0.88x** | **+8.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹7,509.50 | ₹7,924.50 | ₹4,637.50 | 5.2% | ₹6,899.50 | ₹7,105.27 | 305,282 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹7,822.50 | 2026-04-22 | ₹7,822.50 |
| cup low −21% ₹6,171.50 | 2026-05-12 | ₹6,171.50 |
| Pivot | 2026-05-29 | ₹7,340.00 |
| Breakout | 2026-07-16 | ₹7,667.50 |
| Last close | 2026-12-08 | ₹7,509.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 68.7% from ₹4,637.50 (2026-01-21) to ₹7,822.50 (2026-04-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.8%; the stock's usual weekly range 4.7%); ranges 7.0%, 6.7%, 5.1%, 7.4%, 5.6%, 16.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 85.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17); 1 such down week(s) (2026-05-15) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.1% from the left peak ₹7,822.50 (2026-04-22) to the low ₹6,171.50 (2026-05-12) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.1% against the Nifty 500's 3.9% over the same weeks: 5.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 6 weekly closes (33.3%) in its lower third (≤ ₹6,721.83) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.8 months, 2026-04-22 to 2026-07-16 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 33 sessions (6.6 weeks) from 2026-05-29 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹6,653.00 on 2026-06-11, 4.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 43.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹6,653.00 against the base's midpoint ₹6,997.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹6,653.00 against the 10-week average ₹6,967.00 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.4% from the pivot ₹7,340.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹7,340.00 is 6.2% below the left peak ₹7,822.50 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +558.6% against the 50-day average on 2026-07-16 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹7,667.50, +4.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.1% down from the top, 0.7 months from the start (2026-04-22) to the low (2026-05-12) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.6 weeks, 2026-04-22 to 2026-07-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-05-15); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-05-15), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 99 (first third = 100); -4.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.6% under its 52-week high (2026-04-24) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-15: the stock +36.0%, the Nifty 500 -3.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-29 | Breakout on 2026-07-16 over the pivot ₹7,340.00 on volume +558.6% vs normal; last close ₹7,509.50, +2.3% from the pivot | no | rs in base |
| Flat base | 2026-03-13 | Breakout on 2026-04-08 over the pivot ₹6,554.00 on volume +36.9% vs normal; last close ₹7,509.50, +14.6% from the pivot | no | clear uptrend, flat length, breakout volume, consolidation |
| Base on top of base | 2026-02-20 | Breakout on 2026-03-11 over the pivot ₹6,250.00 on volume +51.0% vs normal; last close ₹7,509.50, +20.2% from the pivot | no | clear uptrend, prior uptrend, second length, consolidation |
| Flat base | 2025-09-18 | Breakout on 2026-01-29 over the pivot ₹5,471.30 on volume +1318.5% vs normal; last close ₹7,509.50, +37.3% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform |
| Base on top of base | 2025-12-12 | Breakout on 2026-01-29 over the pivot ₹5,368.00 on volume +1318.5% vs normal; last close ₹7,509.50, +39.9% from the pivot | no | clear uptrend, prior uptrend, on top, rs in base, rs recovery, rs outperform |
| Cup with handle | 2025-09-18 | Breakout on 2025-12-12 over the pivot ₹5,264.50 on volume -9.2% vs normal; last close ₹7,509.50, +42.6% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, upper half, above 10wk, breakout volume, rs recovery, rs outperform |
| Double bottom | 2025-09-18 | Breakout on 2025-12-12 over the pivot ₹5,264.50 on volume -9.2% vs normal; last close ₹7,509.50, +42.6% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, upper half, above 10wk, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
