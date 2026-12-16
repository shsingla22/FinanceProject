# ZENTEC — Zen Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 123 sessions; pivot ₹2,124.00 is 14.7% above the last close ₹1,851.60.** Does not qualify — fails clear uptrend, short advance, on top, rs in base, rs outperform.

![weekly chart with the general market](../charts/ZENTEC.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +37.7%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-03-30 (11.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 3.48x the average day of the 10 weeks before them — heavier — week by week 2.46x → 5.39x → 1.27x (mixed), while the price went +3.3%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (401,450 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 988,833 | 2.46x | +7.9% |
| 2026-12-11 | 5 | 2,163,008 | 5.39x | +3.1% |
| 2026-12-15 (in progress) | 2 | 511,071 | 1.27x | -7.1% |
| **The 3 weeks** | 12 | 1,398,446 | **3.48x** | **+3.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,851.60 | ₹2,124.00 | ₹1,223.00 | 12.8% | ₹1,745.58 | ₹1,753.70 | 669,253 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-05-27 | ₹1,695.50 |
| top +20% | 2026-06-19 | ₹2,013.50 |
| 2nd base low | 2026-10-23 | ₹1,463.00 |
| Pivot | 2026-12-09 | ₹2,124.00 |
| Last close | 2026-12-15 | ₹1,851.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-21): the left peak is 19.5% under the year's high ₹2,268.00 (2025-06-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-21): up 49.2% from ₹1,223.00 (2026-01-14) to ₹1,825.00 (2026-04-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 5.4%, 5.8%, 7.9%, 11.2%, 12.3%, 7.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 33.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 6 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-21, 2026-11-08, 2026-12-04, 2026-12-11); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-05-27 over ₹1,676.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +20.1% over that pivot, to ₹2,013.50 on 2026-06-19 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,463.00 is 12.7% under the first base's pivot ₹1,676.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 123 sessions (24.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 27.3% down from the top, 4.1 months from the start (2026-06-19) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 24.6 weeks, 2026-06-19 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-31, 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 97 (first third = 100); -11.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.8% over 6 weeks (2026-06-19 → 2026-07-31) and has improved for 20 weeks since; still 11.3% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +3.5%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-19 | Breakout on 2026-12-09 over the pivot ₹2,010.00 on volume +1554.8% vs normal; last close ₹1,851.60, -7.9% from the pivot — since fallen below the base's last low | no | vs market, rs outperform |
| Flat base | 2026-11-02 | Breakout on 2026-12-01 over the pivot ₹1,829.90 on volume +305.1% vs normal; last close ₹1,851.60, +1.2% from the pivot | no | clear uptrend, flat length |
| Base on top of base | 2026-04-21 | Breakout on 2026-06-17 over the pivot ₹1,885.00 on volume +56.9% vs normal; last close ₹1,851.60, -1.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, market new lows |
| Cup with handle | 2026-04-21 | Breakout on 2026-05-27 over the pivot ₹1,676.00 on volume +162.7% vs normal; last close ₹1,851.60, +10.5% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, consolidation, rs recovery |
| Double bottom | 2026-04-21 | Breakout on 2026-05-27 over the pivot ₹1,676.00 on volume +162.7% vs normal; last close ₹1,851.60, +10.5% from the pivot | no | clear uptrend, vs market, base length, consolidation, rs recovery |
| Saucer with handle | 2025-09-19 | Breakout on 2026-04-17 over the pivot ₹1,582.00 on volume +130.7% vs normal; last close ₹1,851.60, +17.0% from the pivot | no | clear uptrend, saucer shallow, vs market, shakeout, rs recovery |
| Double bottom | 2026-03-11 | Breakout on 2026-04-09 over the pivot ₹1,464.00 on volume +445.4% vs normal; last close ₹1,851.60, +26.5% from the pivot | no | clear uptrend, base length, second bottom, consolidation, rs recovery |
| Flat base | 2025-11-17 | Breakout on 2026-04-09 over the pivot ₹1,479.40 on volume +445.4% vs normal; last close ₹1,851.60, +25.2% from the pivot | no | clear uptrend, flat depth, rs recovery |
| Base on top of base | 2025-12-22 | Breakout on 2026-04-09 over the pivot ₹1,473.00 on volume +445.4% vs normal; last close ₹1,851.60, +25.7% from the pivot | no | clear uptrend, on top, rs recovery |
| Double bottom | 2025-11-17 | Breakout on 2025-12-22 over the pivot ₹1,394.00 on volume +16.5% vs normal; last close ₹1,851.60, +32.8% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, upper half, above 10wk, breakout volume, rs in base, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
