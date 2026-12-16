# POWERINDIA — Hitachi Energy India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 11 sessions; pivot ₹33,600.00 is 9.3% above the last close ₹30,745.00.** Does not qualify — fails second length, market new lows, consolidation, rs recovery, rs outperform.

![weekly chart with the general market](../charts/POWERINDIA.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +57.7%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-03-30 (6.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.82x the average day of the 10 weeks before them — about the same — week by week 0.96x → 0.80x → 0.48x (falling), while the price went -1.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (164,297 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 158,090 | 0.96x | +3.7% |
| 2026-12-11 | 5 | 132,245 | 0.80x | -5.6% |
| 2026-12-15 (in progress) | 2 | 78,741 | 0.48x | +1.0% |
| **The 3 weeks** | 12 | 134,096 | **0.82x** | **-1.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹30,745.00 | ₹38,785.00 | ₹16,111.00 | 20.7% | ₹29,667.50 | ₹32,022.00 | 163,535 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-12-01 | ₹33,150.00 |
| top +4% | 2026-12-01 | ₹33,600.00 |
| 2nd base low | 2026-12-11 | ₹30,070.00 |
| Pivot | 2026-12-01 | ₹33,600.00 |
| Last close | 2026-12-15 | ₹30,745.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-11): the left peak is 5.7% under the year's high ₹38,785.00 (2026-06-01); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-11): up 127.1% from ₹16,111.00 (2026-01-16) to ₹36,590.00 (2026-08-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 7.3%, 7.7%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 29.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-12-01 over ₹32,250.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.2% over that pivot, to ₹33,600.00 on 2026-12-01 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹30,070.00 is 6.8% under the first base's pivot ₹32,250.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.5% down from the top, 0.3 months from the start (2026-12-01) to the low (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.2 weeks, 2026-12-01 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 95 (first third = 100); -5.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.2% over 23 weeks (2026-05-29 → 2026-11-08) and has improved for 6 weeks since; still 25.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -11.4%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-11 | Breakout on 2026-12-01 over the pivot ₹32,250.00 on volume +52.2% vs normal; last close ₹30,745.00, -4.7% from the pivot | no | vs market, rounded, upper half, above 10wk, no wedge, rs in base, rs recovery, rs outperform |
| Ascending base | 2026-10-28 | Breakout on 2026-12-01 over the pivot ₹32,250.00 on volume +52.2% vs normal; last close ₹30,745.00, -4.7% from the pivot | no | clear uptrend, three pullbacks, higher lows, market pullbacks, rs recovery, rs outperform |
| Base on top of base | 2026-03-06 | Breakout on 2026-04-09 over the pivot ₹26,325.00 on volume +73.9% vs normal; last close ₹30,745.00, +16.8% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, short advance |
| Flat base | 2026-01-07 | Breakout on 2026-02-06 over the pivot ₹20,500.00 on volume +519.7% vs normal; last close ₹30,745.00, +50.0% from the pivot | no | clear uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
