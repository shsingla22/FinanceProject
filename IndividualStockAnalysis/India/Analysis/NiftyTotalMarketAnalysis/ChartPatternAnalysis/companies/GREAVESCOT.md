# GREAVESCOT — Greaves Cotton Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**High tight flag: Flag forming for 9 sessions; pivot ₹366.20 is 4.7% above the last close ₹349.60.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/GREAVESCOT.png)

**The market around it.** It ranks 799 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +92.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-09-09 (22.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.80x the average day of the 10 weeks before them — about the same — week by week 1.15x → 0.53x → 0.61x (mixed), while the price went +8.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (6,016,319 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 6,943,118 | 1.15x | +7.0% |
| 2026-12-11 | 5 | 3,169,631 | 0.53x | -0.8% |
| 2026-12-15 (in progress) | 2 | 3,647,072 | 0.61x | +2.1% |
| **The 3 weeks** | 12 | 4,821,491 | **0.80x** | **+8.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹349.60 | ₹366.20 | ₹119.99 | 4.5% | ₹264.79 | ₹229.22 | 5,937,693 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹171.52 | 2026-10-29 | ₹171.52 |
| flag top +114% | 2026-12-03 | ₹366.20 |
| flag low −13% | 2026-12-11 | ₹318.55 |
| Pivot | 2026-12-03 | ₹366.20 |
| Last close | 2026-12-15 | ₹349.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 205.2% from ₹119.99 (2026-03-30) to ₹366.20 (2026-12-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.6%; the stock's usual weekly range 9.3%); ranges 13.0%, 12.1%, 6.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 82.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-20, 2026-11-27); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 113.5% from ₹171.52 (2026-10-29) to ₹366.20 (2026-12-03) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 24 sessions (4.8 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 13.0% from the top ₹366.20 to the flag's low ₹318.55 (2026-12-11) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 1.8 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 35.0% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 3 weekly closes lie within 2.1% of one another | ✅ pass |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in uptrend when the pole topped (2026-12-03) | ✅ pass |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.0% down from the top, 0.3 months from the start (2026-12-03) to the low (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 101 (first third = 100); +0.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-12-15) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +82.6%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +64.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-14 | Breakout on 2026-11-17 over the pivot ₹240.40 on volume +487.3% vs normal; last close ₹349.60, +45.4% from the pivot | no | vs market, second bottom |
| Ascending base | 2026-03-25 | Breakout on 2026-06-19 over the pivot ₹195.95 on volume +115.8% vs normal; last close ₹349.60, +78.4% from the pivot | no | clear uptrend, prior uptrend, market pullbacks, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
