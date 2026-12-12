# ACE — Action Construction Equipment Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-26 over the pivot ₹1,258.00 on volume +876.4% vs normal; last close ₹1,332.30, +5.9% from the pivot.** Does not qualify — fails vs market, rounded, base length, shakeout, no wedge.

**§11:** +5.9% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ACE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +35.8%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-09-26 (20.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.89x the average day of the 10 weeks before them — heavier — week by week 3.55x → 1.04x → 0.70x (falling), while the price went +13.8%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (362,876 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,286,870 | 3.55x | +13.3% |
| 2026-12-04 | 5 | 375,816 | 1.04x | -0.4% |
| 2026-12-08 (in progress) | 2 | 253,044 | 0.70x | +0.9% |
| **The 3 weeks** | 11 | 684,786 | **1.89x** | **+13.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,332.30 | ₹1,368.00 | ₹745.10 | 2.6% | ₹1,179.76 | ₹1,095.36 | 409,799 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,268.00 | 2026-09-21 | ₹1,268.00 |
| cup low −23% ₹979.20 | 2026-10-26 | ₹979.20 |
| Pivot | 2026-11-13 | ₹1,258.00 |
| Breakout | 2026-11-26 | ₹1,295.00 |
| Last close | 2026-12-08 | ₹1,332.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 70.2% from ₹745.10 (2026-03-30) to ₹1,268.00 (2026-09-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 17.3%, 9.2%, 3.7%, 12.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 80.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.8% from the left peak ₹1,268.00 (2026-09-21) to the low ₹979.20 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.8% against the Nifty 500's 6.6% over the same weeks: 3.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 7 weekly closes (28.6%) in its lower third (≤ ₹1,075.47) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.2 months, 2026-09-21 to 2026-11-26 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-11-13 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,156.20 on 2026-11-18, 0.4% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 64.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,156.20 against the base's midpoint ₹1,123.60 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,156.20 against the 10-week average ₹1,150.59 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.1% from the pivot ₹1,258.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,258.00 is 0.8% below the left peak ₹1,268.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +876.4% against the 50-day average on 2026-11-26 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,295.00, +2.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.8% down from the top, 1.1 months from the start (2026-09-21) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.0 weeks, 2026-09-21 to 2026-11-25 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 88 then 92 (first third = 100); -8.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.1% over 4 weeks (2026-10-01 → 2026-10-30) and has improved for 4 weeks since; still 10.7% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-25: the stock +34.4%, the Nifty 500 +4.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-19 | Breakout on 2026-09-17 over the pivot ₹1,189.00 on volume +40.7% vs normal; last close ₹1,332.30, +12.1% from the pivot | no | depth, vs market, rounded, base length, upper half |
| Base on top of base | 2026-08-18 | Breakout on 2026-09-17 over the pivot ₹1,196.00 on volume +40.7% vs normal; last close ₹1,332.30, +11.4% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend |
| Saucer with handle | 2025-10-21 | Breakout on 2026-08-18 over the pivot ₹1,149.00 on volume +201.3% vs normal; last close ₹1,332.30, +16.0% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, rounded |
| Base on top of base | 2026-06-22 | Breakout on 2026-08-03 over the pivot ₹1,087.50 on volume +59.1% vs normal; last close ₹1,332.30, +22.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2025-10-21 | Breakout on 2026-06-18 over the pivot ₹966.75 on volume +64.9% vs normal; last close ₹1,332.30, +37.8% from the pivot | no | clear uptrend, prior uptrend, base length, middle, shakeout, upper half, above 10wk, no wedge, rs recovery |
| Flat base | 2026-04-22 | Breakout on 2026-06-18 over the pivot ₹966.75 on volume +64.9% vs normal; last close ₹1,332.30, +37.8% from the pivot | no | clear uptrend, prior uptrend, rs recovery |
| Double bottom | 2026-05-08 | Breakout on 2026-06-12 over the pivot ₹926.25 on volume +62.1% vs normal; last close ₹1,332.30, +43.8% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
