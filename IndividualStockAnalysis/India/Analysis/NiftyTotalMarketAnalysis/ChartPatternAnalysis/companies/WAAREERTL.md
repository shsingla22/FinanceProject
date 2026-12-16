# WAAREERTL — Waaree Renewable Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 13 sessions; pivot ₹830.70 is 17.3% above the last close ₹708.10.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/WAAREERTL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -25.4%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-04-09 (1.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.85x the average day of the 10 weeks before them — about the same — week by week 1.76x → 0.19x → 0.22x (mixed), while the price went -14.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (711,074 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,248,557 | 1.76x | -11.7% |
| 2026-12-11 | 5 | 134,708 | 0.19x | -1.9% |
| 2026-12-15 (in progress) | 2 | 153,228 | 0.22x | -1.0% |
| **The 3 weeks** | 12 | 601,898 | **0.85x** | **-14.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹708.10 | ₹1,202.00 | ₹653.75 | 41.1% | ₹737.37 | ₹855.69 | 783,404 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-27 | ₹825.70 |
| top +7% | 2026-11-27 | ₹825.70 |
| 2nd base low | 2026-12-15 | ₹703.10 |
| Pivot | 2026-11-30 | ₹830.70 |
| Last close | 2026-12-15 | ₹708.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-19): the left peak is 37.8% under the year's high ₹1,358.00 (2025-10-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-19): up 8.4% from ₹779.50 (2026-03-30) to ₹845.00 (2026-10-19) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.9%; the stock's usual weekly range 6.4%); ranges 18.9%, 14.3%, 3.6%, 5.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 3.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 1 such down week(s) (2026-12-04) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-27 over ₹771.70 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.0% over that pivot, to ₹825.70 on 2026-11-27 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹703.10 is 8.9% under the first base's pivot ₹771.70 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 13 sessions (2.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.8% down from the top, 0.6 months from the start (2026-11-27) to the low (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.6 weeks, 2026-11-27 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 90 (first third = 100); -15.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 41.0% over 31 weeks (2026-04-17 → 2026-11-20) and has improved for 4 weeks since; still 40.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -26.6%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-19 | Breakout on 2026-11-27 over the pivot ₹771.70 on volume +11443.5% vs normal; last close ₹708.10, -8.2% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-10-19 | Breakout on 2026-11-27 over the pivot ₹771.70 on volume +11443.5% vs normal; last close ₹708.10, -8.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2025-12-22 | Breakout on 2026-01-13 over the pivot ₹995.10 on volume +460.1% vs normal; last close ₹708.10, -28.8% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
