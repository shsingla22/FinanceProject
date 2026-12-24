# How the SupplyDemand skill works

Section 15 of the document, *Supply and demand — big volume demand at key points*, and how each of its points is
measured. Every number is in `scripts/config.py`, marked DOCUMENT (its words) or SKILL (this skill's reading).

## The data

| What | Where | Collected by |
|---|---|---|
| Daily prices and volume (adjusted for splits and bonuses) | `PriceVolume/NiftyTotalMarket/{SYMBOL}.csv` | `PriceVolume/fetch_price_volume.py` |
| Quarterly shareholding patterns: every category's shares, and the named holders over 1% | `ShareholdingPattern/NSE/` (`_categories.csv.gz`, `_holders.csv.gz`, the XBRL filings in `xbrl/`) | `ShareholdingPattern/fetch_shareholding_nse.py` |
| Splits and bonus issues | `PriceVolume/NiftyTotalMarket/_corporate_actions.csv` | the price collector |
| Buyback filings and their text | `ExchangeFilings/Universe/` | `ExchangeFilings/fetch_filings.py` |
| Breakouts; earnings growth; what the company does; management changes | the ChartPattern, EarningsGrowth, NewSkill and ManagementChange skills' latest files | those skills |

Share counts in earlier quarters are brought to the latest quarter's shares when a split or bonus fell between them
(`common/stocks.py: split_factors`), so a 5-for-1 split is not read as five times the buying.

## The daily volume — the document's "best way"

- **Each session against the 3-month average.** The last 15 sessions are set out: close, move, volume, and the volume
  against the average of the 63 sessions before it.
- **Up days against down days.** Over the last 50 sessions, the total volume of days up 0.5% or more against that of
  days down 0.5% or more. 1.5× or more scores 100; 1.0× scores 50; under 0.7× scores 0. *"When stock rise in price you
  must see volume rising."*
- **Volume on up days**, against the average before each: 1.3× or more scores 100.
- **The latest pullback.** The latest fall of 3% or more from a closing high, over 3 or more sessions, within the last
  40: its average volume against the 3-month average before it began. Under 0.7× scores 100 (*"the volume should dry
  up indicating no more selling"*); 1.3× or more scores 0.
- **The breakout.** When the ChartPattern skill's main pattern broke out within the last 8 weeks: that day's volume
  against normal. 1.5× scores 100, 1.4× scores 80, 1.0× scores 0 (*"the trading volume should jump 40% or 50% above
  normal"*).

The volume part is the mean of the scores that could be judged (a pullback or a breakout may not exist).

## The supply of stock

*"Hard to move a stock up which has 5 billion shares … The smaller number of outstanding shares will be a better
performer all other factors equal."* Shares outstanding are ranked among every company with a shareholding pattern on
file: the share of companies with more shares is the score. The page also says the other half: *"the smaller ones can
come down as fast."* The floating supply (the public's shares) and its value are shown.

## Management's stake, and whether it is entrepreneurial

*"Companies where the management owns a large percentage of stock are better."* The promoter group's stake plus the
directors' and key managers' (outside the promoter group) is scored on a line: 10% → 25, 25% → 55, 50% → 90, 65% → 100;
a fall of the promoters' stake by 2 points or more over four quarters takes 10 off.

*"Pick entrepreneurial managements rather than caretakers."* This needs judgement, so the **reading model (Opus 5.5)**
is asked (`scripts/judge.py`). It is given labelled sources — **S** the shareholding pattern (the categories and the
named promoter-group holders), **M** the management changes the ManagementChange skill found, **B** what the company does
as the NewSkill reading describes it, **T** the opening of the latest call (where management introduce themselves) — and
picks one kind: founder-led (100), promoter family runs it (85), a professional chief with a stake (65), promoter-owned
but run by a hired chief (55), a professional caretaker (25), a foreign parent's subsidiary (30), a public-sector company
(15). It must quote its sources; **a quote is kept only if it is found in the source it names** (`common/verify.py`:
word for word once case and punctuation are set aside, or 85% of its five-word runs). An answer with no quote found is
not used: the shareholding alone then decides (promoters of 25% or more with individuals among them → family-led;
otherwise a caretaker), and the page says so.

## Splits and buybacks

*"2-1 or 3-2 splits are better as compared to 5-1 or 10-1 splits. Unwise … to declare a stock split at the end of the
bull market."* Splits and bonus issues of the last two years: 10 off when one multiplies the shares 4× or more, 10 off
when the price had doubled in the year before it.

*"Look for companies doing buybacks. 10% buyback is considered big and good … The companies should be growth companies."*
The filings of two years whose subject or headline speaks of a buyback are given to the model with the opening of each
letter; it lists each buyback (shares, share of equity, amount, price, method, status), naming the filing and quoting it.
A buyback whose filing was not given or whose quote is not found is dropped. A growth company (EPS up 15% a year over
three years, or 20% in the latest year): +10 for a buyback of 10% or more, +6 for a smaller one; +2 for a buyback at a
company that is not growing.

## The rating

40% volume, 20% stake, 20% management, 20% supply — over the parts that could be judged — plus the buyback, less the
splits; 0 to 100.

## The checks

`scripts/evaluate.py`: S1 every company has a page; S2 each rating redone from its parts; S3 every quote the model gave
found again in sources rebuilt from the files; S4 shares and stakes read again from the shareholding file; S5 the last
session's volume ratio redone from the price file. `scripts/test_skill.py`: each rule on made-up data, and the model's
answers held to their sources (quotes not found are dropped; an answer with none falls back).
