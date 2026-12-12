# AVALON — Avalon Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-08-07 over the pivot ₹1,871.90 on volume +420.7% vs normal; last close ₹2,218.00, +18.5% from the pivot.** Qualifies — every core rule passes.

**§11:** +18.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/AVALON.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +135.8%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-04-18 (3.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.77x the average day of the 10 weeks before them — about the same — week by week 0.92x → 0.59x → 0.94x (mixed), while the price went +28.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (620,868 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 568,601 | 0.92x | +6.3% |
| 2026-12-04 | 5 | 367,921 | 0.59x | +7.4% |
| 2026-12-08 (in progress) | 2 | 584,502 | 0.94x | +12.3% |
| **The 3 weeks** | 11 | 480,274 | **0.77x** | **+28.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,218.00 | ₹2,618.00 | ₹777.30 | 15.3% | ₹1,995.18 | ₹1,949.80 | 523,653 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −13% | 2026-07-07 | ₹1,621.00 |
| base high ₹1,871.90 | 2026-08-06 | ₹1,871.90 |
| Pivot | 2026-08-06 | ₹1,871.90 |
| Breakout | 2026-08-07 | ₹1,965.30 |
| Last close | 2026-12-08 | ₹2,218.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 138.4% from ₹777.30 (2026-01-29) to ₹1,853.00 (2026-07-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.6%; the stock's usual weekly range 9.3%); ranges 7.3%, 11.6%, 7.5%, 6.3%, 12.7%, 13.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 65.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 26 sessions (5.2 weeks) from 2026-07-02 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 13.4% from the base's high ₹1,871.90 to its low ₹1,621.00 (2026-07-07) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +420.7% against the 50-day average on 2026-08-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,965.30, +5.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.5% down from the top, 0.2 months from the start (2026-07-02) to the low (2026-07-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.2 weeks, 2026-07-02 to 2026-08-06 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-10, 2026-07-31), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 100 (first third = 100); -2.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.0% under its 52-week high (2026-07-31) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-06: the stock +103.7%, the Nifty 500 +4.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-31 | Breakout on 2026-09-18 over the pivot ₹2,424.00 on volume +767.2% vs normal; last close ₹2,218.00, -8.5% from the pivot | no | short advance, second length, consolidation |
| Double bottom | 2026-07-02 | Breakout on 2026-08-05 over the pivot ₹1,819.90 on volume +105.2% vs normal; last close ₹2,218.00, +21.9% from the pivot | no | vs market, base length |
| Base on top of base | 2026-02-04 | Breakout on 2026-05-07 over the pivot ₹1,222.00 on volume +1311.9% vs normal; last close ₹2,218.00, +81.5% from the pivot | no | clear uptrend, on top, rs outperform |
| Flat base | 2026-01-08 | Breakout on 2026-02-03 over the pivot ₹967.90 on volume +241.4% vs normal; last close ₹2,218.00, +129.2% from the pivot | no | clear uptrend, flat length, flat depth, sideways, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
