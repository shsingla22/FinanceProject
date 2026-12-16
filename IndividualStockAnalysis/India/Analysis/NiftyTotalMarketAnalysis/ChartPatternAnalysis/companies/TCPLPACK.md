# TCPLPACK — TCPL PACKAGING LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 45 sessions; pivot ₹4,735.10 is 10.8% above the last close ₹4,274.90 (the same base also meets the flat base rules).** Does not qualify — fails on top, market new lows, rs in base.

![weekly chart with the general market](../charts/TCPLPACK.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 941). It ranks 941 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +40.4%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-10-17 (9.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.01x the average day of the 10 weeks before them — about the same — week by week 1.69x → 0.59x → 0.38x (falling), while the price went -1.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (12,931 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 21,808 | 1.69x | +4.2% |
| 2026-12-11 | 5 | 7,603 | 0.59x | -4.1% |
| 2026-12-15 (in progress) | 2 | 4,868 | 0.38x | -1.8% |
| **The 3 weeks** | 12 | 13,066 | **1.01x** | **-1.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,274.90 | ₹4,735.10 | ₹2,200.00 | 9.7% | ₹4,338.14 | ₹3,732.20 | 13,772 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-12 | ₹4,417.00 |
| top +5% | 2026-10-12 | ₹4,501.40 |
| 2nd base low | 2026-10-23 | ₹3,744.50 |
| Pivot | 2026-12-04 | ₹4,735.10 |
| Last close | 2026-12-15 | ₹4,274.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-12): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-12): up 100.5% from ₹2,200.00 (2026-03-23) to ₹4,410.90 (2026-08-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 7.9%, 7.6%, 5.9%, 12.8%, 8.3%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 57.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-10-12 over ₹4,290.80 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.9% over that pivot, to ₹4,501.40 on 2026-10-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,744.50 is 12.7% under the first base's pivot ₹4,290.80 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 45 sessions (9.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.8% down from the top, 0.4 months from the start (2026-10-12) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.0 weeks, 2026-10-12 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 95 (first third = 100); -8.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 12.1% under its 52-week high (2026-10-30) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +69.9%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-12 | Breakout on 2026-10-12 over the pivot ₹4,290.80 on volume +138.6% vs normal; last close ₹4,274.90, -0.4% from the pivot | no | vs market, base length, second bottom, three bottoms |
| Base on top of base | 2026-08-12 | Breakout on 2026-10-12 over the pivot ₹4,410.90 on volume +138.6% vs normal; last close ₹4,274.90, -3.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, three bottoms |
| Base on top of base | 2026-07-21 | Breakout on 2026-08-11 over the pivot ₹3,470.00 on volume +890.6% vs normal; last close ₹4,274.90, +23.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Saucer with handle | 2025-10-20 | Breakout on 2026-07-14 over the pivot ₹3,200.00 on volume +794.6% vs normal; last close ₹4,274.90, +33.6% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, vs market, upper half, heavy selling, rs recovery |
| Base on top of base | 2026-06-19 | Breakout on 2026-07-14 over the pivot ₹3,200.00 on volume +794.6% vs normal; last close ₹4,274.90, +33.6% from the pivot | no | clear uptrend, second length, market new lows, consolidation, heavy selling, rs recovery |
| Flat base | 2026-05-07 | Breakout on 2026-06-19 over the pivot ₹2,925.00 on volume +254.1% vs normal; last close ₹4,274.90, +46.2% from the pivot | no | clear uptrend, flat depth, rs recovery, rs outperform |
| Double bottom | 2026-05-07 | Breakout on 2026-06-16 over the pivot ₹2,654.00 on volume +736.4% vs normal; last close ₹4,274.90, +61.1% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
