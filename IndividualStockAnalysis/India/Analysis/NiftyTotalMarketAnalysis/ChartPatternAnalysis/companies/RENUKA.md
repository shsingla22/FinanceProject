# RENUKA — Shree Renuka Sugars Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-03 over the pivot ₹19.25 on volume +87.9% vs normal; last close ₹19.76, +2.6% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform.

**§11:** +2.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/RENUKA.png)

**The market around it.** It ranks 838 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -26.0%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-10-31 (21.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 3.70x the average day of the 10 weeks before them — heavier — week by week 6.30x → 2.58x → 1.32x (falling), while the price went +11.8%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (9,720,524 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 61,280,047 | 6.30x | +7.4% |
| 2026-12-04 | 5 | 25,037,225 | 2.58x | +9.4% |
| 2026-12-08 (in progress) | 2 | 12,809,946 | 1.32x | -4.9% |
| **The 3 weeks** | 11 | 35,993,292 | **3.70x** | **+11.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹19.76 | ₹30.30 | ₹16.62 | 34.8% | ₹19.42 | ₹21.78 | 15,444,825 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹19.25 | 2026-11-11 | ₹19.25 |
| low −14% | 2026-11-25 | ₹16.62 |
| Pivot | 2026-11-11 | ₹19.25 |
| Breakout | 2026-12-03 | ₹19.49 |
| Last close | 2026-12-08 | ₹19.76 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 36.5% under the year's high ₹30.30 (2026-05-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 12.3% from ₹17.14 (2026-11-02) to ₹19.25 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 5.3%, 7.0%, 13.1%, 12.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 237.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27, 2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.7% from the base's high ₹19.25 to its low ₹16.62 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -18.6% from the double bottom pivot ₹23.64 (breakout 2026-08-19) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +87.9% against the 50-day average on 2026-12-03 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹19.49, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.7% down from the top, 0.5 months from the start (2026-11-11) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-11-11 to 2026-12-02 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 105 then 102 (first third = 100); -0.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 45.3% over 33 weeks (2026-04-02 → 2026-11-20) and has improved for 2 weeks since; still 42.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-02: the stock -16.0%, the Nifty 500 +6.8% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-15 | Breakout on 2026-08-20 over the pivot ₹25.98 on volume +1280.5% vs normal; last close ₹19.76, -23.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Double bottom | 2026-06-15 | Breakout on 2026-08-19 over the pivot ₹23.64 on volume +1093.2% vs normal; last close ₹19.76, -16.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-02-10 | Breakout on 2026-03-27 over the pivot ₹25.99 on volume +534.1% vs normal; last close ₹19.76, -24.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, shakeout, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-02-10 | Breakout on 2026-03-27 over the pivot ₹25.99 on volume +534.1% vs normal; last close ₹19.76, -24.0% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
