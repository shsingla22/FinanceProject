# THANGAMAYL — Thangamayil Jewellery Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-07-27 over the pivot ₹7,165.00 on volume +19.6% vs normal; last close ₹3,523.30, -50.8% from the pivot — since fallen below the base's last low.** Does not qualify — fails breakout volume.

**§11:** -50.8% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/THANGAMAYL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +8.3%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-02-19 (16.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.89x the average day of the 10 weeks before them — about the same — week by week 0.84x → 0.97x → 0.81x (mixed), while the price went -10.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (80,321 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 67,736 | 0.84x | -6.1% |
| 2026-12-11 | 5 | 77,695 | 0.97x | -1.4% |
| 2026-12-15 (in progress) | 2 | 65,237 | 0.81x | -3.6% |
| **The 3 weeks** | 12 | 71,469 | **0.89x** | **-10.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,523.30 | ₹7,430.00 | ₹3,057.00 | 52.6% | ₹4,133.26 | ₹5,023.45 | 79,354 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹3,433.30 | 2026-05-13 | ₹3,433.30 |
| flag top +109% | 2026-07-09 | ₹7,165.00 |
| flag low −14% | 2026-07-17 | ₹6,139.00 |
| Pivot | 2026-07-09 | ₹7,165.00 |
| Breakout | 2026-07-27 | ₹7,309.50 |
| Last close | 2026-12-15 | ₹3,523.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 309.4% from ₹1,750.10 (2025-07-28) to ₹7,165.00 (2026-07-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.8%; the stock's usual weekly range 9.7%); ranges 15.7%, 8.6%, 10.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 78.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05, 2026-06-12, 2026-07-03, 2026-07-10); 1 such down week(s) (2026-05-15) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 108.7% from ₹3,433.30 (2026-05-13) to ₹7,165.00 (2026-07-09) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 39 sessions (7.8 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 14.3% from the top ₹7,165.00 to the flag's low ₹6,139.00 (2026-07-17) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 2.4 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 73.5% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 3 weekly closes lie within 7.3% of one another | ✅ pass |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in a mixed phase when the pole topped (2026-07-09) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | +19.6% against the 50-day average on 2026-07-27 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹7,309.50, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.3% down from the top, 0.3 months from the start (2026-07-09) to the low (2026-07-17) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-10), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 108 (first third = 100); +7.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-07-24) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-24: the stock +86.1%, the Nifty 500 -2.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +24.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-01-08 | Breakout on 2026-04-15 over the pivot ₹4,240.40 on volume +22.0% vs normal; last close ₹3,523.30, -16.9% from the pivot | no | on top, breakout volume, three bottoms |
| Double bottom | 2026-01-08 | Breakout on 2026-04-10 over the pivot ₹4,094.40 on volume -1.6% vs normal; last close ₹3,523.30, -13.9% from the pivot | no | vs market, second bottom, breakout volume |
| Flat base | 2025-11-13 | Breakout on 2026-01-07 over the pivot ₹3,577.90 on volume +286.7% vs normal; last close ₹3,523.30, -1.5% from the pivot | no | flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
