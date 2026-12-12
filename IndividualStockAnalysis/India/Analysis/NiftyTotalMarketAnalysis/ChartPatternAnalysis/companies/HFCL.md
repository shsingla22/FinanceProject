# HFCL — HFCL Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-08-24 over the pivot ₹234.40 on volume +20.1% vs normal; last close ₹182.55, -22.1% from the pivot.** Does not qualify — fails pole weeks, breakout volume.

**§11:** -22.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/HFCL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +164.5%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2011-03-09 (15.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.55x the average day of the 10 weeks before them — heavier — week by week 1.63x → 0.90x → 2.14x (mixed), while the price went -2.9%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (8,016,554 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 13,034,381 | 1.63x | -8.3% |
| 2026-12-04 | 5 | 7,212,248 | 0.90x | +2.1% |
| 2026-12-11 | 5 | 17,149,149 | 2.14x | +3.6% |
| **The 3 weeks** | 14 | 12,424,608 | **1.55x** | **-2.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹182.55 | ₹282.25 | ₹59.82 | 35.3% | ₹212.89 | ₹210.58 | 9,736,969 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹106.80 | 2026-04-30 | ₹106.80 |
| flag top +115% | 2026-07-07 | ₹229.50 |
| flag low −21% | 2026-07-29 | ₹181.05 |
| Pivot | 2026-08-19 | ₹234.40 |
| Breakout | 2026-08-24 | ₹238.42 |
| Last close | 2026-12-11 | ₹182.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 283.7% from ₹59.82 (2026-01-27) to ₹229.50 (2026-07-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 10.9%, 15.9%, 10.2%, 8.5%, 10.4%, 7.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 137.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-30, 2026-05-08, 2026-05-15); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 114.9% from ₹106.80 (2026-04-30) to ₹229.50 (2026-07-07) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 45 sessions (9.0 weeks) | ❌ **fail** |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 21.1% from the top ₹229.50 to the flag's low ₹181.05 (2026-07-29) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 6.8 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 38.8% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 7 weekly closes lie within 17.6% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in a mixed phase when the pole topped (2026-07-07) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | +20.1% against the 50-day average on 2026-08-24 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹238.42, +1.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.1% down from the top, 0.7 months from the start (2026-07-07) to the low (2026-07-29) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-31), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 106 (first third = 100); +4.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-08-21) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-21: the stock +230.4%, the Nifty 500 +0.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-06-04 | Breakout on 2026-06-19 over the pivot ₹208.98 on volume -55.9% vs normal; last close ₹182.55, -12.6% from the pivot | no | pole weeks, breakout volume |
| Base on top of base | 2026-02-18 | Breakout on 2026-04-09 over the pivot ₹77.20 on volume +284.3% vs normal; last close ₹182.55, +136.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, rs recovery |
| Ascending base | 2026-01-16 | Breakout on 2026-04-09 over the pivot ₹75.40 on volume +284.3% vs normal; last close ₹182.55, +142.1% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs recovery |
| Flat base | 2025-12-31 | Breakout on 2026-02-18 over the pivot ₹73.50 on volume -10.4% vs normal; last close ₹182.55, +148.4% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume, rs recovery, rs outperform |
| Double bottom | 2025-11-12 | Breakout on 2026-02-09 over the pivot ₹71.59 on volume -37.3% vs normal; last close ₹182.55, +155.0% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
