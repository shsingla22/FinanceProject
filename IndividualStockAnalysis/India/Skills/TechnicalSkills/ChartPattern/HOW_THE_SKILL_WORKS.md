# How the ChartPattern skill works — every pattern, every rule, exactly

This document describes what the skill does from start to finish, and how each rule of *Common chart patterns* is turned into a measurement. The document describes **seven different patterns**:

1. the cup with handle
2. the saucer with handle
3. the double bottom
4. the flat base
5. the high tight flag
6. the base on top of a base
7. the ascending base

Each is a separate pattern with its own module, its own way of being found and its own rules. Every one of them is also judged by the document's **general rules for strong price patterns**.

Every number below is in `scripts/config.py`. Two kinds of number appear:

- **Document** — the number is in *Common chart patterns* and is used as written.
- **Skill** — the document states the rule in words only ("rounded", "tight", "clear and definite", "a little below", "keep making new lows"). The number is this skill's reading of it. It is marked *Skill* everywhere and can be tuned in `config.py`.

---

## 1. What the skill does, in one paragraph

For each company in the price store, the skill does the following. The store holds the 752 NiftyTotalMarket companies plus the other 500 of the 1,250 largest listed companies by market value (the *size list*; marked **Size** in the report, **NTM** for index members):
1. loads daily prices and volume from the exchanges' own files, adjusted for splits and bonuses;
2. builds weekly bars;
3. loads the general market from NSE's index files: Nifty 50, Midcap 150, Smallcap 250, Microcap 250, Nifty 500 and others, with their volume and turnover;
4. looks for each of the seven patterns whose base completed or is still forming in the last year;
5. judges each one against the **5 general rules** plus **the pattern's own rules**;
6. labels where it stands today (breakout, forming, failed, …);
7. draws a weekly chart with the general market beneath it, writes a page per company, and writes one report over all of them.

A pattern **qualifies** only when every one of its **core** rules passes. The other rules are **strengtheners**: shown, but not required.

---

## 2. The steps

```
 exchange files ──► daily data per company ──► split/bonus adjustment ──► weekly bars ─┐
 NSE index files ─► the general market (phase, new lows, falls, turnover) ─────────────┤
                                                                                       ▼
   report ◄── company pages + charts ◄── status ◄── rules ◄── find each of the 7 patterns
```

| Step | Where | What happens |
|---|---|---|
| 1. Collect | `PriceVolume/fetch_price_volume.py` | NSE's and BSE's daily files, NSE's index file (close, volume, turnover) and NSE's corporate-action file, from 8 July 2024. Re-running it reads only the days not yet on file. |
| 2. Adjust | `fetch_price_volume.adjusted()` | Earlier prices × later split/bonus factors; earlier volumes ÷ them |
| 3. Bars | `scripts/data.py` | Daily NSE open, high, low and close, with volume = NSE + BSE; weekly bars (Mon–Fri) |
| 4. Market | `scripts/market.py` | Each index's phase (uptrend / correction / mixed), its new lows, its falls, its turnover against normal (section 4) |
| 5. Find + judge | `scripts/patterns/*.py` | One module per pattern, run in order: cup → saucer → double bottom → flat base → high tight flag → base on base → ascending base. The later ones are told what the earlier ones found, because the document defines them by an earlier base (section 6). |
| 6. Write | `scripts/scan.py`, `scripts/chart.py` | Charts, company pages, the report, `_patterns.csv` |
| 7. Check | `scripts/evaluate.py`, `scripts/test_skill.py` | Section 11 |

**Nothing after the day being examined is used.** Averages and the market's phase are taken as they stood on the day. The evaluation re-runs every breakout of every pattern on the bars of the day before and finds the same pattern forming, with the same start and the same pivot: 5,505 of 5,505.

---

## 3. The data

| Item | Exactly |
|---|---|
| Price | NSE's daily open, high, low and close |
| Volume | NSE + BSE volume of the same day |
| Market | NSE's index file: **Nifty 50, Next 50, 100, 500, Total Market, Midcap 150, Midcap 100, Smallcap 250, Smallcap 100, Microcap 250**, each with open, high, low, close, volume and turnover (₹ crore) |
| Start | 8 July 2024, when NSE and BSE moved to the current daily file layout |
| Splits, bonuses, consolidations | The ratio NSE states, applied only if the price on the ex-date bears it out (within 15%) |
| Demergers | The ex-date's opening price over the previous close |
| A split NSE's file misses | Read from the price only if it is a clean ratio within 4% **and** BSE shows the same move |
| Dividends | Not adjusted |

