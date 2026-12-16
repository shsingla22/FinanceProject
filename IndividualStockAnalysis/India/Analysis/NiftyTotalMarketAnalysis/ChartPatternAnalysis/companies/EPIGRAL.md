# EPIGRAL — EPIGRAL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-04 over the pivot ₹962.75 on volume +11.3% vs normal; last close ₹1,013.20, +5.2% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat length, breakout volume, consolidation, rs outperform.

**§11:** +5.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/EPIGRAL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 876). It ranks 876 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -29.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-08-18 (5.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.94x the average day of the 10 weeks before them — heavier — week by week 0.54x → 1.56x → 6.39x (rising), while the price went +9.7%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (47,329 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 25,516 | 0.54x | +5.4% |
| 2026-12-11 | 5 | 73,695 | 1.56x | +0.4% |
| 2026-12-15 (in progress) | 2 | 302,236 | 6.39x | +3.7% |
| **The 3 weeks** | 12 | 91,710 | **1.94x** | **+9.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,013.20 | ₹1,462.90 | ₹807.00 | 30.7% | ₹944.49 | ₹1,049.17 | 59,695 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹962.75 | 2026-11-11 | ₹962.75 |
| low −6% | 2026-11-26 | ₹900.75 |
| Pivot | 2026-11-11 | ₹962.75 |
| Breakout | 2026-12-04 | ₹973.45 |
| Last close | 2026-12-15 | ₹1,013.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 43.7% under the year's high ₹1,709.00 (2025-11-04) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.3% from ₹807.00 (2026-03-30) to ₹962.75 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 5.6%; the stock's usual weekly range 9.3%); ranges 8.2%, 3.9%, 4.5%, 7.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 52.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 6.4% from the base's high ₹962.75 to its low ₹900.75 (2026-11-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 6.4% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -15.3% from the double bottom pivot ₹1,137.00 (breakout 2026-08-24) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +11.3% against the 50-day average on 2026-12-04 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹973.45, +1.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.4% down from the top, 0.5 months from the start (2026-11-11) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-11-11 to 2026-12-03 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 99 (first third = 100); -3.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 35.3% over 11 weeks (2025-12-12 → 2026-02-27) and has improved for 40 weeks since; still 34.8% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-03: the stock -17.4%, the Nifty 500 +7.1% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-24 | Breakout on 2026-08-25 over the pivot ₹1,228.30 on volume +44.1% vs normal; last close ₹1,013.20, -17.5% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length |
| Double bottom | 2026-07-24 | Breakout on 2026-08-24 over the pivot ₹1,137.00 on volume +284.6% vs normal; last close ₹1,013.20, -10.9% from the pivot | no | clear uptrend, vs market, base length, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
