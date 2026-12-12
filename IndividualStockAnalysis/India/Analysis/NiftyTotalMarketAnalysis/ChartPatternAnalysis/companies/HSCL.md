# HSCL — Himadri Speciality Chemical Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-08 over the pivot ₹586.45 on volume +1977.4% vs normal; last close ₹614.10, +4.7% from the pivot.** Does not qualify — fails clear uptrend, flat length, consolidation, rs recovery, rs outperform.

**§11:** +4.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/HSCL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +41.6%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-03-02 (19.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.02x the average day of the 10 weeks before them — heavier — week by week 0.37x → 0.40x → 9.39x (rising), while the price went +9.4%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,247,160 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 835,009 | 0.37x | -2.1% |
| 2026-12-04 | 5 | 898,331 | 0.40x | -1.8% |
| 2026-12-08 (in progress) | 2 | 21,090,155 | 9.39x | +13.8% |
| **The 3 weeks** | 11 | 4,546,545 | **2.02x** | **+9.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹614.10 | ₹819.50 | ₹421.00 | 25.1% | ₹572.22 | ₹648.99 | 2,602,764 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹586.45 | 2026-11-11 | ₹586.45 |
| low −9% | 2026-12-03 | ₹533.10 |
| Pivot | 2026-11-11 | ₹586.45 |
| Breakout | 2026-12-08 | ₹614.10 |
| Last close | 2026-12-08 | ₹614.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.4% under the year's high ₹819.50 (2026-07-21) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 40.1% from ₹418.50 (2025-11-24) to ₹586.45 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 5.4%, 4.1%, 5.6%, 4.4%, 15.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 28.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-08); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.1% from the base's high ₹586.45 to its low ₹533.10 (2026-12-03) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.1% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -3.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -15.5% from the cup with handle pivot ₹693.90 (breakout 2026-07-16) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +1977.4% against the 50-day average on 2026-12-08 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹614.10, +4.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.1% down from the top, 0.7 months from the start (2026-11-11) to the low (2026-12-03) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-11 to 2026-12-07 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 99 (first third = 100); -1.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.9% over 19 weeks (2026-07-24 → 2026-12-04) and has improved for 1 weeks since; still 32.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-07: the stock -17.7%, the Nifty 500 +7.9% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-06-18 | Breakout on 2026-07-16 over the pivot ₹693.90 on volume +128.8% vs normal; last close ₹614.10, -11.5% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, consolidation |
| Double bottom | 2026-06-18 | Breakout on 2026-07-16 over the pivot ₹693.90 on volume +128.8% vs normal; last close ₹614.10, -11.5% from the pivot | no | depth, vs market, base length, consolidation |
| Base on top of base | 2026-06-05 | Breakout on 2026-07-16 over the pivot ₹718.00 on volume +128.8% vs normal; last close ₹614.10, -14.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows, rs in base |
| Base on top of base | 2026-04-24 | Breakout on 2026-06-05 over the pivot ₹654.45 on volume +161.5% vs normal; last close ₹614.10, -6.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, market new lows |
| Ascending base | 2026-03-25 | Breakout on 2026-04-30 over the pivot ₹605.00 on volume +181.9% vs normal; last close ₹614.10, +1.5% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Base on top of base | 2026-02-20 | Breakout on 2026-04-21 over the pivot ₹498.00 on volume +197.1% vs normal; last close ₹614.10, +23.3% from the pivot (another base of the same kind, from 2025-12-22, broke out the same day) | no | clear uptrend, on top |
| Double bottom | 2026-02-23 | Breakout on 2026-04-15 over the pivot ₹471.00 on volume +53.1% vs normal; last close ₹614.10, +30.4% from the pivot | no | clear uptrend, base length |
| Double bottom | 2026-01-05 | Breakout on 2026-02-20 over the pivot ₹482.50 on volume +163.0% vs normal; last close ₹614.10, +27.3% from the pivot | no | clear uptrend, depth, base length, rs recovery, rs outperform |
| Double bottom | 2025-09-10 | Breakout on 2026-01-05 over the pivot ₹487.80 on volume -23.2% vs normal; last close ₹614.10, +25.9% from the pivot | no | clear uptrend, depth, vs market, second bottom, breakout volume, three bottoms, rs recovery, rs outperform |
| Cup with handle | 2025-10-30 | Breakout on 2025-12-22 over the pivot ₹483.00 on volume -25.8% vs normal; last close ₹614.10, +27.1% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
