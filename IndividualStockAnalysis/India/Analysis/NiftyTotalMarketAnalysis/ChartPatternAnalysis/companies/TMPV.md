# TMPV — Tata Motors Passenger Vehicles Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 19 sessions; pivot ₹301.85 is 15.1% above the last close ₹262.15 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, on top, second length, market new lows, consolidation, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TMPV.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -27.5%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-07-22 (28.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.93x the average day of the 10 weeks before them — about the same — week by week 0.81x → 1.18x → 0.54x (mixed), while the price went -1.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (11,746,265 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 9,488,420 | 0.81x | -3.1% |
| 2026-12-04 | 5 | 13,850,251 | 1.18x | +0.4% |
| 2026-12-08 (in progress) | 2 | 6,287,660 | 0.54x | +1.2% |
| **The 3 weeks** | 11 | 10,889,114 | **0.93x** | **-1.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹262.15 | ₹408.00 | ₹251.50 | 35.8% | ₹272.50 | ₹315.63 | 11,518,456 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹293.70 |
| top +4% | 2026-11-11 | ₹301.00 |
| 2nd base low | 2026-11-19 | ₹251.50 |
| Pivot | 2026-11-12 | ₹301.85 |
| Last close | 2026-12-08 | ₹262.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-15): the left peak is 28.5% under the year's high ₹447.81 (2025-10-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-15): up 8.8% from ₹294.30 (2026-03-30) to ₹320.15 (2026-09-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 5.1%, 8.1%, 4.8%, 6.9%, 3.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 22.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-05 over ₹290.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.7% over that pivot, to ₹301.00 on 2026-11-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹251.50 is 13.4% under the first base's pivot ₹290.40 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 19 sessions (3.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.4% down from the top, 0.3 months from the start (2026-11-11) to the low (2026-11-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-11-11 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-20); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 93 (first third = 100); -10.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 39.2% over 26 weeks (2026-06-05 → 2026-12-04) and has improved for 1 weeks since; still 39.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -32.6%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-15 | Breakout on 2026-11-05 over the pivot ₹290.40 on volume +73.4% vs normal; last close ₹262.15, -9.7% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-02-27 | Breakout on 2026-05-25 over the pivot ₹367.95 on volume -1.7% vs normal; last close ₹262.15, -28.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, upper half, no wedge, breakout volume, rs recovery |
| Flat base | 2026-04-22 | Breakout on 2026-05-25 over the pivot ₹367.95 on volume -1.7% vs normal; last close ₹262.15, -28.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, breakout volume, rs recovery |
| Base on top of base | 2026-02-11 | Breakout on 2026-02-26 over the pivot ₹387.50 on volume +27.9% vs normal; last close ₹262.15, -32.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-01-05 | Breakout on 2026-02-11 over the pivot ₹384.60 on volume -8.0% vs normal; last close ₹262.15, -31.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, rounded, base length, no wedge, breakout volume, rs recovery, rs outperform |
| Flat base | 2026-01-05 | Breakout on 2026-02-11 over the pivot ₹384.60 on volume -8.0% vs normal; last close ₹262.15, -31.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-01-05 | Breakout on 2026-02-02 over the pivot ₹359.70 on volume +68.8% vs normal; last close ₹262.15, -27.1% from the pivot | no | clear uptrend, prior uptrend, depth, base length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
