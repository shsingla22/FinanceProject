# LUPIN — Lupin Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-30 over the pivot ₹2,062.10 on volume +276.1% vs normal; last close ₹2,105.40, +2.1% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform.

**§11:** +2.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/LUPIN.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +1.1%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2001-09-10 (25.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.56x the average day of the 10 weeks before them — heavier — week by week 1.29x → 2.05x → 0.85x (mixed), while the price went +4.5%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (727,406 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 936,524 | 1.29x | +0.1% |
| 2026-12-04 | 5 | 1,493,457 | 2.05x | +3.5% |
| 2026-12-08 (in progress) | 2 | 616,674 | 0.85x | +0.9% |
| **The 3 weeks** | 11 | 1,131,521 | **1.56x** | **+4.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,105.40 | ₹2,529.50 | ₹1,892.90 | 16.8% | ₹2,005.77 | ₹2,181.58 | 821,183 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,062.10 | 2026-11-04 | ₹2,062.10 |
| low −6% | 2026-11-05 | ₹1,944.10 |
| Pivot | 2026-11-04 | ₹2,062.10 |
| Breakout | 2026-11-30 | ₹2,111.00 |
| Last close | 2026-12-08 | ₹2,105.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.5% under the year's high ₹2,529.50 (2026-07-16) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 8.9% from ₹1,892.90 (2026-10-23) to ₹2,062.10 (2026-11-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 2.4%; the stock's usual weekly range 4.0%); ranges 5.9%, 2.8%, 3.4%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 86.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-08) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-04 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 5.7% from the base's high ₹2,062.10 to its low ₹1,944.10 (2026-11-05) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 5.7% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -0.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +276.1% against the 50-day average on 2026-11-30 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,111.00, +2.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 5.7% down from the top, 0.0 months from the start (2026-11-04) to the low (2026-11-05) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-04 to 2026-11-27 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 100 (first third = 100); -1.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.9% over 33 weeks (2026-03-27 → 2026-11-13) and has improved for 2 weeks since; still 24.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-27: the stock -11.4%, the Nifty 500 +4.3% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-02-26 | Breakout on 2026-05-06 over the pivot ₹2,381.00 on volume +182.1% vs normal; last close ₹2,105.40, -11.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | prior uptrend |
| Ascending base | 2025-04-03 | Breakout on 2026-05-06 over the pivot ₹2,377.60 on volume +182.1% vs normal; last close ₹2,105.40, -11.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, three bottoms |
| Flat base | 2026-01-07 | Breakout on 2026-02-17 over the pivot ₹2,244.50 on volume +15.7% vs normal; last close ₹2,105.40, -6.2% from the pivot | no | prior uptrend, breakout volume |
| Base on top of base | 2025-12-12 | Breakout on 2026-01-06 over the pivot ₹2,146.90 on volume +95.2% vs normal; last close ₹2,105.40, -1.9% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base |
| Cup with handle | 2025-06-12 | Breakout on 2025-12-12 over the pivot ₹2,107.40 on volume -47.3% vs normal; last close ₹2,105.40, -0.1% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, breakout volume, three bottoms, rs recovery |
| Double bottom | 2025-04-03 | Breakout on 2025-12-12 over the pivot ₹2,107.40 on volume -47.3% vs normal; last close ₹2,105.40, -0.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume, three bottoms, rs recovery |
| Base on top of base | 2025-09-12 | Breakout on 2025-12-12 over the pivot ₹2,107.40 on volume -47.3% vs normal; last close ₹2,105.40, -0.1% from the pivot | no | clear uptrend, prior uptrend, market new lows, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
