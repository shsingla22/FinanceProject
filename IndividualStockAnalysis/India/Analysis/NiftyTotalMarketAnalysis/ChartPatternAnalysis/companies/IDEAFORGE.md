# IDEAFORGE — IDEAFORGE TECHNO LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-06-04 over the pivot ₹888.00 on volume -75.0% vs normal; last close ₹877.20, -1.2% from the pivot.** Does not qualify — fails breakout volume.

**§11:** -1.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/IDEAFORGE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 951). It ranks 951 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +90.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-07-07 (3.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹366.00 on 2026-03-30, with the Nifty 500 in a correction, and is +139.7% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.21x the average day of the 10 weeks before them — heavier — week by week 1.75x → 2.80x → 1.66x (mixed), while the price went +26.6%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (327,386 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 573,281 | 1.75x | +13.9% |
| 2026-12-04 | 5 | 917,131 | 2.80x | +13.1% |
| 2026-12-08 (in progress) | 2 | 541,922 | 1.66x | -1.8% |
| **The 3 weeks** | 11 | 723,875 | **2.21x** | **+26.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹877.20 | ₹992.25 | ₹366.00 | 11.6% | ₹731.89 | ₹796.00 | 422,336 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹366.00 | 2026-03-30 | ₹366.00 |
| flag top +143% | 2026-05-15 | ₹888.00 |
| flag low −18% | 2026-05-21 | ₹727.00 |
| Pivot | 2026-05-15 | ₹888.00 |
| Breakout | 2026-06-04 | ₹900.00 |
| Last close | 2026-12-08 | ₹877.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 142.6% from ₹366.00 (2026-03-30) to ₹888.00 (2026-05-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.7%; the stock's usual weekly range 9.4%); ranges 20.5%, 13.9%, 8.5%, 17.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 68.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-24, 2026-05-08); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 142.6% from ₹366.00 (2026-03-30) to ₹888.00 (2026-05-15) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 30 sessions (6.0 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 18.1% from the top ₹888.00 to the flag's low ₹727.00 (2026-05-21) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 2.6 weeks | ✅ pass |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 19.1% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 4 weekly closes lie within 21.8% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in correction when the pole topped (2026-05-15) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | -75.0% against the 50-day average on 2026-06-04 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹900.00, +1.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.1% down from the top, 0.2 months from the start (2026-05-15) to the low (2026-05-21) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-05-15), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 106 then 108 (first third = 100); +5.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-06-03) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-06-03: the stock +83.0%, the Nifty 500 -6.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +67.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-05-11 | Breakout on 2026-06-04 over the pivot ₹882.00 on volume -75.0% vs normal; last close ₹877.20, -0.5% from the pivot | no | market pullbacks, breakout volume, consolidation |
| Double bottom | 2025-12-22 | Breakout on 2026-04-22 over the pivot ₹494.75 on volume +1284.2% vs normal; last close ₹877.20, +77.3% from the pivot (another base of the same kind, from 2025-11-17, broke out the same day) | no | clear uptrend, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
