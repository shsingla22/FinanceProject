---
name: leaders
description: Judge a NiftyTotalMarket company by section 16 of the document, "Leader stocks — buy the leader stocks of the industry". Ranks every company of the universe on 52-week relative price strength (RS 1–99), checks the RS line against the Nifty 500 for a 7-month slide or a sharp 4-month fall, places the company in its industry group on the document's measures (quarterly and annual EPS growth, return on equity, margin, sales growth, price action), and has a reading model (Opus 5.5) judge from the group's figures and what each company does whether it is the leader of its field or a sympathy stock. Adds a sound base (ChartPattern skill), its fall in the market's last correction against the market's (1.5–2.5× is normal for growth stocks, 3.5× a warning), how soon it came back to its highs, its strength on weak market days, and a check that it is not at the bottom. Use when asked whether a stock is a leader or a laggard, its relative strength, its place in its industry, or for the "L" of a growth-stock screen.
---

# Leaders

*How each part works, the tests and the checks: [HOW_THE_SKILL_WORKS.md](HOW_THE_SKILL_WORKS.md).*

The document: **"Buy among the best 2 or 3 stocks among the group … Don't buy stocks with relative strength in the 40s,
50s or 60s … Pick 80s and 90s that are in sound and proper base patterns."**

| Part | Weight | What is measured |
|---|---:|---|
| **Relative price strength** | 30% | the 52-week price change ranked among every company (RS 1–99): 90+ scores 100, 87 scores 90, 80 scores 70, 70 scores 30, 60 or less 0 |
| **Among the best 2–3 of its group** | 25% | half its place in its industry group on the document's measures (1st 100, 2nd 90, 3rd 80), half the **reading model's verdict**: the leader of its field (100), one of the best two or three (85), a follower in the leader's space — a sympathy stock (30), a laggard (0) |
| **A sound base** | 15% | the ChartPattern skill: a breakout from a base passing every core rule (100), such a base forming (90), above an older breakout (60) … |
| **In the last correction** | 20% | its fall in the Nifty 500's last fall of 8%+ against the market's (1.5× or less 100, 2.5× 80, 3.5× 0 — a warning), and the weeks after the market's low until it was back within 5% of its high (4 weeks 100, 13 weeks 70) |
| **Strength on weak days** | 10% | the share of the last 3 months' days of the Nifty 500 down 1%+ on which it closed higher |
| RS line, the bottom | −15, −15, −20 | the RS line lower than 7 months ago and down in 5+ of them; down 20%+ in 4 months; within 10% of the 52-week low and 25%+ under the high |

## Run it

```
python3 scripts/scan.py --new-top 10          # the NewSkill's ten best rated
python3 scripts/scan.py --only SONACOMS
python3 scripts/evaluate.py
python3 -m pytest -q scripts/test_skill.py
```

## Output

`Analysis/NiftyTotalMarketAnalysis/LeadersAnalysis/`: `companies/{SYMBOL}.md`, `LEADERS_REPORT.md`, `LEADERS_EVAL.md`,
`_rs.csv` (every company's RS), `_leaders.csv`, `leaders_latest.json.gz`, `judgements/`.
