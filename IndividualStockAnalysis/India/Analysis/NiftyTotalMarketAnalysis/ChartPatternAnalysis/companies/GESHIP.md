# GESHIP — Great Eastern Shipping Co. Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-02 over the pivot ₹1,647.00 on volume +54.5% vs normal; last close ₹1,553.00, -5.7% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, on top, market new lows.

**§11:** -5.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/GESHIP.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +44.2%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-11-27 (20.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.84x the average day of the 10 weeks before them — about the same — week by week 0.95x → 0.84x → 0.55x (falling), while the price went +0.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (854,993 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 815,368 | 0.95x | +8.6% |
| 2026-12-11 | 5 | 721,729 | 0.84x | -6.0% |
| 2026-12-15 (in progress) | 2 | 472,113 | 0.55x | -1.9% |
| **The 3 weeks** | 12 | 719,143 | **0.84x** | **+0.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,553.00 | ₹1,798.00 | ₹1,057.10 | 13.6% | ₹1,548.64 | ₹1,458.09 | 748,954 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-29 | ₹1,618.80 |
| top +4% | 2026-10-29 | ₹1,647.00 |
| 2nd base low | 2026-11-06 | ₹1,408.90 |
| Pivot | 2026-10-29 | ₹1,647.00 |
| Breakout | 2026-12-02 | ₹1,662.20 |
| Last close | 2026-12-15 | ₹1,553.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-04): the left peak is 11.1% under the year's high ₹1,798.00 (2026-05-19) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-04): up 75.1% from ₹913.10 (2025-08-01) to ₹1,598.90 (2026-08-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.6%); ranges 10.8%, 14.4%, 7.8%, 6.9%, 2.1%, 8.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 115.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-10-29 over ₹1,583.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.0% over that pivot, to ₹1,647.00 on 2026-10-29 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,408.90 is 11.0% under the first base's pivot ₹1,583.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 23 sessions (4.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-02 the stock did not close at a 52-week high; the Nifty 500 stood 1.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +54.5% against the 50-day average on 2026-12-02 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,662.20, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.5% down from the top, 0.3 months from the start (2026-10-29) to the low (2026-11-06) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-10-29 to 2026-12-01 — a square box (4–7 weeks, 14.5% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 97 (first third = 100); -7.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.0% over 12 weeks (2026-05-22 → 2026-08-14) and has improved for 16 weeks since; still 8.8% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-01: the stock +10.9%, the Nifty 500 +8.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-29 | Breakout on 2026-12-01 over the pivot ₹1,582.00 on volume +19.0% vs normal; last close ₹1,553.00, -1.8% from the pivot | no | vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume |
| Cup with handle | 2026-08-04 | Breakout on 2026-10-29 over the pivot ₹1,583.00 on volume +51.4% vs normal; last close ₹1,553.00, -1.9% from the pivot | no | clear uptrend, vs market |
| Double bottom | 2026-05-19 | Breakout on 2026-10-29 over the pivot ₹1,583.00 on volume +51.4% vs normal; last close ₹1,553.00, -1.9% from the pivot (another base of the same kind, from 2026-06-29, broke out the same day) | no | vs market, second bottom, upper half |
| Flat base | 2026-06-29 | Breakout on 2026-10-29 over the pivot ₹1,598.90 on volume +51.4% vs normal; last close ₹1,553.00, -2.9% from the pivot | no | clear uptrend, flat depth, sideways |
| Base on top of base | 2026-04-29 | Breakout on 2026-05-18 over the pivot ₹1,642.70 on volume +2081.6% vs normal; last close ₹1,553.00, -5.5% from the pivot | no | second length, market new lows, consolidation, rs in base |
| Double bottom | 2026-03-13 | Breakout on 2026-04-29 over the pivot ₹1,502.20 on volume +397.1% vs normal; last close ₹1,553.00, +3.4% from the pivot | no | base length, rs in base |
| Base on top of base | 2026-03-12 | Breakout on 2026-04-29 over the pivot ₹1,509.00 on volume +397.1% vs normal; last close ₹1,553.00, +2.9% from the pivot (the same base also meets the flat base rules) | no | rs in base |
| Base on top of base | 2026-02-10 | Breakout on 2026-03-05 over the pivot ₹1,375.00 on volume +304.5% vs normal; last close ₹1,553.00, +12.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, second length, market new lows, consolidation |
| Base on top of base | 2025-11-12 | Breakout on 2026-01-30 over the pivot ₹1,194.00 on volume +803.6% vs normal; last close ₹1,553.00, +30.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |
| Ascending base | 2025-09-22 | Breakout on 2026-01-29 over the pivot ₹1,179.00 on volume +15.6% vs normal; last close ₹1,553.00, +31.7% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, breakout volume |
| Cup with handle | 2025-11-12 | Breakout on 2026-01-28 over the pivot ₹1,139.00 on volume +193.9% vs normal; last close ₹1,553.00, +36.3% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2025-11-12 | Breakout on 2026-01-28 over the pivot ₹1,139.00 on volume +193.9% vs normal; last close ₹1,553.00, +36.3% from the pivot | no | clear uptrend, depth, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
