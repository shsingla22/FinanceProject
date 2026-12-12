# KFINTECH — Kfin Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-26 over the pivot ₹985.00 on volume +418.9% vs normal; last close ₹979.00, -0.6% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, rounded.

**§11:** -0.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/KFINTECH.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -9.6%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-12-29 (3.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.35x the average day of the 10 weeks before them — heavier — week by week 1.92x → 1.11x → 0.78x (falling), while the price went +4.7%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (930,330 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,789,194 | 1.92x | +5.8% |
| 2026-12-04 | 5 | 1,033,771 | 1.11x | -0.7% |
| 2026-12-08 (in progress) | 2 | 725,026 | 0.78x | -0.3% |
| **The 3 weeks** | 11 | 1,252,335 | **1.35x** | **+4.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹979.00 | ₹1,115.80 | ₹784.00 | 12.3% | ₹912.90 | ₹901.33 | 1,057,875 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹992.40 | 2026-08-21 | ₹992.40 |
| cup low −21% ₹784.00 | 2026-10-26 | ₹784.00 |
| Pivot | 2026-11-17 | ₹985.00 |
| Breakout | 2026-11-26 | ₹995.00 |
| Last close | 2026-12-08 | ₹979.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.3% under the year's high ₹1,215.00 (2025-10-28) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.4% from ₹784.95 (2026-05-18) to ₹992.40 (2026-08-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 12.6%, 9.7%, 6.9%, 7.5%, 7.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 58.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08, 2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.0% from the left peak ₹992.40 (2026-08-21) to the low ₹784.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.0% against the Nifty 500's 9.2% over the same weeks: 2.3x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 11 weekly closes (36.4%) in its lower third (≤ ₹853.47) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.2 months, 2026-08-21 to 2026-11-26 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-17 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹914.70 on 2026-11-20, 1.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 77.3% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹914.70 against the base's midpoint ₹888.20 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹914.70 against the 10-week average ₹882.98 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.1% from the pivot ₹985.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹985.00 is 0.7% below the left peak ₹992.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +418.9% against the 50-day average on 2026-11-26 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹995.00, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.0% down from the top, 2.2 months from the start (2026-08-21) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.0 weeks, 2026-08-21 to 2026-11-25 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 97 (first third = 100); -6.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.5% over 20 weeks (2025-12-26 → 2026-05-15) and has improved for 28 weeks since; still 16.0% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-25: the stock +12.6%, the Nifty 500 +4.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-04-22 | Breakout on 2026-11-26 over the pivot ₹985.00 on volume +418.9% vs normal; last close ₹979.00, -0.6% from the pivot | no | clear uptrend, prior uptrend, base length, three bottoms |
| Double bottom | 2026-08-21 | Breakout on 2026-11-05 over the pivot ₹903.10 on volume +24.4% vs normal; last close ₹979.00, +8.4% from the pivot | no | clear uptrend, prior uptrend, base length, breakout volume, rs in base |
| Flat base | 2026-06-22 | Breakout on 2026-07-27 over the pivot ₹930.00 on volume +836.5% vs normal; last close ₹979.00, +5.3% from the pivot | no | clear uptrend, prior uptrend, flat length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
