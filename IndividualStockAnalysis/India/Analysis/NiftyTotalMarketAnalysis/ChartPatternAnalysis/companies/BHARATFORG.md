# BHARATFORG — Bharat Forge Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹2,049.00 is 3.7% above the last close ₹1,975.00.** Does not qualify — fails vs market, upper half, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BHARATFORG.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +42.8%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-04-04 (23.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.00x the average day of the 10 weeks before them — heavier — week by week 1.30x → 3.05x → 1.17x (mixed), while the price went +11.5%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,208,231 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,565,011 | 1.30x | +1.9% |
| 2026-12-11 | 5 | 3,682,759 | 3.05x | +5.4% |
| 2026-12-15 (in progress) | 2 | 1,408,178 | 1.17x | +3.8% |
| **The 3 weeks** | 12 | 2,421,267 | **2.00x** | **+11.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,975.00 | ₹2,295.00 | ₹1,323.80 | 13.9% | ₹1,795.75 | ₹1,958.86 | 1,548,275 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,295.00 | 2026-08-10 | ₹2,295.00 |
| cup low −27% ₹1,680.10 | 2026-11-06 | ₹1,680.10 |
| Pivot | 2026-12-08 | ₹2,049.00 |
| Last close | 2026-12-15 | ₹1,975.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 108.5% from ₹1,100.50 (2025-08-29) to ₹2,295.00 (2026-08-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 12.9%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 53.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-11); 1 such down week(s) (2026-11-20) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.8% from the left peak ₹2,295.00 (2026-08-10) to the low ₹1,680.10 (2026-11-06) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.8% against the Nifty 500's 9.8% over the same weeks: 2.7x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 10 of the cup's 18 weekly closes (55.6%) in its lower third (≤ ₹1,885.07) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.2 months, 2026-08-10 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-12-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,872.50 on 2026-12-11, 0.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 100.8% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,872.50 against the base's midpoint ₹1,987.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,872.50 against the 10-week average ₹1,779.94 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.6% from the pivot ₹2,049.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,049.00 is 10.7% below the left peak ₹2,295.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 26.8% down from the top, 2.9 months from the start (2026-08-10) to the low (2026-11-06) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.6 weeks, 2026-08-10 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 88 (first third = 100); -6.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.0% over 15 weeks (2026-08-07 → 2026-11-20) and has improved for 4 weeks since; still 14.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -2.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +10.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Breakout on 2026-12-08 over the pivot ₹1,884.70 on volume +885.9% vs normal; last close ₹1,975.00, +4.8% from the pivot | no | clear uptrend, flat length, rs recovery, rs outperform |
| Cup with handle | 2026-11-05 | Breakout on 2026-11-30 over the pivot ₹1,794.40 on volume +213.5% vs normal; last close ₹1,975.00, +10.1% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-06-29 | Breakout on 2026-08-07 over the pivot ₹2,238.00 on volume +1.6% vs normal; last close ₹1,975.00, -11.8% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | market new lows, breakout volume |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-22 over the pivot ₹2,059.50 on volume +43.6% vs normal; last close ₹1,975.00, -4.1% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-15 over the pivot ₹1,988.50 on volume +41.7% vs normal; last close ₹1,975.00, -0.7% from the pivot | no | depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2026-05-08 | Breakout on 2026-06-15 over the pivot ₹1,988.50 on volume +41.7% vs normal; last close ₹1,975.00, -0.7% from the pivot | no | depth, vs market, base length, second bottom |
| Base on top of base | 2026-02-26 | Breakout on 2026-05-07 over the pivot ₹1,949.90 on volume +389.5% vs normal; last close ₹1,975.00, +1.3% from the pivot (the same base also meets the base on top of base and flat base rules) | no | short advance |
| Double bottom | 2026-03-06 | Breakout on 2026-04-15 over the pivot ₹1,812.00 on volume +5.6% vs normal; last close ₹1,975.00, +9.0% from the pivot | no | base length, breakout volume, consolidation |
| Base on top of base | 2025-11-19 | Breakout on 2026-02-03 over the pivot ₹1,506.50 on volume +631.8% vs normal; last close ₹1,975.00, +31.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
