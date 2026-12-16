# E2E — E2E NETWORKS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-10-07 over the pivot ₹698.00 on volume -42.7% vs normal; last close ₹449.60, -35.6% from the pivot — since fallen below the base's last low.** Does not qualify — fails pole gain, pole weeks, breakout volume.

**§11:** -35.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/E2E.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 500). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +109.1%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-04-12 (4.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.18x the average day of the 10 weeks before them — about the same — week by week 1.08x → 0.85x → 2.25x (mixed), while the price went -9.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,408,239 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,518,261 | 1.08x | +1.8% |
| 2026-12-11 | 5 | 1,203,366 | 0.85x | -9.0% |
| 2026-12-15 (in progress) | 2 | 3,168,038 | 2.25x | -2.7% |
| **The 3 weeks** | 12 | 1,662,018 | **1.18x** | **-9.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹449.60 | ₹765.00 | ₹183.36 | 41.2% | ₹524.17 | ₹527.82 | 1,587,556 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹361.20 | 2026-06-12 | ₹361.20 |
| flag top +93% | 2026-08-17 | ₹698.00 |
| flag low −21% | 2026-09-16 | ₹550.90 |
| Pivot | 2026-08-17 | ₹698.00 |
| Breakout | 2026-10-07 | ₹723.30 |
| Last close | 2026-12-15 | ₹449.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 280.7% from ₹183.36 (2026-01-12) to ₹698.00 (2026-08-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 7.6%; the stock's usual weekly range 12.7%); ranges 12.7%, 6.0%, 11.4%, 12.3%, 11.9%, 14.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 74.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19, 2026-07-24, 2026-07-31); 1 such down week(s) (2026-06-12) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 93.2% from ₹361.20 (2026-06-12) to ₹698.00 (2026-08-17) | ❌ **fail** |
| Pole · core | … in 4–8 weeks. | 45 sessions (9.0 weeks) | ❌ **fail** |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 21.1% from the top ₹698.00 to the flag's low ₹550.90 (2026-09-16) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 7.0 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 36.1% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 8 weekly closes lie within 17.1% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in a mixed phase when the pole topped (2026-08-17) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | -42.7% against the 50-day average on 2026-10-07 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹723.30, +3.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.1% down from the top, 1.0 months from the start (2026-08-17) to the low (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-28), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 105 then 116 (first third = 100); +17.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-10-06) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-06: the stock +206.4%, the Nifty 500 +6.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +18.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-09-07 | Breakout on 2026-10-06 over the pivot ₹679.00 on volume -26.2% vs normal; last close ₹449.60, -33.8% from the pivot — since fallen below the base's last low | no | three pullbacks, market pullbacks, breakout volume, consolidation |
| Base on top of base | 2026-06-02 | Breakout on 2026-07-23 over the pivot ₹469.40 on volume -88.8% vs normal; last close ₹449.60, -4.2% from the pivot (the same base also meets the high tight flag rules) | no | clear uptrend, market new lows, breakout volume |
| Saucer with handle | 2025-10-07 | Breakout on 2026-05-25 over the pivot ₹360.62 on volume +240.6% vs normal; last close ₹449.60, +24.7% from the pivot | no | clear uptrend, saucer shallow, vs market, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
