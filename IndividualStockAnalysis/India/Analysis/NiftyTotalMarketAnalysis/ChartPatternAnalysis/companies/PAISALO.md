# PAISALO — PAISALO DIGITAL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 54 sessions; pivot ₹94.88 is 28.5% above the last close ₹73.81.** Does not qualify — fails short advance, rs in base, rs recovery.

![weekly chart with the general market](../charts/PAISALO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 643). Its size segment is the Nifty Microcap 250. Over the last year: the stock +94.7%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2011-10-17 (15.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.65x the average day of the 10 weeks before them — lighter — week by week 0.49x → 0.65x → 0.99x (rising), while the price went +0.5%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (10,294,126 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 4,996,144 | 0.49x | -1.6% |
| 2026-12-04 | 5 | 6,651,785 | 0.65x | +0.2% |
| 2026-12-08 (in progress) | 2 | 10,146,340 | 0.99x | +2.0% |
| **The 3 weeks** | 11 | 6,685,107 | **0.65x** | **+0.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹73.81 | ₹94.88 | ₹30.00 | 22.2% | ₹76.29 | ₹71.66 | 7,599,356 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-07 | ₹79.41 |
| top +27% | 2026-09-21 | ₹94.88 |
| 2nd base low | 2026-10-26 | ₹67.69 |
| Pivot | 2026-09-21 | ₹94.88 |
| Last close | 2026-12-08 | ₹73.81 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-17): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-17): up 159.2% from ₹29.86 (2025-08-26) to ₹77.39 (2026-07-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.3%; the stock's usual weekly range 8.9%); ranges 6.9%, 4.1%, 7.6%, 6.7%, 5.9%, 3.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 44.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-09-07 over ₹74.99 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +26.5% over that pivot, to ₹94.88 on 2026-09-21 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹67.69 is 9.7% under the first base's pivot ₹74.99 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 54 sessions (10.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 28.7% down from the top, 1.1 months from the start (2026-09-21) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.8 weeks, 2026-09-21 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01, 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 81 (first third = 100); -22.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.6% over 10 weeks (2026-09-25 → 2026-12-04) and has improved for 1 weeks since; still 22.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +24.4%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -15.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-17 | Breakout on 2026-09-07 over the pivot ₹74.99 on volume +111.1% vs normal; last close ₹73.81, -1.6% from the pivot | no | vs market, base length |
| Base on top of base | 2026-07-02 | Breakout on 2026-09-07 over the pivot ₹77.39 on volume +111.1% vs normal; last close ₹73.81, -4.6% from the pivot (the same base also meets the flat base rules) | no | short advance, market new lows, three bottoms |
| Base on top of base | 2026-06-08 | Breakout on 2026-07-01 over the pivot ₹61.00 on volume +722.4% vs normal; last close ₹73.81, +21.0% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |
| Flat base | 2026-04-30 | Breakout on 2026-05-29 over the pivot ₹51.45 on volume +119.3% vs normal; last close ₹73.81, +43.5% from the pivot | no | flat length, consolidation |
| Double bottom | 2025-09-18 | Breakout on 2026-04-10 over the pivot ₹39.29 on volume +202.9% vs normal; last close ₹73.81, +87.9% from the pivot | no | clear uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