---

## 4. The general market — `scripts/market.py`

| Measure | Exactly | Used by |
|---|---|---|
| **Phase** of an index on a day | **Uptrend** = the close above its 30-week (150-session) average, and that average higher than 5 weeks earlier. **Correction** = the close below the average, and the average lower than 5 weeks earlier. Anything else = **mixed**. (*Skill*: the document says "bull market" and "general market declining" in words.) | High tight flag ("during a bull market"); the chart's red shading |
| **New low** | A close lower than every close of the 63 sessions (three months) before it | Base on top of base ("the general market averages keep making new lows") |
| **Fall over a period** | The index's change from one day to another; the deepest fall from a high to a later low | Ascending base ("each pullback occurs due to the general market declining"); the cup, saucer and double bottom "2.5 times the market's decline" rule |
| **Below its high** | How far the index stands under its 52-week high on a day | Base on top of base ("first to emerge to new highs") |
| **Turnover vs normal** | The index's traded value over the last 10 sessions against the 50 before | The report's market table |
| **Segment** of a company | By market-value rank: 1–100 Nifty 100, 101–250 Midcap 150, 251–500 Smallcap 250, 501–750 Microcap 250; beyond 750 (the size list) compared with the Microcap 250, the nearest index | Each company page ("the market around it") |

The market used in the rules is the **Nifty 500**, the broad market of which the NiftyTotalMarket's larger companies are part. The other indices are shown beside it in the report and the charts.

---

## 5. The general rules — every pattern — `scripts/rules.py`

"The base" is the pattern's consolidation: a cup, a saucer, a W, a flat base, a flag, a second base, or an ascending base. Its **start** is its left peak (for a flag, the flag's top; for an ascending base, its first high).

| # | Document says | Exactly how it is measured | Passes when | Type |
|---|---|---|---|---|
| G1 | "Should have a clear and definite price uptrend prior to beginning of base pattern." | (a) The base's start within 10% of the highest high of the 252 sessions before it. A start further below is a lower high under an earlier top: a base in a downtrend. (b) The 30-week average on that day higher than 10 weeks earlier. | both; *n/a* under 63 sessions of history | **Core** · *Skill*: 10%, 30/10 weeks |
| G2 | "Look for atleast 30% increase in prior uptrend." | The start's high over the lowest low of the 252 sessions before it, minus 1 | **≥ 30%** | **Core** · Document: 30% |
| G3 | "Constructive patterns have tight price areas — small price variation from high to low of a week." | A tight week has a range (high−low)/close at most 60% of the stock's median weekly range of the year before the base. Counted over the base's last 6 weeks. | **≥ 2** tight weeks | Strengthener · *Skill* |
| G4 | "Look for volume dry ups near the lows of a price pattern." | The quietest week trading in the lowest quarter of the base, against the base's average weekly volume | **≤ 75%** | Strengthener · *Skill* |
| G5 | "Big volume increases are valuable … accumulation … Check weekly volume." | Up weeks on volume ≥ 1.5× the 10-week average, against such down weeks, from the base's low to its end | ≥ 1, and more than the down weeks | Strengthener · *Skill* |

For a **base on top of a base**, G1 and G2 are measured into the *first* base. The uptrend before the whole structure is the one the rule asks for; the second base sits on a base, not on a rise.

---

## 6. The seven patterns

**Breakout volume, every pattern.** The document gives a number only for the cup ("at least 40–50% above normal"). For the flat base it says "the breakout on high volumes", and for the high tight flag "volume suddenly rises at the buy point". The skill uses the cup's number for every pattern: breakout-day volume (NSE + BSE) at least **+40%** above the average of the 50 sessions before (**core**). It labels **+200%** and more a major breakout, and checks that the stock "charges upward" by closing in the upper half of the day's range (strengthener).

### 6.1 Cup with handle — `patterns/cup_with_handle.py`

