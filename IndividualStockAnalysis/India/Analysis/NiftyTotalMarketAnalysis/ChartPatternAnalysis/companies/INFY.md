# INFY — Infosys Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-07 over the pivot ₹1,198.80 on volume +17.8% vs normal; last close ₹1,228.90, +2.5% from the pivot (another base of the same kind, from 2026-11-06, broke out the same day).** Does not qualify — fails clear uptrend, prior uptrend, vs market, upper half, above 10wk, no wedge, breakout volume, rs recovery, rs outperform.

**§11:** +2.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/INFY.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -21.3%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-02-08 (31.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.02x the average day of the 10 weeks before them — about the same — week by week 1.04x → 0.84x → 1.45x (mixed), while the price went +11.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (13,469,424 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 14,036,849 | 1.04x | +4.9% |
| 2026-12-04 | 5 | 11,338,991 | 0.84x | +1.7% |
| 2026-12-08 (in progress) | 2 | 19,488,492 | 1.45x | +4.9% |
| **The 3 weeks** | 11 | 13,801,758 | **1.02x** | **+11.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,228.90 | ₹1,728.00 | ₹980.40 | 28.9% | ₹1,148.60 | ₹1,115.81 | 14,090,631 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,195.00 | 2026-08-10 | ₹1,195.00 |
| cup low −18% ₹980.40 | 2026-09-29 | ₹980.40 |
| Pivot | 2026-11-06 | ₹1,198.80 |
| Breakout | 2026-12-07 | ₹1,221.90 |
| Last close | 2026-12-08 | ₹1,228.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.8% under the year's high ₹1,728.00 (2026-02-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.6% from ₹982.40 (2026-07-01) to ₹1,195.00 (2026-08-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.2%); ranges 6.9%, 7.3%, 3.1%, 8.0%, 7.4%, 4.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 68.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16, 2026-10-30); 1 such down week(s) (2026-10-23) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.0% from the left peak ₹1,195.00 (2026-08-10) to the low ₹980.40 (2026-09-29) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.0% against the Nifty 500's 6.9% over the same weeks: 2.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 10 weekly closes (50.0%) in its lower third (≤ ₹1,051.93) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.9 months, 2026-08-10 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,072.60 on 2026-11-19, 5.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 8.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,072.60 against the base's midpoint ₹1,087.70 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,072.60 against the 10-week average ₹1,101.50 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.5% from the pivot ₹1,198.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,198.80 is -0.3% ABOVE the left peak ₹1,195.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +17.8% against the 50-day average on 2026-12-07 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,221.90, +1.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.0% down from the top, 1.6 months from the start (2026-08-10) to the low (2026-09-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.2 weeks, 2026-08-10 to 2026-12-04 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 104 then 101 (first third = 100); -1.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 39.9% over 35 weeks (2026-01-23 → 2026-09-25) and has improved for 10 weeks since; still 33.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-04: the stock -2.5%, the Nifty 500 +7.0% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-02 | Breakout on 2026-12-07 over the pivot ₹1,198.80 on volume +17.8% vs normal; last close ₹1,228.90, +2.5% from the pivot | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, no wedge, breakout volume, three bottoms, rs recovery, rs outperform |
| Base on top of base | 2026-10-21 | Breakout on 2026-12-07 over the pivot ₹1,198.80 on volume +17.8% vs normal; last close ₹1,228.90, +2.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-08-10 | Breakout on 2026-10-13 over the pivot ₹1,052.30 on volume +184.0% vs normal; last close ₹1,228.90, +16.8% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge, rs recovery, rs outperform |
| Base on top of base | 2025-06-17 | Breakout on 2025-12-22 over the pivot ₹1,654.90 on volume +168.0% vs normal; last close ₹1,228.90, -25.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows, rs recovery, rs outperform |
| Cup with handle | 2025-07-02 | Breakout on 2025-12-19 over the pivot ₹1,631.80 on volume +55.1% vs normal; last close ₹1,228.90, -24.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, shakeout, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
