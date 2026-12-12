# SETL — STANDARD ENGNG TCNLGY LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-08-17 over the pivot ₹307.00 on volume +54.2% vs normal; last close ₹397.30, +29.4% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend.

**§11:** +29.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SETL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 648). Its size segment is the Nifty Microcap 250. Over the last year: the stock +152.1%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-01-13 (1.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹104.56 on 2026-03-30, with the Nifty 500 in a correction, and is +280.0% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.64x the average day of the 10 weeks before them — lighter — week by week 0.42x → 0.78x → 0.75x (mixed), while the price went +11.1%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (758,437 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 315,020 | 0.42x | +0.5% |
| 2026-12-04 | 5 | 592,824 | 0.78x | +15.1% |
| 2026-12-08 (in progress) | 2 | 568,544 | 0.75x | -3.9% |
| **The 3 weeks** | 11 | 487,390 | **0.64x** | **+11.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹397.30 | ₹468.15 | ₹104.56 | 15.1% | ₹372.08 | ₹314.74 | 678,129 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹127.51 | 2026-05-18 | ₹127.51 |
| flag top +139% | 2026-07-03 | ₹305.30 |
| flag low −16% | 2026-07-08 | ₹255.00 |
| Pivot | 2026-08-12 | ₹307.00 |
| Breakout | 2026-08-17 | ₹308.70 |
| Last close | 2026-12-08 | ₹397.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 192.0% from ₹104.56 (2026-03-30) to ₹305.30 (2026-07-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.6%); ranges 12.3%, 12.2%, 8.8%, 9.7%, 6.9%, 11.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 40.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05, 2026-06-19, 2026-06-25, 2026-07-03); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 139.4% from ₹127.51 (2026-05-18) to ₹305.30 (2026-07-03) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 32 sessions (6.4 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 16.5% from the top ₹305.30 to the flag's low ₹255.00 (2026-07-08) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 6.2 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 59.0% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 7 weekly closes lie within 9.4% of one another | ✅ pass |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in a mixed phase when the pole topped (2026-07-03) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | +54.2% against the 50-day average on 2026-08-17 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹308.70, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.5% down from the top, 0.2 months from the start (2026-07-03) to the low (2026-07-08) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-03, 2026-07-31), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 100 (first third = 100); +4.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-08-14) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-14: the stock +123.0%, the Nifty 500 -0.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-03 | Breakout on 2026-08-12 over the pivot ₹298.00 on volume +50.1% vs normal; last close ₹397.30, +33.3% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, handle drop, consolidation |
| Double bottom | 2026-07-03 | Breakout on 2026-08-12 over the pivot ₹298.00 on volume +50.1% vs normal; last close ₹397.30, +33.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation |
| Cup with handle | 2026-02-10 | Breakout on 2026-06-05 over the pivot ₹145.00 on volume +1196.0% vs normal; last close ₹397.30, +174.0% from the pivot (another base of the same kind, from 2026-05-08, broke out the same day) | no | clear uptrend, prior uptrend, rounded, shakeout, above 10wk, rs recovery, rs outperform |
| Flat base | 2026-04-08 | Breakout on 2026-06-05 over the pivot ₹145.00 on volume +1196.0% vs normal; last close ₹397.30, +174.0% from the pivot | no | clear uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
