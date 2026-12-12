# HAPPYFORGE — HAPPY FORGINGS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-05-07 over the pivot ₹1,398.00 on volume +318.9% vs normal; last close ₹1,935.90, +38.5% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** +38.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/HAPPYFORGE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 380). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +82.0%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-12-27 (2.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.83x the average day of the 10 weeks before them — about the same — week by week 0.61x → 0.95x → 0.96x (rising), while the price went +7.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (257,568 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 157,698 | 0.61x | -0.4% |
| 2026-12-04 | 5 | 243,407 | 0.95x | +6.5% |
| 2026-12-08 (in progress) | 2 | 247,264 | 0.96x | +1.3% |
| **The 3 weeks** | 11 | 212,942 | **0.83x** | **+7.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,935.90 | ₹2,470.00 | ₹1,000.10 | 21.6% | ₹1,856.20 | ₹1,803.49 | 275,139 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-02-12 | ₹1,286.60 |
| top +15% | 2026-02-20 | ₹1,370.00 |
| 2nd base low | 2026-04-02 | ₹1,135.00 |
| Pivot | 2026-04-20 | ₹1,398.00 |
| Breakout | 2026-05-07 | ₹1,412.20 |
| Last close | 2026-12-08 | ₹1,935.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-01-05): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-01-05): up 64.8% from ₹724.10 (2025-04-07) to ₹1,193.60 (2026-01-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 6.4%, 14.2%, 8.2%, 8.9%, 5.8%, 9.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 41.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-13, 2026-02-20, 2026-05-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-02-12 over ₹1,193.60 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.8% over that pivot, to ₹1,370.00 on 2026-02-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,135.00 is 4.9% under the first base's pivot ₹1,193.60 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 48 sessions (9.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-05-07 the stock closed at a 52-week high; the Nifty 500 stood 3.7% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +318.9% against the 50-day average on 2026-05-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,412.20, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.2% down from the top, 1.3 months from the start (2026-02-20) to the low (2026-04-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.6 weeks, 2026-02-20 to 2026-05-06 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13, 2026-04-02), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 103 (first third = 100); +1.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.5% under its 52-week high (2026-04-30) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-05-06: the stock +32.4%, the Nifty 500 -3.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 17 sessions; pivot ₹1,999.90 is 3.3% above the last close ₹1,935.90 | no | clear uptrend, flat length, consolidation, rs recovery |
| Ascending base | 2026-05-22 | Breakout on 2026-08-31 over the pivot ₹2,340.00 on volume +70.5% vs normal; last close ₹1,935.90, -17.3% from the pivot — since fallen below the base's last low | no | three pullbacks, higher lows, market pullbacks |
| Base on top of base | 2026-06-22 | Breakout on 2026-07-15 over the pivot ₹1,600.00 on volume -48.4% vs normal; last close ₹1,935.90, +21.0% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, breakout volume, consolidation |
| Double bottom | 2026-05-22 | Breakout on 2026-06-22 over the pivot ₹1,470.00 on volume +730.2% vs normal; last close ₹1,935.90, +31.7% from the pivot | no | depth, vs market, base length |
| Base on top of base | 2026-05-08 | Breakout on 2026-06-22 over the pivot ₹1,490.00 on volume +730.2% vs normal; last close ₹1,935.90, +29.9% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-02-20 | Breakout on 2026-04-23 over the pivot ₹1,345.00 on volume +41.8% vs normal; last close ₹1,935.90, +43.9% from the pivot | no | base length, second bottom |
| Ascending base | 2025-08-05 | Breakout on 2026-02-12 over the pivot ₹1,193.60 on volume +743.2% vs normal; last close ₹1,935.90, +62.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market pullbacks |
| Base on top of base | 2025-12-02 | Breakout on 2025-12-23 over the pivot ₹1,095.00 on volume +22.3% vs normal; last close ₹1,935.90, +76.8% from the pivot | no | clear uptrend, second length, market new lows, breakout volume, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
