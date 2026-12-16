# AHCL — ANLON HEALTHCARE LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-03 over the pivot ₹28.40 on volume -54.3% vs normal; last close ₹26.68, -6.1% from the pivot.** Does not qualify — fails clear uptrend, flat length, flat depth, breakout volume, consolidation, rs recovery.

**§11:** -6.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/AHCL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,245). It ranks 1,245 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +84.6%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-09-03 (1.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.22x the average day of the 10 weeks before them — lighter — week by week 0.28x → 0.19x → 0.12x (falling), while the price went +7.4%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (17,404,840 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 4,876,866 | 0.28x | +13.3% |
| 2026-12-11 | 5 | 3,388,426 | 0.19x | -6.6% |
| 2026-12-15 (in progress) | 2 | 2,130,278 | 0.12x | +1.5% |
| **The 3 weeks** | 12 | 3,798,918 | **0.22x** | **+7.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹26.68 | ₹37.24 | ₹10.37 | 28.4% | ₹26.42 | ₹20.84 | 6,226,986 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹28.40 | 2026-11-06 | ₹28.40 |
| low −16% | 2026-11-26 | ₹23.80 |
| Pivot | 2026-11-06 | ₹28.40 |
| Breakout | 2026-12-03 | ₹28.86 |
| Last close | 2026-12-15 | ₹26.68 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 23.7% under the year's high ₹37.24 (2026-09-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 173.8% from ₹10.37 (2026-03-02) to ₹28.40 (2026-11-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 6.9%; the stock's usual weekly range 11.5%); ranges 13.7%, 7.0%, 13.0%, 6.8%, 18.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 49.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-06 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.2% from the base's high ₹28.40 to its low ₹23.80 (2026-11-26) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +68.3% from the cup with handle pivot ₹16.87 (breakout 2026-09-10) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -54.3% against the 50-day average on 2026-12-03 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹28.86, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.2% down from the top, 0.7 months from the start (2026-11-06) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-06 to 2026-12-02 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 99 (first third = 100); -3.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 31.0% over 8 weeks (2026-10-01 → 2026-11-27) and has improved for 1 weeks since; still 24.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-02: the stock +101.7%, the Nifty 500 +6.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-04-24 | Breakout on 2026-09-10 over the pivot ₹16.87 on volume +657.1% vs normal; last close ₹26.68, +58.2% from the pivot | no | vs market, shakeout, no wedge |
| Double bottom | 2026-06-24 | Breakout on 2026-09-10 over the pivot ₹16.87 on volume +657.1% vs normal; last close ₹26.68, +58.2% from the pivot | no | vs market, base length, second bottom, shakeout, no wedge |
| Flat base | 2026-06-24 | Breakout on 2026-09-10 over the pivot ₹16.87 on volume +657.1% vs normal; last close ₹26.68, +58.2% from the pivot | no | flat depth |
| Base on top of base | 2026-04-24 | Breakout on 2026-09-10 over the pivot ₹17.20 on volume +657.1% vs normal; last close ₹26.68, +55.1% from the pivot | no | clear uptrend, short advance, market new lows |
| Flat base | 2026-03-09 | Breakout on 2026-04-17 over the pivot ₹14.18 on volume +1.7% vs normal; last close ₹26.68, +88.2% from the pivot | no | clear uptrend, flat depth, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
