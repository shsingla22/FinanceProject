# EIHOTEL — EIH Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-20 over the pivot ₹326.00 on volume +798.3% vs normal; last close ₹347.20, +6.5% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, rounded, base length, rs in base, rs recovery, rs outperform.

**§11:** +6.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/EIHOTEL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -8.1%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-02-08 (31.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.02x the average day of the 10 weeks before them — heavier — week by week 2.09x → 2.46x → 0.78x (mixed), while the price went +3.9%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (643,150 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,343,631 | 2.09x | +1.1% |
| 2026-12-04 | 5 | 1,582,071 | 2.46x | +4.0% |
| 2026-12-08 (in progress) | 2 | 502,359 | 0.78x | -1.2% |
| **The 3 weeks** | 11 | 1,299,054 | **2.02x** | **+3.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹347.20 | ₹391.90 | ₹271.15 | 11.4% | ₹316.70 | ₹312.18 | 701,054 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹318.65 | 2026-10-15 | ₹318.65 |
| cup low −12% ₹281.20 | 2026-10-26 | ₹281.20 |
| Pivot | 2026-11-13 | ₹326.00 |
| Breakout | 2026-11-20 | ₹334.15 |
| Last close | 2026-12-08 | ₹347.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.3% under the year's high ₹405.00 (2025-11-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.5% from ₹271.15 (2026-04-02) to ₹318.65 (2026-10-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 9.2%, 5.7%, 10.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 39.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.8% from the left peak ₹318.65 (2026-10-15) to the low ₹281.20 (2026-10-26) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.8% against the Nifty 500's 3.8% over the same weeks: 3.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹293.68) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.2 months, 2026-10-15 to 2026-11-20 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-11-13 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹303.30 on 2026-11-19, 1.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 25.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹303.30 against the base's midpoint ₹299.92 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹303.30 against the 10-week average ₹301.71 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.0% from the pivot ₹326.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹326.00 is -2.3% ABOVE the left peak ₹318.65 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +798.3% against the 50-day average on 2026-11-20 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹334.15, +2.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.8% down from the top, 0.4 months from the start (2026-10-15) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.0 weeks, 2026-10-15 to 2026-11-19 — a square box (4–7 weeks, 11.8% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 97 (first third = 100); -4.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.4% over 39 weeks (2025-12-12 → 2026-09-11) and has improved for 10 weeks since; still 18.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-19: the stock -3.9%, the Nifty 500 +5.8% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-09 | Breakout on 2026-11-20 over the pivot ₹321.15 on volume +798.3% vs normal; last close ₹347.20, +8.1% from the pivot | no | clear uptrend, vs market, second bottom, heavy selling, rs recovery, rs outperform |
| Ascending base | 2026-09-08 | Breakout on 2026-11-20 over the pivot ₹321.15 on volume +798.3% vs normal; last close ₹347.20, +8.1% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, higher lows, rs recovery, rs outperform |
| Double bottom | 2026-09-18 | Breakout on 2026-11-16 over the pivot ₹309.00 on volume -74.8% vs normal; last close ₹347.20, +12.4% from the pivot | no | clear uptrend, prior uptrend, depth, base length, breakout volume, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-04-21 | Breakout on 2026-07-06 over the pivot ₹334.20 on volume +56.0% vs normal; last close ₹347.20, +3.9% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
