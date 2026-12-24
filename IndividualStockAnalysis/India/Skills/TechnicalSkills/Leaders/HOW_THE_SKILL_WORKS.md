# How the Leaders skill works

Section 16 of the document, *Leader stocks — buy the leader stocks of the industry*. Every number is in
`scripts/config.py`, marked DOCUMENT or SKILL.

## Relative price strength

*"The price performance of a stock relative to the market for the past 52 weeks … find out how many percentage of
stocks has the stock outperformed."* Every company of the universe's 52-week change (250 sessions; a company with 120 to
250 sessions of history on what it has, said on its page) is ranked: the RS rating is the share of the universe below it,
as 1–99 (`_rs.csv` keeps them all). Scored on a line: 60 → 0, 70 → 30, 80 → 70, 87 → 90, 90 → 100 — *"the RS rating of
best performing stocks before the major runup was 87 … the real big money is made in stocks with relative price strength
of 90 or more."*

*"If it is sinking for 7 months. Or there is an abnormally sharp decline for 4 months or more, the stock's price behavior
is highly questionable."* The RS line is the close over the Nifty 500. Sinking: lower than 147 sessions ago and down in 5
or more of the 7 months (−15). Sharp: down 20% or more over the last 84 sessions (−15).

## The best two or three of the group

*"By strongest it doesn't mean the best brand it means: best quarterly and annual earnings growth, highest return on
equity, widest profit margin, strongest sales growth, most dynamic stock price action."* The group is the company's
industry as the EarningsGrowth scan files it (its broader industry when the industry has fewer than 4 companies). Each
member is ranked on each of the six measures among the members that have it; its place is by the mean of its ranks. 1st
scores 100, 2nd 90, 3rd 80; then 60 in the first quarter, 30 at the middle, 10 at the end.

The exchange's industry label is coarse — a gear maker and a lubricant maker can share one — and *"avoid sympathy stocks"*
needs judgement, so the **reading model (Opus 5.5)** is given the group's table (up to 12 members and the company) and,
for each, a line on what it does from the NewSkill reading (`scripts/judge.py`). It names the members truly in the same
field, the leader among them, and a verdict: leader (100), co-leader (85), follower — in the leader's space without the
same gains (30), laggard (0), with its reasons from the table. A symbol it names that was not in the table is dropped; an
answer naming no leader from the table is not used, and the place alone counts. The part is half the place, half the
verdict.

## A sound base

*"Make sure that it is coming out of a sound base or price consolidation."* The ChartPattern skill's state, as the
NewSkill records it: a recent breakout from a base passing every core rule 100, such a base forming 90, above an older
breakout at a new high 60, a breakout from a flawed base 40, a flawed base forming 30, a new high with no base 20.

## The last correction

*"The more desirable growth stocks usually correct 1.5 to 2.5 times the general market averages … The other one declining
3.5 or more times is a flashing warning signal … the first stocks that bounce back to the highs are the market leaders …
The best usually come out in the first 3-4 weeks."* The correction is the Nifty 500's deepest fall of the year as the
ChartPattern scan dates it (8% or more to count). The stock's deepest fall within those dates, over the market's: 1.5× or
less scores 100, 2.5× 80, 3.5× 0 (a warning). The weeks from the market's low until the stock closed within 5% of its
high in the correction: 4 weeks 100, 13 weeks 70, 26 weeks 30; never, 0. The part is the mean of the two. A company not
trading through the whole correction is not judged on it.

## Weak days; not at the bottom

*"The stocks that soar on a weak day, weak week or weak month of a general market should be paid attention to."* The
share of the last 63 sessions' days of the Nifty 500 down 1% or more on which the stock closed higher: half or more
scores 100. Weak weeks are shown.

*"Don't buy a stock that has fallen and is at bottom."* Within 10% of its 52-week low and 25% or more under its high:
−20.

## The checks

`scripts/evaluate.py`: L1 pages; L2 ratings redone; L3 each RS rating counted again from `_rs.csv`; L4 group places redone
from the EarningsGrowth file and the model's leader and peers members of the table it was given; L5 the correction is the
ChartPattern scan's. `scripts/test_skill.py`: each rule on made-up prices and groups; the verdict held to the table.
