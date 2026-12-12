# HCLTECH — HCL Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-07 over the pivot ₹1,468.60 on volume +75.6% vs normal; last close ₹1,555.00, +5.9% from the pivot.** Does not qualify — fails clear uptrend, depth, vs market, rounded, base length, upper half.

**§11:** +5.9% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/HCLTECH.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -4.9%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-01-06 (26.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.10x the average day of the 10 weeks before them — about the same — week by week 0.98x → 0.95x → 1.71x (mixed), while the price went +15.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,924,641 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 3,842,208 | 0.98x | +5.9% |
| 2026-12-04 | 5 | 3,746,576 | 0.95x | +1.0% |
| 2026-12-08 (in progress) | 2 | 6,703,432 | 1.71x | +8.1% |
| **The 3 weeks** | 11 | 4,318,962 | **1.10x** | **+15.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,555.00 | ₹1,780.10 | ₹1,030.00 | 12.7% | ₹1,402.93 | ₹1,286.13 | 4,199,277 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,469.00 | 2026-11-06 | ₹1,469.00 |
| cup low −11% ₹1,309.40 | 2026-11-19 | ₹1,309.40 |
| Pivot | 2026-11-26 | ₹1,468.60 |
| Breakout | 2026-12-07 | ₹1,512.00 |
| Last close | 2026-12-08 | ₹1,555.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.5% under the year's high ₹1,780.10 (2026-02-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 42.6% from ₹1,030.00 (2026-07-01) to ₹1,469.00 (2026-11-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.3%; the stock's usual weekly range 5.6%); ranges 8.5%, 5.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 98.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.9% from the left peak ₹1,469.00 (2026-11-06) to the low ₹1,309.40 (2026-11-19) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.9% against the Nifty 500's 1.0% over the same weeks: 11.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹1,362.60) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.0 months, 2026-11-06 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-11-26 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,369.20 on 2026-12-03, 1.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 88.6% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,369.20 against the base's midpoint ₹1,389.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,369.20 against the 10-week average ₹1,365.71 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.8% from the pivot ₹1,468.60 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,468.60 is 0.0% below the left peak ₹1,469.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +75.6% against the 50-day average on 2026-12-07 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,512.00, +3.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.9% down from the top, 0.4 months from the start (2026-11-06) to the low (2026-11-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-06 to 2026-12-04 — a square box (4–7 weeks, 10.9% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 100 (first third = 100); -2.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 36.7% over 22 weeks (2026-01-23 → 2026-06-25) and has improved for 23 weeks since; still 20.5% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-04: the stock +23.2%, the Nifty 500 +7.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-21 | Breakout on 2026-12-07 over the pivot ₹1,469.00 on volume +75.6% vs normal; last close ₹1,555.00, +5.9% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-04-15 | Breakout on 2026-10-16 over the pivot ₹1,379.80 on volume +117.0% vs normal; last close ₹1,555.00, +12.7% from the pivot | no | clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Base on top of base | 2026-08-03 | Breakout on 2026-10-16 over the pivot ₹1,379.80 on volume +117.0% vs normal; last close ₹1,555.00, +12.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Double bottom | 2026-08-11 | Breakout on 2026-10-13 over the pivot ₹1,290.00 on volume +845.5% vs normal; last close ₹1,555.00, +20.5% from the pivot | no | clear uptrend, base length, rs recovery, rs outperform |
| Flat base | 2026-06-02 | Breakout on 2026-07-24 over the pivot ₹1,257.00 on volume +52.6% vs normal; last close ₹1,555.00, +23.7% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Double bottom | 2026-06-02 | Breakout on 2026-07-13 over the pivot ₹1,173.60 on volume +131.7% vs normal; last close ₹1,555.00, +32.5% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, consolidation, rs recovery, rs outperform |
| Flat base | 2025-12-08 | Breakout on 2026-01-16 over the pivot ₹1,697.60 on volume +25.5% vs normal; last close ₹1,555.00, -8.4% from the pivot — since fallen below the base's last low | no | clear uptrend, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
