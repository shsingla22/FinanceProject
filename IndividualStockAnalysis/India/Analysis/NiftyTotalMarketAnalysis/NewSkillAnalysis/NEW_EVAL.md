# NewSkill — evaluation of the last scan

Scan of 2026-12-15. Each check goes back to the files by a route other than the scan's own.

| Check | What | Result | |
|---|---|---|---|
| N1 | every company is rated and has a page | 1,254 rated, 1,254 pages | pass |
| N2 | each rating is the stated arithmetic, done again from its parts | 1,254 ratings, 0 faults | pass |
| N3 | launches counted again from the filings file | 1,135 launches | pass |
| N4 | every sentence kept is in its document | 48,617 sentences in 8,818 documents, 0 missing | pass |
| N5 | each document's counts equal its sentences kept; the averages are theirs | 21,245 documents | pass |
| N6 | every move of a top seat is in its headline or letter; each new chief rests on one | 3,140 moves, 0 not found; 214 new chiefs | pass |
| N7 | listing dates are the price store's; first days of trading are its prices' | 1,254 companies; 14 counted from an earlier first day of prices, 55 older than the price history | pass |
| N8 | chart facts are the ChartPattern scan's; each state holds by its definition | 1,254 companies, 0 faults | pass |
| N9 | the scans leaned on are of the same day | charts 2026-12-15, earnings 2026-12-15, filings to 2026-12-16 | pass |

## N10 — against the ManagementChange skill (information)

That skill lists 157 changes of chief executive with a named successor (the Nifty Total Market only, mostly the last year, each verified against its filing). Of them this skill finds 81 as a new chief executive, 23 as an appointment with nobody seen leaving (counted half), 26 with a different person in the seat (a later or an earlier change), and misses 27.

## N11 — how often the patterns are right (information)

A random draw of the sentences kept, read and labelled by hand (`evals/labels.csv`): right when the sentence says what the topic means.

| Topic | Labelled | Still kept by the patterns | Of those, right | Share right |
|---|---:|---:|---:|---:|
| product | 30 | 29 | 22 | 76% |
| price | 30 | 30 | 22 | 73% |
| shortage | 30 | 30 | 21 | 70% |
| share | 20 | 20 | 16 | 80% |
| technology | 20 | 20 | 14 | 70% |

A sentence is *right* when it speaks of the company's own new product (not a customer's, a competitor's, a store or a project); of selling prices or realisations going up (not costs); of what the company sells being scarce (not what it buys); of the share of sales new products make; of a new or disruptive technology. Roughly one sentence in four is not what the pattern means, so a score that rests on a few sentences should be read with the sentences.

**All hard checks pass.**
