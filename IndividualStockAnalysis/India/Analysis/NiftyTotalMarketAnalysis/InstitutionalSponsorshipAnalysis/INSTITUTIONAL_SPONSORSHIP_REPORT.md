# Institutional sponsorship — the companies run

Judged on 15 Dec 2026: 10 companies (the NewSkill's 10 best rated). Institutional ownership ranked against 1,235 companies with a shareholding pattern on file; names read by claude-opus-5-5.

| Company | Rating | Institutions | 12 months | Latest quarter | Growth investors | New/raised funds | Large-lot days | Over-owned |
| --- | ---: | ---: | --- | ---: | --- | --- | ---: | --- |
| [Allied Blenders and Distillers Ltd.](companies/ABDL.md) | B+ 68 | 11.0% | rising (+3.52%) | +32.9% | — | 2 | 1 | — |
| [ROSSELL TECHSYS LIMITED](companies/ROSSTECH.md) | B+ 66 | 6.8% | rising (+2.89%) | +176.6% | — | 1 | 0 | — |
| [MADHYA BHARAT AGRO P. LTD](companies/MBAPL.md) | B 59 | 1.1% | rising (+0.66%) | +69.4% | — | 0 | 0 | — |
| [SANATHAN TEXTILES LIMITED](companies/SANATHAN.md) | C 49 | 14.9% | rising (+1.77%) | +5.0% | — | 2 | 6 | — |
| [Acutaas Chemicals Ltd.](companies/ACUTAAS.md) | C 42 | 42.0% | rising (+2.58%) | +2.1% | Vanaja Sundar Iyer (held) | 0 | 0 | crowded |
| [LG Electronics India Ltd.](companies/LGEINDIA.md) | C 41 | 11.4% | rising (+1.24%) | +3.9% | — | 2 | 3 | — |
| [Metropolis Healthcare Ltd.](companies/METROPOLIS.md) | D 29 | 47.2% | up (+1.54%) | +2.3% | — | 3 | 10 | over-owned |
| [Sona BLW Precision Forgings Ltd.](companies/SONACOMS.md) | D 27 | 65.1% | rising (+1.50%) | +0.1% | — | 5 | 0 | over-owned |
| [INOX India Ltd.](companies/INOXINDIA.md) | E 23 | 14.1% | flat (+0.24%) | -3.0% | — | 2 | 2 | — |
| [Eternal Ltd.](companies/ETERNAL.md) | E 10 | 69.2% | flat (+0.07%) | +1.2% | — | 4 | 1 | over-owned |

## The document's assertion on large purchases, checked

"In the daily volume and price information try to find more than 1000 to 10,000 or more stock purchases, they are mostly big growth investors or funds. Try to verify this assertion before implementing."

The daily data gives each day's volume and number of trades, so the average size of a trade. Over the year, the companies run had **23 days** whose average trade was 3× its usual size on 1.5× the usual volume. 2 of them had a bulk or block deal naming the buyer or seller; on **0** of those a fund or a growth investor was in the deal, and on 1 only trading firms were.

**The assertion does not hold on this sample** (0% of the large-lot days with a deal had a fund or a growth investor): large trades alone are not taken as institutional buying, and the score counts only the buying that the deals name.

**On the wider sample** (120 companies drawn at random, [ASSERTION_CHECK.md](ASSERTION_CHECK.md)): 198 large-lot days, 44 with a named deal, a fund or growth investor in 13 of them (30%) — the assertion **does not hold** there.

Either way the score counts only the buying the deals name; the large-lot days are shown on each page for what they are.

A fixed count of 1,000–10,000 shares is not used: a trade of 1,000 shares is ₹10 lakh at ₹1,000 a share and ₹1 lakh at ₹100, so a large trade is measured against the stock's own usual trade.

## Method

Section 17 of the document, *Institutional Sponsorship*. Each rule and number is in `Skills/TechnicalSkills/InstitutionalSponsorship/scripts/config.py`; how it works is in `HOW_THE_SKILL_WORKS.md`.

- **Twelve months of institutional ownership** (25%)
- **The latest quarter's increase** (25%)
- **The growth investors** (25%)
- **Big buyers in the daily data** (15%)
- **New positions** (10%)
- −20 when over-owned (institutions above 90% of companies, or half the shares), −10 when crowded (above 80%).
