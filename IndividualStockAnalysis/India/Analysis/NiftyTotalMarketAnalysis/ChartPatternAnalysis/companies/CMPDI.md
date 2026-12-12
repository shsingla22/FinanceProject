# CMPDI — CENTRAL MINE P N D INST L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-03 over the pivot ₹273.70 on volume +53.4% vs normal; last close ₹203.46, -25.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails second length, market new lows, consolidation.

**§11:** -25.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/CMPDI.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 457). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +32.1%, Nifty 500 +18.3%, Nifty Smallcap 250 +27.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-03-30 (0.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 3.57x the average day of the 10 weeks before them — heavier — week by week 0.57x → 7.05x → 0.85x (mixed), while the price went +12.9%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,173,057 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 672,481 | 0.57x | +2.0% |
| 2026-12-04 | 5 | 8,267,032 | 7.05x | +12.7% |
| 2026-12-08 (in progress) | 2 | 1,000,825 | 0.85x | -1.8% |
| **The 3 weeks** | 11 | 4,184,248 | **3.57x** | **+12.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹203.46 | ₹283.69 | ₹150.16 | 28.3% | ₹192.05 | ₹223.18 | 1,770,696 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-16 | ₹258.51 |
| top +2% | 2026-06-16 | ₹259.95 |
| 2nd base low | 2026-06-22 | ₹239.25 |
| Pivot | 2026-07-02 | ₹273.70 |
| Breakout | 2026-07-03 | ₹277.50 |
| Last close | 2026-12-08 | ₹203.46 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-13): only 28 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-13): only 28 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 6.3%; the stock's usual weekly range 10.6%); ranges 9.6%, 11.6%, 15.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-19) traded 80.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-06-16 over ₹256.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.5% over that pivot, to ₹259.95 on 2026-06-16 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹239.25 is 6.5% under the first base's pivot ₹256.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-03 the stock closed at a 52-week high; the Nifty 500 stood 3.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +53.4% against the 50-day average on 2026-07-03 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹277.50, +1.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.0% down from the top, 0.2 months from the start (2026-06-16) to the low (2026-06-22) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.4 weeks, 2026-06-16 to 2026-07-02 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-06-19), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 106 (first third = 100); +6.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | under six months of RS history | — n/a |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +11.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-13 | Breakout on 2026-06-16 over the pivot ₹256.00 on volume +57.0% vs normal; last close ₹203.46, -20.5% from the pivot | no | vs market, base length, second bottom, consolidation |
| Ascending base | 2026-03-30 | Breakout on 2026-05-04 over the pivot ₹193.00; last close ₹203.46, +5.4% from the pivot | no | three pullbacks, higher lows, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
