# LUPIN — Lupin Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 11 sessions; pivot ₹2,164.90 is 3.1% above the last close ₹2,100.10.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform.

![weekly chart with the general market](../charts/LUPIN.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +2.4%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2001-09-10 (25.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.29x the average day of the 10 weeks before them — heavier — week by week 2.03x → 0.80x → 0.68x (falling), while the price went +4.2%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (736,631 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,493,457 | 2.03x | +3.5% |
| 2026-12-11 | 5 | 589,321 | 0.80x | -0.3% |
| 2026-12-15 (in progress) | 2 | 497,951 | 0.68x | +1.0% |
| **The 3 weeks** | 12 | 950,816 | **1.29x** | **+4.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,100.10 | ₹2,529.50 | ₹1,892.90 | 17.0% | ₹2,017.59 | ₹2,174.67 | 793,588 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-30 | ₹2,111.00 |
| top +5% | 2026-12-01 | ₹2,164.90 |
| 2nd base low | 2026-12-11 | ₹2,080.00 |
| Pivot | 2026-12-01 | ₹2,164.90 |
| Last close | 2026-12-15 | ₹2,100.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-11-04): the left peak is 18.5% under the year's high ₹2,529.50 (2026-07-16) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-11-04): up 8.9% from ₹1,892.90 (2026-10-23) to ₹2,062.10 (2026-11-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 2.4%; the stock's usual weekly range 3.9%); ranges 6.8%, 2.4%, 1.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 26.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-30 over ₹2,062.10 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.0% over that pivot, to ₹2,164.90 on 2026-12-01 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,080.00 is 0.9% above the first base's pivot ₹2,062.10 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 3.9% down from the top, 0.3 months from the start (2026-12-01) to the low (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.2 weeks, 2026-12-01 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 100 (first third = 100); +0.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.9% over 33 weeks (2026-03-27 → 2026-11-13) and has improved for 5 weeks since; still 21.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -7.6%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-04 | Breakout on 2026-11-30 over the pivot ₹2,062.10 on volume +276.1% vs normal; last close ₹2,100.10, +1.8% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-02-26 | Breakout on 2026-05-06 over the pivot ₹2,381.00 on volume +182.1% vs normal; last close ₹2,100.10, -11.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | prior uptrend |
| Ascending base | 2025-04-03 | Breakout on 2026-05-06 over the pivot ₹2,377.60 on volume +182.1% vs normal; last close ₹2,100.10, -11.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, three bottoms |
| Flat base | 2026-01-07 | Breakout on 2026-02-17 over the pivot ₹2,244.50 on volume +15.7% vs normal; last close ₹2,100.10, -6.4% from the pivot | no | prior uptrend, breakout volume |
| Base on top of base | 2025-12-12 | Breakout on 2026-01-06 over the pivot ₹2,146.90 on volume +95.2% vs normal; last close ₹2,100.10, -2.2% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
