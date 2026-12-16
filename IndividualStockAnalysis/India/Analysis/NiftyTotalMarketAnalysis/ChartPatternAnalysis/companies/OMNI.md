# OMNI — OMNITECH ENGINEERING LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-05-29 over the pivot ₹479.40 on volume +212.0% vs normal; last close ₹580.20, +21.0% from the pivot.** Qualifies — every core rule passes.

**§11:** +21.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/OMNI.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 732). Its size segment is the Nifty Microcap 250. Over the last year: the stock +183.1%, Nifty 500 +6.6%, Nifty Microcap 250 +21.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-03-05 (0.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.10x the average day of the 10 weeks before them — lighter — week by week 0.11x → 0.09x → 0.09x (mixed), while the price went +6.5%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,234,978 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 135,877 | 0.11x | +8.3% |
| 2026-12-11 | 5 | 106,834 | 0.09x | -1.7% |
| 2026-12-15 (in progress) | 2 | 110,168 | 0.09x | +0.0% |
| **The 3 weeks** | 12 | 119,491 | **0.10x** | **+6.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹580.20 | ₹764.85 | ₹176.25 | 24.1% | ₹591.50 | ₹562.51 | 1,016,085 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹176.25 | 2026-03-09 | ₹176.25 |
| flag top +172% | 2026-05-11 | ₹479.40 |
| flag low −20% | 2026-05-18 | ₹381.80 |
| Pivot | 2026-05-11 | ₹479.40 |
| Breakout | 2026-05-29 | ₹497.65 |
| Last close | 2026-12-15 | ₹580.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 42 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 42 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 12.9%; the stock's usual weekly range 21.5%); ranges 21.8%, 16.1%, 21.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 62.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 172.0% from ₹176.25 (2026-03-09) to ₹479.40 (2026-05-11) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 40 sessions (8.0 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 20.4% from the top ₹479.40 to the flag's low ₹381.80 (2026-05-18) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 2.6 weeks | ✅ pass |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 42.0% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 3 weekly closes lie within 21.7% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in correction when the pole topped (2026-05-11) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | +212.0% against the 50-day average on 2026-05-29 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹497.65, +3.8% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 20.4% down from the top, 0.2 months from the start (2026-05-11) to the low (2026-05-18) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-05-15), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 109 then 104 (first third = 100); +4.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | under six months of RS history | — n/a |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +29.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-06 | Right side of the W forming for 90 sessions; pivot ₹739.85 is 27.5% above the last close ₹580.20 | no | vs market, second bottom |
| Base on top of base | 2026-07-01 | Breakout on 2026-07-23 over the pivot ₹590.10 on volume -37.6% vs normal; last close ₹580.20, -1.7% from the pivot (the same base also meets the flat base rules) | no | on top, second length, market new lows, breakout volume, consolidation |
| High tight flag | 2026-06-04 | Breakout on 2026-07-01 over the pivot ₹548.00 on volume +138.4% vs normal; last close ₹580.20, +5.9% from the pivot (the same base also meets the flat base rules) | no | pole weeks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
