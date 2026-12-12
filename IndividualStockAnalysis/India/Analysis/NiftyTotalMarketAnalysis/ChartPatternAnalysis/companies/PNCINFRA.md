# PNCINFRA — PNC Infratech Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-06-22 over the pivot ₹234.86 on volume +65.7% vs normal; last close ₹118.06, -49.7% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, flat depth, rs recovery, rs outperform.

**§11:** -49.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/PNCINFRA.png)

**The market around it.** It ranks 965 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -52.0%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-05-26 (11.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.53x the average day of the 10 weeks before them — lighter — week by week 0.28x → 0.58x → 0.94x (rising), while the price went -9.2%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,323,958 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 939,717 | 0.28x | -3.6% |
| 2026-12-04 | 5 | 1,912,164 | 0.58x | -8.3% |
| 2026-12-08 (in progress) | 2 | 3,114,018 | 0.94x | +2.8% |
| **The 3 weeks** | 11 | 1,777,066 | **0.53x** | **-9.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹118.06 | ₹262.22 | ₹113.26 | 55.0% | ₹128.57 | ₹179.98 | 2,724,009 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹234.86 | 2026-04-22 | ₹234.86 |
| low −16% | 2026-06-11 | ₹196.15 |
| Pivot | 2026-04-22 | ₹234.86 |
| Breakout | 2026-06-22 | ₹236.42 |
| Last close | 2026-12-08 | ₹118.06 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.2% under the year's high ₹331.80 (2025-07-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 48.5% from ₹158.17 (2026-03-30) to ₹234.86 (2026-04-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 6.9%); ranges 5.9%, 7.8%, 7.3%, 4.4%, 6.3%, 9.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-29) traded 52.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 41 sessions (8.2 weeks) from 2026-04-22 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.5% from the base's high ₹234.86 to its low ₹196.15 (2026-06-11) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +65.7% against the 50-day average on 2026-06-22 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹236.42, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.5% down from the top, 1.6 months from the start (2026-04-22) to the low (2026-06-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.2 weeks, 2026-04-22 to 2026-06-19 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-04-24, 2026-05-29), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 97 (first third = 100); +1.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 42.2% over 34 weeks (2025-08-01 → 2026-03-27) and has improved for 12 weeks since; still 30.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-06-19: the stock -11.1%, the Nifty 500 -2.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-04-22 | Breakout on 2026-06-19 over the pivot ₹224.70 on volume +230.0% vs normal; last close ₹118.06, -47.5% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, base length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
