# BBOX — Black Box Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-07 over the pivot ₹983.35 on volume +936.8% vs normal; last close ₹1,021.35, +3.9% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, market new lows, rs in base, rs outperform.

**§11:** +3.9% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BBOX.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +94.1%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-07-22 (23.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.92x the average day of the 10 weeks before them — heavier — week by week 1.02x → 4.90x → 2.73x (mixed), while the price went +18.7%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,159,211 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,183,106 | 1.02x | +5.7% |
| 2026-12-11 | 5 | 5,677,814 | 4.90x | +18.3% |
| 2026-12-15 (in progress) | 2 | 3,164,798 | 2.73x | -5.1% |
| **The 3 weeks** | 12 | 3,386,183 | **2.92x** | **+18.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,021.35 | ₹1,165.00 | ₹444.30 | 12.3% | ₹901.51 | ₹875.50 | 1,752,302 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-07 | ₹884.85 |
| top +11% | 2026-10-14 | ₹952.00 |
| 2nd base low | 2026-10-26 | ₹769.55 |
| Pivot | 2026-12-02 | ₹983.35 |
| Breakout | 2026-12-07 | ₹1,046.65 |
| Last close | 2026-12-15 | ₹1,021.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-13): the left peak is 23.6% under the year's high ₹1,103.00 (2026-06-05) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-13): up 93.7% from ₹435.05 (2025-09-05) to ₹842.50 (2026-08-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.9%; the stock's usual weekly range 9.8%); ranges 7.3%, 12.1%, 15.4%, 7.1%, 7.5%, 13.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 54.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-09, 2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-07 over ₹854.60 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.4% over that pivot, to ₹952.00 on 2026-10-14 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹769.55 is 10.0% under the first base's pivot ₹854.60 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 36 sessions (7.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-07 the stock did not close at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +936.8% against the 50-day average on 2026-12-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,046.65, +6.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.2% down from the top, 0.4 months from the start (2026-10-14) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.2 weeks, 2026-10-14 to 2026-12-04 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 96 (first third = 100); -7.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 35.9% over 13 weeks (2026-06-05 → 2026-09-04) and has improved for 13 weeks since; still 20.8% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-04: the stock -15.6%, the Nifty 500 +7.0% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-21 | Breakout on 2026-10-07 over the pivot ₹854.60 on volume +312.7% vs normal; last close ₹1,021.35, +19.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, consolidation, rs recovery |
| Double bottom | 2026-08-13 | Breakout on 2026-09-21 over the pivot ₹805.90 on volume +151.6% vs normal; last close ₹1,021.35, +26.7% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation, rs recovery |
| Double bottom | 2025-10-07 | Breakout on 2026-02-11 over the pivot ₹579.95 on volume +91.8% vs normal; last close ₹1,021.35, +76.1% from the pivot | no | clear uptrend, vs market, rs in base |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