**How it is found:**
- **Left peak:** the highest high within 15 sessions either side.
- **Cup:** the decline to the lowest low (10% or more), until the right side is back within 12% of the peak and in the upper half of the base.
- **Handle:** the pullback from the right side's high; each new high restarts it.
- **Pivot:** the handle's high.
- **Breakout:** the first close above the pivot after a handle of 5+ sessions.

A right side that runs 3% past the peak with no week-long pullback is a cup without a handle (listed, not judged). **A base longer than 6¼ months is not a cup**: it is left to the saucer.

| # | Document says | Measured as | Passes when | Type |
|---|---|---|---|---|
| C1 | "correction … from 12–15% … to upwards of 33%" / "Deep 50% cuts generally don't work" | Left peak's high to the cup's lowest low | 12% ≤ depth < 50% | **Core** |
| C2 | (same) | Depth | ≤ 33% | Strengthener |
| C3 | "a downturn more than 2.5 times the average market decline … too wide and loose" | The Nifty 500's deepest fall between the left peak and the cup low | depth ≤ 2.5 × that | **Core** · Document |
| C4 | "rounded rather than narrow V" | The cup's weekly closes in its lower third | ≥ 40% of its weeks, and ≥ 3 | **Core** · *Skill* |
| C5 | "base length … 3–6 months" | Left peak to breakout (or today) | 2.75–6.25 months | **Core** |
| H1 | "more than 1 or 2 weeks … up to 6 weeks" | Sessions from the pivot day | 5–30 | **Core** |
| H2 | "Has a downward shakeout" | The handle's low after its first 3 days, ≥ 0.5% under their low | yes | **Core** · *Skill* |
| H3 | "Volumes may dry up near the lows of the handle" | The quietest 5-session average in the handle, against the 50-day average before it | ≤ 75% | Strengthener · *Skill* |
| H4 | "upper half of the base" | The handle low against the midpoint of peak and cup low | ≥ midpoint | **Core** |
| H5 | "above the 10 week moving average" | The handle low against the 10-week average that day | ≥ it | **Core** |
| H6 | "Upward wedging … error prone" | The handle's daily lows and highs both trending up (least squares) | not both rising | **Core** · *Skill* |
| H7 | "contained within 10–12% unless … a very big cup" | Drop from the pivot to the handle low | ≤ 12% (≤ 15% for a cup ≥ 33% deep or over 6 months) | **Core** |
| P1 | "Pivot points usually happen 5–10% below … previous peak" | The pivot against the left peak | 5–10% below | Strengthener |
| P2/P3 | breakout volume; "charges upwards" | as above | +40% (core); upper half (strengthener) | |

### 6.2 Saucer with handle — `patterns/saucer_with_handle.py`

The document: *"Similar to cup and handle. Difference is that it stretches over a longer period of time, making the pattern shallower."*

**How it is found:** the same left peak, decline, right side and handle as a cup, but a base **longer than a cup's six months** (more than 6¼ months). A base is either a cup or a saucer, never both.

| # | Document says | Measured as | Passes when | Type |
|---|---|---|---|---|
| S1 | "stretches over a longer period of time" | Left peak to breakout (or today) | > 6¼ months (by detection), up to 15 months | **Core** · *Skill*: 15 months |
| S2 | "making the pattern shallower" | Depth | 12% to **25%** | **Core** · *Skill*: 25% |
| S3 | "similar to cup": rounded | Weekly closes in the lower third | ≥ 40% and ≥ 3 | **Core** |
| S4 | "similar to cup": 2.5× the market | as C3 | ≤ 2.5× | **Core** |
| H1–H7, P1–P3 | "similar to cup and handle" | The cup's handle and pivot rules | as 6.1 | as 6.1 |

### 6.3 Double bottom — `patterns/double_bottom.py`

**How it is found:**
- From a left peak, a **first bottom**.
- A rally (the **middle of the W**) into the upper half of the base and below the peak.
- A **second bottom** at least 2 weeks later, between 6% under and 3% over the first.
- Then the right side.
- **Pivot:** a close above the middle of the W before any week-long pullback is the breakout, with the middle as pivot. If the right side first pulls back for a week near the middle, that is a **handle**, and its high is the pivot.

