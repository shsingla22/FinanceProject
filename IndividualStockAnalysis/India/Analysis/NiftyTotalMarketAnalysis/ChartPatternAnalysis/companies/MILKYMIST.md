# MILKYMIST — MILKY MIST DAIRY FOOD L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-11-25 over the pivot ₹342.40 on volume +39.6% vs normal; last close ₹319.95, -6.6% from the pivot.** Does not qualify — fails breakout volume.

**§11:** -6.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MILKYMIST.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 317). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +76.3%, Nifty 500 +3.5%, Nifty Smallcap 250 -1.0%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-08-18 (0.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.79x the average day of the 10 weeks before them — about the same — week by week 1.10x → 0.49x → 0.96x (mixed), while the price went -1.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,372,993 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,599,326 | 1.10x | +11.2% |
| 2026-12-04 | 5 | 1,156,888 | 0.49x | -3.6% |
| 2026-12-08 (in progress) | 2 | 2,266,840 | 0.96x | -7.7% |
| **The 3 weeks** | 11 | 1,883,220 | **0.79x** | **-1.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹319.95 | ₹372.00 | ₹165.00 | 14.0% | ₹315.35 | — | 1,205,411 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹165.00 | 2026-08-18 | ₹165.00 |
| flag top +108% | 2026-10-08 | ₹342.40 |
| flag low −24% | 2026-10-23 | ₹259.25 |
| Pivot | 2026-10-08 | ₹342.40 |
| Breakout | 2026-11-25 | ₹345.40 |
| Last close | 2026-12-08 | ₹319.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 35 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 35 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 80.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 107.5% from ₹165.00 (2026-08-18) to ₹342.40 (2026-10-08) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 35 sessions (7.0 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 24.3% from the top ₹342.40 to the flag's low ₹259.25 (2026-10-23) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 6.4 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 4.8% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 8 weekly closes lie within 32.4% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in correction when the pole topped (2026-10-08) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | +39.6% against the 50-day average on 2026-11-25 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹345.40, +0.9% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.3% down from the top, 0.5 months from the start (2026-10-08) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 102 (first third = 100); -2.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | under six months of RS history | — n/a |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-08 | Breakout on 2026-11-20 over the pivot ₹319.70 on volume -66.8% vs normal; last close ₹319.95, +0.1% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, no wedge, breakout volume, consolidation, rs in base |
| Flat base | 2026-10-30 | Breakout on 2026-11-20 over the pivot ₹319.70 on volume -66.8% vs normal; last close ₹319.95, +0.1% from the pivot | no | flat length, breakout volume, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
