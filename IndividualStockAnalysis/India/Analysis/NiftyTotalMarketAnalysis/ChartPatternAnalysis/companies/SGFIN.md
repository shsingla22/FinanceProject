# SGFIN — SG FINSERVE LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-03-25 over the pivot ₹424.00 on volume +92.8% vs normal; last close ₹625.15, +47.4% from the pivot.** Qualifies — every core rule passes.

**§11:** +47.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SGFIN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 916). It ranks 916 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +52.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-08-05 (1.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 3.66x the average day of the 10 weeks before them — heavier — week by week 7.58x → 1.66x → 0.81x (falling), while the price went -23.9%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (591,013 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 4,477,612 | 7.58x | -22.9% |
| 2026-12-04 | 5 | 982,821 | 1.66x | -1.1% |
| 2026-12-08 (in progress) | 2 | 477,626 | 0.81x | -0.2% |
| **The 3 weeks** | 11 | 2,161,801 | **3.66x** | **-23.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹625.15 | ₹875.00 | ₹323.00 | 28.5% | ₹675.61 | ₹650.86 | 999,354 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹424.00 | 2026-02-12 | ₹424.00 |
| low −15% | 2026-03-09 | ₹361.25 |
| Pivot | 2026-02-12 | ₹424.00 |
| Breakout | 2026-03-25 | ₹430.00 |
| Last close | 2026-12-08 | ₹625.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 6.4% under the year's high ₹452.80 (2026-01-07) | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 31.3% from ₹323.00 (2026-02-02) to ₹424.00 (2026-02-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 5.8%, 7.9%, 4.1%, 13.4%, 6.4%, 21.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-06) traded 32.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-03-27); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 28 sessions (5.6 weeks) from 2026-02-12 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 14.8% from the base's high ₹424.00 to its low ₹361.25 (2026-03-09) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +2.6% from the double bottom pivot ₹413.30 (breakout 2025-12-22) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +92.8% against the 50-day average on 2026-03-25 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹430.00, +1.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.8% down from the top, 0.8 months from the start (2026-02-12) to the low (2026-03-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2026-02-12 to 2026-03-24 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-02-13, 2026-03-06), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 108 (first third = 100); +12.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-03-24) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-03-24: the stock +7.9%, the Nifty 500 -10.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +12.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-29 | Breakout on 2026-11-17 over the pivot ₹760.00 on volume +209.5% vs normal; last close ₹625.15, -17.7% from the pivot — since fallen below the base's last low | no | on top, second length, market new lows, consolidation |
| Base on top of base | 2026-07-01 | Breakout on 2026-10-29 over the pivot ₹727.45 on volume +448.4% vs normal; last close ₹625.15, -14.1% from the pivot (the same base also meets the flat base rules) | no | three bottoms |
| Cup with handle | 2026-05-07 | Breakout on 2026-07-01 over the pivot ₹630.00 on volume +925.7% vs normal; last close ₹625.15, -0.8% from the pivot | no | vs market, base length, upper half, above 10wk, no wedge |
| Flat base | 2026-05-07 | Breakout on 2026-07-01 over the pivot ₹650.00 on volume +925.7% vs normal; last close ₹625.15, -3.8% from the pivot | no | flat depth |
| Base on top of base | 2026-03-27 | Breakout on 2026-04-16 over the pivot ₹476.05 on volume +1646.9% vs normal; last close ₹625.15, +31.3% from the pivot | no | second length, market new lows, consolidation, rs in base |
| Cup with handle | 2026-01-07 | Breakout on 2026-03-25 over the pivot ₹424.00 on volume +92.8% vs normal; last close ₹625.15, +47.4% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| Cup with handle | 2026-02-12 | Breakout on 2026-03-24 over the pivot ₹412.00 on volume +248.6% vs normal; last close ₹625.15, +51.7% from the pivot | no | rounded, base length, upper half, above 10wk |
| Double bottom | 2026-02-12 | Breakout on 2026-03-24 over the pivot ₹412.00 on volume +248.6% vs normal; last close ₹625.15, +51.7% from the pivot | no | base length |
| Flat base | 2025-09-12 | Breakout on 2026-01-07 over the pivot ₹426.15 on volume +360.3% vs normal; last close ₹625.15, +46.7% from the pivot | no | flat depth, sideways |
| Base on top of base | 2025-12-22 | Breakout on 2026-01-07 over the pivot ₹420.00 on volume +360.3% vs normal; last close ₹625.15, +48.8% from the pivot | no | second length, market new lows, consolidation |
| Double bottom | 2025-10-14 | Breakout on 2025-12-22 over the pivot ₹413.30 on volume -34.8% vs normal; last close ₹625.15, +51.3% from the pivot | no | vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
