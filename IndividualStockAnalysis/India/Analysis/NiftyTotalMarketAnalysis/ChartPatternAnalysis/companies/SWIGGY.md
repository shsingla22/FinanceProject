# SWIGGY — Swiggy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-11 over the pivot ₹201.30 on volume +867.4% vs normal; last close ₹216.02, +7.3% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform.

**§11:** +7.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SWIGGY.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -45.7%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-11-13 (2.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 3.91x the average day of the 10 weeks before them — heavier — week by week 1.85x → 5.05x → 6.22x (rising), while the price went +20.0%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (20,507,712 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 37,900,897 | 1.85x | -1.5% |
| 2026-12-11 | 5 | 103,652,857 | 5.05x | +22.5% |
| 2026-12-15 (in progress) | 2 | 127,564,004 | 6.22x | -0.6% |
| **The 3 weeks** | 12 | 80,241,398 | **3.91x** | **+20.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹216.02 | ₹421.60 | ₹169.00 | 48.8% | ₹193.47 | ₹240.23 | 35,360,117 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹201.30 | 2026-11-11 | ₹201.30 |
| low −16% | 2026-12-09 | ₹169.00 |
| Pivot | 2026-11-11 | ₹201.30 |
| Breakout | 2026-12-11 | ₹217.23 |
| Last close | 2026-12-15 | ₹216.02 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 52.3% under the year's high ₹421.60 (2025-12-12) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.6% from ₹174.20 (2026-10-26) to ₹201.30 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 8.6%, 8.9%, 5.0%, 12.3%, 23.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 35.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-11); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.0% from the base's high ₹201.30 to its low ₹169.00 (2026-12-09) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -3.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -26.1% from the double bottom pivot ₹272.30 (breakout 2026-07-09) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +867.4% against the 50-day average on 2026-12-11 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹217.23, +7.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.0% down from the top, 0.9 months from the start (2026-11-11) to the low (2026-12-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-11 to 2026-12-10 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 105 (first third = 100); +1.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 57.7% over 50 weeks (2025-12-19 → 2026-12-04) and has improved for 1 weeks since; still 54.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-10: the stock -20.4%, the Nifty 500 +8.4% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-09 | Breakout on 2026-07-29 over the pivot ₹284.68 on volume +366.4% vs normal; last close ₹216.02, -24.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, on top, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-04-24 | Breakout on 2026-07-09 over the pivot ₹272.30 on volume +340.7% vs normal; last close ₹216.02, -20.7% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-06-17 | Breakout on 2026-07-09 over the pivot ₹270.33 on volume +340.7% vs normal; last close ₹216.02, -20.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
