# USHAMART — Usha Martin Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-21 over the pivot ₹529.30 on volume +390.9% vs normal; last close ₹428.60, -19.0% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules).** Qualifies — every core rule passes.

**§11:** -19.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/USHAMART.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -1.5%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-10-11 (26.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.65x the average day of the 10 weeks before them — lighter — week by week 0.68x → 0.66x → 0.56x (falling), while the price went -7.8%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (624,382 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 427,116 | 0.68x | -3.2% |
| 2026-12-11 | 5 | 411,959 | 0.66x | -2.4% |
| 2026-12-15 (in progress) | 2 | 351,555 | 0.56x | -2.4% |
| **The 3 weeks** | 12 | 408,207 | **0.65x** | **-7.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹428.60 | ₹542.60 | ₹380.00 | 21.0% | ₹460.57 | ₹485.88 | 454,542 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-03 | ₹514.10 |
| top +2% | 2026-07-03 | ₹517.50 |
| 2nd base low | 2026-09-16 | ₹464.15 |
| Pivot | 2026-09-04 | ₹529.30 |
| Breakout | 2026-09-21 | ₹533.90 |
| Last close | 2026-12-15 | ₹428.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-04): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-04): up 74.5% from ₹302.30 (2025-06-16) to ₹527.50 (2026-06-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 7.8%, 6.1%, 4.0%, 8.5%, 5.7%, 9.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-03) traded 119.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31, 2026-09-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-07-03 over ₹505.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.4% over that pivot, to ₹517.50 on 2026-07-03 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹464.15 is 8.2% under the first base's pivot ₹505.40 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 55 sessions (11.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-21 the stock closed at a 52-week high; the Nifty 500 stood 5.1% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +390.9% against the 50-day average on 2026-09-21 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹533.90, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.3% down from the top, 2.5 months from the start (2026-07-03) to the low (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.0 weeks, 2026-07-03 to 2026-09-18 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-03, 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 100 (first third = 100); +0.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.8% under its 52-week high (2026-06-05) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-18: the stock +27.7%, the Nifty 500 +6.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-21 | Right side of the W forming for 59 sessions; pivot ₹495.60 is 15.6% above the last close ₹428.60 | no | vs market, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-11-12 | Right side of the W forming for 23 sessions; pivot ₹467.40 is 9.1% above the last close ₹428.60 | no | vs market, base length, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-06-04 | Breakout on 2026-07-03 over the pivot ₹505.40 on volume +6.9% vs normal; last close ₹428.60, -15.2% from the pivot | no | vs market, base length, breakout volume |
| Base on top of base | 2026-04-16 | Breakout on 2026-05-27 over the pivot ₹490.00 on volume +842.7% vs normal; last close ₹428.60, -12.5% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base rules) | no | market new lows |
| Double bottom | 2025-11-10 | Breakout on 2026-05-07 over the pivot ₹470.00 on volume +2.9% vs normal; last close ₹428.60, -8.8% from the pivot | no | vs market, second bottom, breakout volume |
| Ascending base | 2026-02-10 | Breakout on 2026-04-16 over the pivot ₹443.25 on volume -52.1% vs normal; last close ₹428.60, -3.3% from the pivot | no | clear uptrend, higher lows, market pullbacks, breakout volume |
| Double bottom | 2026-01-06 | Breakout on 2026-04-09 over the pivot ₹430.40 on volume -38.3% vs normal; last close ₹428.60, -0.4% from the pivot (another base of the same kind, from 2026-02-10, broke out the same day) | no | vs market, upper half, above 10wk, breakout volume, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