| # | Document says | Measured as | Passes when | Type |
|---|---|---|---|---|
| W1 | "Looks like a W" | the shape above | (detection) | — |
| W2 | "Second bottom … matches the first … or slightly undercuts it by 1–2 points" / "Where the second bottom doesn't match or undercut it might be a faulty pattern" | The second bottom against the first | from **4% under** to **1% over** | **Core** · *Skill*: points on a US stock read as up to 4% |
| W3 | "depth … similar to cup formation" | Peak to the lower bottom | 12% ≤ depth < 50% | **Core** |
| W4 | (cup's) 2.5× the market | as C3 | ≤ 2.5× | **Core** |
| W5 | "horizontal length similar to cup formation" | Peak to breakout (or today) | 2.75–6.25 months | **Core** |
| W6 | "The middle of the W should stop somewhere a little below the pattern's peak price" | The middle's high against the peak | 0–15% below | **Core** · *Skill*: 15% |
| W7 | "The pivot should be equal in price to the middle of the W" / "If … a handle then the peak price of the handle determines the pivot" | Which price is the pivot | stated (shown, not scored) | Strengthener |
| H1–H7 | "The same rules apply to the handle as in the cup with a handle" | The cup's handle rules, **only when a handle formed** | as 6.1 | **Core** |
| P2/P3 | breakout volume | as above | +40% | **Core** |

### 6.4 Flat base — `patterns/flat_base.py`

**How it is found:** from a high (the highest within two weeks either side), the price moves sideways with no close above the base's high and no fall of more than 20% under it. The first close above the base's high, after at least 3 weeks, is the breakout. The base's high is the pivot.

| # | Document says | Measured as | Passes when | Type |
|---|---|---|---|---|
| F1 | "Moves straight sideways … for at least 5 or 6 weeks" | Sessions from the base's start to the breakout (or today) | ≥ **25** (5 weeks) | **Core** · Document |
| F2 | "It does not correct more than 10% or 15%" | The base's high to its low | ≤ **15%** | **Core** · Document |
| F3 | (the tighter of the two) | same | ≤ 10% | Strengthener |
| F4 | "straight sideways in a tight price range" | The closes' least-squares line across the base, as a share of price | moves ≤ 10% | **Core** · *Skill* |
| F5 | "Usually a second stage base … after the stock has advanced 20% or more off a cup with handle, saucer with handle or double bottom" | A cup, saucer or double bottom of the stock broke out in the 6 months before; the stock rose ≥ 20% from that pivot to the flat base's start | both | Strengthener ("usually") · *Skill*: 6 months |
| P2 | "Pivot point is the breakout on high volumes" | Breakout volume | ≥ +40% | **Core** |

### 6.5 High tight flag — `patterns/high_tight_flag.py`

**How it is found:**
- **Flag top:** a high that is the highest within two weeks either side.
- **Pole start:** the lowest low 2 to 9 weeks before the top; the pole must have risen 90% or more.
- **Flag:** runs from the top without falling more than 30% under it.
- **Breakout:** the first close above the flag's high, after at least 5 sessions.

| # | Document says | Measured as | Passes when | Type |
|---|---|---|---|---|
| T1 | "moving 100%–120% in a very short period … the pole" | Pole start's low to the flag top's high | ≥ **100%** | **Core** · Document |
| T2 | "(4–8 weeks)" | Sessions from pole start to top ÷ 5 | 4–8 weeks (± ½) | **Core** · Document |
| T3 | "corrects sideways no more than 10%–25% … the flag" | The flag's top to its low | ≤ **25%** | **Core** · Document |
| T4 | "usually in 3, 4, 5 weeks" | The flag's length | 3–5 weeks (± ½) | Strengthener ("usually") |
| T5 | "Volume subsides at the flag" | The flag's average daily volume against the pole's | ≤ 75% | **Core** · *Skill*: 75% |
| T6 | "Tight closes at the flag" | The flag's weekly closes | within 10% of one another | Strengthener · *Skill* |
| T7 | "Occurs in few stocks during a bull market" | The Nifty 500's phase on the day the pole topped | uptrend | Strengthener |
| T8 | "Volume suddenly rises at the buy point" | Breakout volume | ≥ +40% | **Core** |

### 6.6 Base on top of base — `patterns/base_on_base.py`

**How it is found:**
- From **every breakout of another base** of the stock (a cup, saucer, double bottom or flat base), the advance runs while each new closing high comes within two weeks of the last.
- When two weeks pass under the top, that is the **second base**.
- The first close above its high is its breakout.
- The top never moves once a base has formed under it, so the pattern reads the same on every day.

| # | Document says | Measured as | Passes when | Type |
|---|---|---|---|---|
| B1 | "Powerful stock breaks out of its base …" | The earlier base and its breakout | stated | Strengthener |
| B2 | "… advances but is unable to increase normal 20–30%" | The top against the first base's pivot | rose **< 20%** | **Core** · Document |
| B3 | "builds a second … consolidation area just on top of its previous base" | The second base's low against the first base's pivot | at most **10%** under it | **Core** · *Skill*: 10% |
| B4 | "a second back and forth price consolidation" | The second base's length | ≥ **20** sessions (4 weeks) | **Core** · *Skill* |
| B5 | "The general market averages keep making new lows" | New three-month lows of the Nifty 500 during the second base | ≥ **2** | **Core** · *Skill*: 2 lows, 3 months |
| B6 | "When bearish phase … is over this stock is first to emerge to new highs" | At the breakout: the stock closes at a 52-week high while the Nifty 500 is still ≥ 5% under its own | both | Strengthener · *Skill*: 5% |
| P2 | breakout | Breakout volume | ≥ +40% | **Core** |

### 6.7 Ascending base — `patterns/ascending_base.py`

**How it is found:**
- **Swings:** a move of 8% or more either way makes a swing high or low.
- **Three pullbacks in a row,** each of 8%–25%, with rising lows and each high near or above the last.
- **The low of a pullback still under way** counts as provisional, so the base reads the same the day before its breakout.
- **Pivot:** the highest of the three highs.
- **Breakout:** the first close above it.

| # | Document says | Measured as | Passes when | Type |
|---|---|---|---|---|
| A1 | "Three 10%–20% pullbacks" | Each pullback, high to low | each **10–20%** | **Core** · Document |
| A2 | "each low in price during the sell off being higher than the preceding one" | The three lows | strictly rising | **Core** · Document |
| A3 | "Each pull back occurs due to the general market declining at the time" | The Nifty 500's change over each pullback | each down ≥ **2%** | **Core** · *Skill*: 2% |
| A4 | "Occurs midway along a move up after stock has run up off an earlier base" | Another base's breakout in the 6 months before (G2 covers the run-up) | yes | Strengthener |
| A5 | "Boeing … 13 week … Redman … 11 week" | First high to breakout | 9–18 weeks | Strengthener · *Skill* |
| A6 | "Buy point … as soon as the stock makes new high after the third … pullback" | Breakout volume on that day | ≥ +40% | **Core** |

---

## 7. Qualifying, and one base that meets two patterns

```
qualifies  =  stage is "breakout" or "forming"
              AND no core rule FAILS   (a core rule that cannot be judged yet — n/a — does not count against it)
```

A pattern still **forming** can qualify "so far". Its breakout volume is n/a until the breakout, and its pivot is the price to watch.

**One consolidation can meet two patterns' rules.** The commonest case is a second base on top of a base that is also flat. It is then listed **once**, as the more specific pattern, in the order base on top of base → high tight flag → ascending base → flat base. Its status adds "the same base also meets the … rules". A cup and a saucer cannot overlap: the base's length decides which it is.

**Bases of one kind, one inside another, can break out on the same day.** Two double bottoms, say, a wider and a narrower, both under the same pivot. That is one breakout, and it is listed **once**: the base that passes the most core rules before the breakout (the breakout rules take no part), then the later one to start, since its pivot is the line the price crossed. Bases forming today under the same pivot are merged the same way. The status names the other base's start ("another base of the same kind, from …, broke out the same day").

---

## 8. Stages

| Stage | Meaning |
|---|---|
| **Breakout** | A close above the pivot. The status gives the date, the breakout volume vs normal, and the last close vs the pivot. |
| **Forming** | No breakout yet, and the pattern is intact on the last day. The status gives how long it has been forming and how far the pivot is above the last close. |
| Failed / stalled / no handle / too early | Found, but not a pattern that can qualify. These are counted in the pattern totals but not shown as findings. |

---

## 9. Which pattern leads a company's page and chart

1. A qualifying pattern still forming.
2. A qualifying breakout (most recent first).
3. Any pattern forming now.
4. Any other breakout.

The others are listed under "Other patterns found in the year". A company with no pattern gets the general rules as they stand today.

---

## 10. The outputs and the chart

| Output | Contents |
|---|---|
| `CHART_PATTERN_REPORT.md` | **The general market**: each index's year, its fall, its phase, its new lows, its turnover · **the patterns at a glance**: found, qualifying, breakouts, forming, near misses per pattern · **1** qualifying breakouts of the last month · **2** qualifying patterns forming now (pivot and distance) · **3** earlier qualifying breakouts and what followed · **4** near misses by pattern (one core rule failed, named, with its measurement) · **5** why each pattern fails, rule by rule · **6** how each rule is read · **7** every company |
| `companies/<SYMBOL>.md` | The chart; the market around the stock (its segment index); where it stands; the pattern's points; every rule with the document's words, the measurement and the result; the other patterns found |
| `charts/<SYMBOL>.png` | Three panels. **Price:** weekly bars, 10- and 30-week averages, the base shaded blue, the handle / flag / second base orange, a pole violet, key points marked, pivot line, breakout. **Volume:** weekly NSE + BSE with its 10-week average, the breakout week outlined. **Market:** Nifty 50, Midcap 150 and Smallcap 250 rebased to 100, and the stock's strength against the Nifty 500 (dashed). The weeks in which the Nifty 500 was in a correction are shaded red in every panel. |
| `_patterns.csv` | Every pattern found, every rule's result |

---

## 11. A worked example — Pearl Global Industries, base on top of a base (qualifies)

| Step | Value |
|---|---|
| First base | A double bottom broke out on 23 Sep 2026 over ₹1,247.50 |
| Advance | Topped at ₹1,355.00 on 25 Sep 2026: **+8.6%**, short of the normal 20–30% |
| Second base | Low ₹1,163.20 on 28 Oct 2026: **6.8%** under the first pivot; **36 sessions** long |
| The market meanwhile | The Nifty 500 made **6** new three-month lows during the second base (the last on 23 Oct 2026) |
| Breakout | 18 Nov 2026 over the pivot ₹1,413.30 on volume **+255%** vs normal (a major breakout); closed at a 52-week high |
| Now | ₹1,545.00, +9.3% from the pivot |

| Rule | Result |
|---|---|
| G1 clear uptrend into the first base · G2 +115.6% into it | pass · pass (core) |
| G3 tight weeks (0 of 6) | fail (strengthener) |
| G4 dry-up at the low (40% of normal) · G5 accumulation (1 heavy up week, 0 down) | pass · pass |
| B2 advance < 20% · B3 on top (≤ 10% under) · B4 ≥ 4 weeks · B5 market new lows ≥ 2 | pass · pass · pass · pass (core) |
| B6 first to emerge (the Nifty 500 was only 1.9% under its high, not 5%) | fail (strengthener) |
| Breakout volume +255% · charges up (upper half of the day) | pass (core) · pass |

All core rules pass, so the pattern **qualifies**.

---

## 12. How the skill is checked

**Tests** (`scripts/test_skill.py`, 34, offline). For each pattern, a synthetic price path built to the document's description qualifies, and a variant that breaks its defining rule fails:

| Pattern | Path that qualifies | Variant that fails |
|---|---|---|
| Cup with handle | the textbook cup with handle | narrow V; 50% cut; too deep for the market; handle in the lower half; upward wedge; weak volume; deep handle; no handle; no uptrend; base under an earlier top; too little history |
| Saucer with handle | a long shallow base, read as a saucer and not also as a cup | a deep one |
| Double bottom | a matching W, pivot at the middle | a second bottom far above the first |
| Flat base | six weeks sideways within 15% | too deep; too short |
| High tight flag | doubling in six weeks, then a quiet shallow flag | a loud flag; a pole under 100% |
| Ascending base | three higher-low pullbacks in a falling market | the same in a rising market |
| Base on top of base | a second base while the market makes new lows | without the new lows |

The tests also cover:
- the market's phase, new lows and segments (with ranks beyond 750);
- bases of one kind breaking out together, listed once;
- no lookahead;
- the data: weekly bars, the split adjustment, corporate actions.

**Evaluation** (`scripts/evaluate.py` → `CHART_PATTERN_EVAL.md`), last run:

| Check | Result |
|---|---|
| E1 every trading day for every company | 1,253 companies, 600 days; six weekly-auction stocks, reviewed |
| E2 NSE vs BSE closes | 99.26% within 1% (the gaps are almost all in thinly traded stocks under surveillance) |
| E3 corporate actions borne out by the price | 181 of 182 applied; no unexplained large move |
| E4 adjusted prices vs an independent source (Yahoo) | 1,238 of 1,239 within 1%; the one (GENESYS) reviewed: Yahoo's own file is stitched from two fetches |
| E5 no lookahead, every pattern | 5,505 of 5,505 breakouts found forming the day before with the same start and pivot |
| E6 what breakouts did afterwards, by pattern | descriptive |

---

## 13. The skill's own numbers — to tune in `config.py`

| Setting | Value | Rule |
|---|---|---|
| `PEAK_NEAR_HIGH`, `PRIOR_MA_WEEKS`, `PRIOR_MA_RISE_WEEKS` | 10%, 30, 10 | G1 |
| `PRIOR_LOOKBACK`, `PRIOR_LOOKBACK_MIN` | 252, 63 sessions | G1, G2 |
| `TIGHT_REL`, `TIGHT_MIN_WEEKS`, `TIGHT_LAST_WEEKS` | 60%, 2, 6 | G3 |
| `DRYUP_RATIO` | 75% | G4, H3, T5 |
| `ACCUM_VOL` | 1.5× | G5 |
| `ROUND_LOWER_PART`, `ROUND_MIN_SHARE`, `ROUND_MIN_WEEKS` | ⅓, 40%, 3 | C4, S3 |
| `BASE_MONTHS_TOLERANCE` | ¼ month | C5, W5 |
| `SHAKEOUT_UNDERCUT` | 0.5% | H2 |
| `HANDLE_MAX_DROP_BIG`, `BIG_CUP_DEPTH` | 15%, 33% | H7 |
| `NORMAL_VOL_SESSIONS` | 50 | breakout volume, H3 |
| `SAUCER_MAX_DEPTH`, `SAUCER_MAX_MONTHS` | 25%, 15 months | S1, S2 |
| `W_UNDERCUT_MAX`, `W_MATCH_ABOVE` | 4%, 1% | W2 |
| `W_MIDDLE_BELOW_PEAK` | 15% | W6 |
| `W_MIN_LEG_SESSIONS`, `W_RIGHT_NEAR_MIDDLE` | 10 sessions, 5% | W detection |
| `FLAT_PRIOR_SESSIONS` | 130 sessions | F5 |
| `HTF_TIGHT_CLOSES` | 10% | T6 |
| `BOB_ON_TOP`, `BOB_MIN_SESSIONS`, `BOB_MARKET_LOWS`, `BOB_LEADER_GAP` | 10%, 20 sessions, 2 lows, 5% | B3–B6 |
| `ASC_ZIGZAG`, `ASC_MARKET_DOWN`, `ASC_WEEKS` | 8%, 2%, 9–18 weeks | A1 detection, A3, A5 |
| market phase (`market.py`) | 150-session average, 25-session slope; new low = lowest close of 63 sessions | market rules |
| detection (`config.py`) | left peak ±15 sessions; 10% smallest cup; right side within 12%; 3% past the peak = no handle; cups up to 260 sessions; handles up to 60 | finding the shapes |

---

## 14. Limits

- **History:** data starts on 8 July 2024. A base early in that history has less than a year before it for G1 and G2, which then use what there is (three months at least) or show n/a.
- **The market's own words:** "bull market", "general market declining", "keep making new lows" and "first to emerge" are the skill's readings, stated in section 4. They follow the Nifty 500; the other indices are shown, not scored.
- **The 2.5× market rule** (cup, saucer, double bottom) is strict in calm markets, as the document writes it.
- **Breakout volume:** +40% is the document's cup number, applied to every pattern.
- **Overlaps:** detection is permissive, so a stock can show several patterns in a year, and the same price action can meet two patterns' rules (section 7). The report counts each pattern separately.
- **Dividends** are not adjusted.
- **What followed (E6)** covers one year of one market. It describes; it does not prove.
