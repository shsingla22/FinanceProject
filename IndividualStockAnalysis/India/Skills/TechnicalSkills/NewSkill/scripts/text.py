"""
text.py — reading a document for what is new: its sentences, and which of them speak of a new product, of what a
new product adds to sales, of a supply shortage, of a rise in selling prices, or of a new technology.

Everything here is a pattern over words. A sentence is counted when it matches; it is not understood. The patterns
are kept narrow so that what is counted is mostly what is meant, and every counted sentence is kept, with its
document and date, so that it can be read (the company pages print them).

    sentences(text)   the document's sentences, lines joined, page furniture dropped
    topics(sentence)  the topics the sentence speaks of (a tuple of names from TOPICS; empty for most sentences)
    percent(sentence) the first percentage the sentence states, or None
"""
from __future__ import annotations

import re

PRODUCT, SHARE, SHORTAGE, PRICE, TECHNOLOGY = "product", "share", "shortage", "price", "technology"
TOPICS = (PRODUCT, SHARE, SHORTAGE, PRICE, TECHNOLOGY)
I = re.I

MIN_CHARS, MAX_CHARS = 40, 700          # shorter is a heading or a fragment; longer is a table run together

# ---------------------------------------------------------------- a new product
# What is offered for sale: a product, a model, a brand, a molecule, a platform … Not a store, a plant, a project, a
# customer or an order — those are more of the same business; and not an insurer's "new business" (its year's sales).
_THING = (r"(?:products?|offerings?|models?|variants?|brands?|molecules?|platforms?|skus?|categor(?:y|ies)|"
          r"verticals?|business (?:lines?|verticals?|segments?|divisions?)|lines? of business|divisions?|drugs?|"
          r"formulations?|chemistr(?:y|ies)|devices?|"
          r"product (?:lines?|ranges?|categor(?:y|ies)|segments?|portfolios?|famil(?:y|ies)))")
_NEW_THING = re.compile(
    r"\b(?:new|newly|recently)[- ](?:launched |introduced |developed |commerciali[sz]ed |added )?" + _THING + r"\b"
    r"|\bnew (?:product )?(?:launch(?:es)?|introductions?)\b", I)
_LAUNCH = re.compile(r"(?<![-\w])(?:launch(?:ed|ing|es)?|introduc(?:ed|ing|es|tion of)|unveil(?:ed|ing|s)?|"
                     r"roll(?:ed|ing|s)? out|commerciali[sz](?:ed|ing|ation of))\b", I)
_LAUNCHED_THING = re.compile(_LAUNCH.pattern + r"[^.;]{0,60}?\b" + _THING + r"\b", I)
_NOT_NEW = re.compile(r"\bno (?:new|major|significant|such)\b|\bnot (?:any|a) new\b|\b(?:do not|don[’']?t|does not|doesn[’']?t|did not|didn[’']?t|have not|haven[’']?t) "
                      r"(?:have |see |plan |expect |launch(?:ed)? |introduc(?:e|ed) )?(?:any |a |many )?new\b|\b(?:not|never|nothing) (?:yet )?(?:launch|introduc|new)"
                      r"|\byet to (?:launch|introduc|commerciali)|\bdelay(?:ed|s)? (?:in|of) (?:the )?launch"
                      r"|\bnew business (?:premium|margin|value|profit|strain)|\bvalue of new business\b", I)
_PLANNED = re.compile(r"\b(?:will|would|shall|plan(?:s|ned|ning)? to|going to|expect(?:s|ed|ing)? to|intend(?:s|ed)? to|"
                      r"propose(?:s|d)? to|look(?:ing)? to|about to|pipeline|upcoming|in the coming|next (?:year|quarter))\b", I)

# ---------------------------------------------------------------- what the new product adds to sales
_PERCENT = re.compile(r"(\d{1,3}(?:\.\d+)?)\s?(?:%|per ?cent\b|percent\b)", I)
_PCT = r"\d{1,3}(?:\.\d+)?\s?(?:%|per ?cent\b|percent\b)"
_SALES = re.compile(                       # "24% of sales", "contributed 12%", "share of revenue … 18%"
    _PCT + r" (?:of|to) (?:our |the |total |overall |consolidated |company'?s? )?(?:revenues?|sales|turnover|top[- ]?line)\b"
    r"|\b(?:contribut(?:e|es|ed|ing)|account(?:s|ed|ing)? for|constitut(?:e|es|ed|ing)) (?:\w+ ){0,5}?" + _PCT +
    r"|\b(?:share|contribution) (?:of|from|in) [^.;]{0,60}?" + _PCT, I)

# ---------------------------------------------------------------- new industry conditions
_SHORTAGE = re.compile(
    # what the company sells is scarce: said of the market, not of something the company buys
    r"\b(?:short supply|scarcity|supply (?:crunch|tightness|deficit|squeeze)|tight(?:ness in)? supply|"
    r"supply (?:is|was|remains?|has been|continues to be) (?:very |quite |still )?(?:tight|constrained|short)|"
    r"supply[- ]constrained|(?:shortages?|supply constraints?) in (?:the |global |domestic |international )?(?:markets?|industry|country|world)|"
    r"(?:industry|market|global|domestic|nationwide|worldwide|acute|severe)[- ](?:wide )?(?:supply )?shortages?|"
    r"demand[- ]supply (?:gap|mismatch|imbalance)|supply[- ]demand (?:gap|mismatch|imbalance)|"
    r"demand (?:is |has been |was |continues to )?(?:exceed(?:s|ed|ing)?|outstrip(?:s|ped|ping)?|outpac(?:es?|ed|ing)|"
    r"far ahead of|more than|higher than|in excess of) (?:the )?supply|under-?supplied|"
    r"(?:fully|completely|entirely|already|nearly|almost|100%) sold[- ]out|sold[- ]out (?:for|till|until|through|position|days|dates|nights)\b|"
    r"capacity (?:is |was |remains |has been )?(?:fully |completely )?(?:sold out|booked))\b", I)
_NOT_SHORTAGE = re.compile(
    r"\b(?:no|not|n[o']t|never|without|avoid\w*|prevent\w*|minimi[sz]\w*) (?:\w+ ){0,3}?(?:shortages?|scarcity|supply constraints?|short supply)"
    r"|\b(?:shortages?|constraints?|tightness) (?:has |have |is |are )?(?:getting |been |now )?(?:eas|reduc|resolv|normali[sz]|behind|over\b|gone)"
    # … and not a shortage of what the company buys or hires
    r"|\b(?:raw[- ]materials?|inputs?|feed ?stocks?|components?|parts|packaging|labou?r|manpower|workers?|workforce|drivers?|talent|staff|"
    r"employees|clinicians?|doctors|nurses|pilots|rigs?|containers?|chips?|chipsets?|semiconductors?|clinker|fuel|"
    r"procurement|vials?|wagons?|rakes?|trucks?|vessels?|suppliers?|supply chain|working capital|funds?|liquidity|cash|rain(?:fall)?|"
    r"water)\b", I)
# costs going up are not the company's prices going up
_INPUT = re.compile(r"\b(?:raw[- ]materials?|inputs?|rm|commodit(?:y|ies)|fuel|diesel|petrol|crude|coal|gas|freight|energy|power|"
                    r"packaging|procurement|costs?|wage|salary|interest|borrowing|rental|lease)s?[- ](?:price|prices|pricing|rate|rates|"
                    r"cost|costs)(?: (?:hikes?|increases?|rises?|inflation))?\b", I)
_PRICE_UP = re.compile(
    r"\bprice (?:hikes?|increases?|rises?)\b"
    r"|\b(?:took|taken|take|taking|implemented|effected|announced) (?:a |an |another |some |further |our )?(?:\w+ ){0,2}?"
    r"price (?:hikes?|increases?|revisions?)\b"
    r"|\b(?:increased|raised|hiked|increasing|raising) (?:our |the )?(?:selling )?(?:prices|pricing|fares)\b"
    r"|\b(?:prices?|pricing|reali[sz]ations?|asps?|arrs?|arpus?) (?:have |has |had |are |is |were |was )?(?:also |now )?"
    r"(?:gone up|moved up|increased|improved|firmed(?: up)?|firming(?: up)?|hardened|hardening|risen|rising|"
    r"strengthened|inched up|trending up(?:wards?)?)\b"
    r"|\b(?:higher|better|improved|firmer|stronger) (?:price |net |average )?(?:reali[sz]ations?|asps?|arrs?|arpus?)\b"
    r"|\bpricing power\b", I)
_NOT_PRICE_UP = re.compile(r"\b(?:no|not|without|unable to|could ?n[o']t|did ?n[o']t|have ?n[o']t|yet to|difficult to|"
                           r"cannot|can ?n[o']t|lack of|absence of|limited) (?:\w+ ){0,4}?(?:price (?:hikes?|increases?)|"
                           r"pricing power|(?:increase|raise|hike) (?:our |the )?prices|pass(?:ed|ing)? (?:on|through))"
                           r"|\b(?:absorb\w*|reduc\w+|los[te]\w*|weak\w*|erod\w+) (?:\w+ ){0,4}?(?:price (?:hikes?|increases?)|pricing power)"
                           r"|\bif (?:\w+ ){0,5}?price(?:s)? (?:increase|hike|rise)", I)
_TECHNOLOGY = re.compile(
    r"\b(?:revolutionary|disruptive|breakthrough|game[- ]chang(?:ing|er)|path[- ]breaking|first[- ]of[- ]its[- ]kind) "
    r"(?:\w+ ){0,2}?(?:technolog(?:y|ies)|platforms?|products?|solutions?|innovations?)\b"
    r"|\btechnolog(?:y|ical) (?:shifts?|disruptions?|transitions?|leaps?|breakthroughs?)\b"
    r"|\b(?:shift|transition|migration|move) (?:to|towards|into) (?:a |the )?new(?:er)? technolog(?:y|ies)\b"
    r"|\b(?:adoption|advent|emergence|arrival|introduction) of (?:a |the )?new(?:er)? technolog(?:y|ies)\b", I)

_SPACE = re.compile(r"[ \t ]+")
# a sentence ends at . ! or ? — and keeps a bracket or quote that closes after it
_SPLIT = re.compile(r"(?:(?<=[.!?])|(?<=[.!?][\"”’)]))\s+(?=[\"“‘(]*[A-Z0-9])")
_ABBREV = re.compile(r"\b(?:Mr|Mrs|Ms|Dr|Prof|Shri|Smt|Rs|INR|USD|No|Nos|vs|viz|approx|Ltd|Pvt|Inc|Co|i\.e|e\.g|etc|Q[1-4]|"
                     r"FY|H[12]|St|Sr|Jr|cr|mn|bn)\.$", I)


def sentences(text: str) -> list[str]:
    """The document's sentences. Lines of a paragraph are joined; a sentence that is a question, too short or too long
    is dropped (a question is what an analyst asked, not what the company said)."""
    out = []
    for para in re.split(r"\n\s*\n|\f", text or ""):
        para = _SPACE.sub(" ", para.replace("-\n", "").replace("\n", " ")).strip()
        if len(para) < MIN_CHARS:
            continue
        parts, hold = [], ""
        for piece in _SPLIT.split(para):
            piece = hold + piece
            if _ABBREV.search(piece):          # "Rs." or "Mr." ended the piece: the sentence runs on
                hold = piece + " "
                continue
            hold = ""
            parts.append(piece)
        if hold:
            parts.append(hold.strip())
        for s in parts:
            s = s.strip()
            if MIN_CHARS <= len(s) <= MAX_CHARS and not s.endswith("?"):
                out.append(s)
    return out


def percent(sentence: str) -> float | None:
    m = _PERCENT.search(sentence)
    return float(m.group(1)) if m else None


def planned(sentence: str) -> bool:
    """The sentence speaks of what is to come, not of what has been done."""
    return bool(_PLANNED.search(sentence))


def is_product(s: str) -> bool:
    return bool(_NEW_THING.search(s) or _LAUNCHED_THING.search(s)) and not _NOT_NEW.search(s)


_TITLED = re.compile(r"titled?\s*[-:–]?\s*[\"“'‘](.+)", I)
_NOT_A_PRODUCT = re.compile(
    r"\b(?:showrooms?|stores?|outlets?|branch(?:es)?|offices?|campus|plants?|facilit(?:y|ies)|factor(?:y|ies)|campaigns?|websites?|"
    r"portals?|qip|ncds?|debentures?|bonds?|issue|buy-?back|esops?|projects?|towers?|phase|township|hotels?|resorts?|propert(?:y|ies)|"
    r"scheme of|fund ?rais\w*|commercial paper|rights|ipo|offer for sale|open offer|results?|report|csr|initiative|program(?:me)?|"
    r"mission|satellite|flight|routes?|centres?|centers?|hospitals?|clinics?|warehouses?|hubs?|academy|foundation|drive|logo|"
    r"brand (?:positioning|identity|campaign)|packaging|hackathon|edition of|enclave|residenc\w*|apartments?|villas?|plots?|"
    r"sq\.? ?ft|revenue potential|gdv|workspaces?|partnership|collaboration)\b", I)


def launch_title(headline: str) -> bool:
    """A press release or an update whose title tells of a launch of something offered for sale: a launch word, and
    none of the things companies also 'launch' that are not products (a store, a plant, a project, an issue of
    shares, a campaign …)."""
    m = _TITLED.search(headline or "")
    title = m.group(1) if m else re.sub(r"^.*?has informed the exchange (?:regarding|about)\s*", "", headline or "", flags=I)
    if _NOT_NEW.search(title) or _NOT_A_PRODUCT.search(title):
        return False
    return bool(_LAUNCH.search(title) or _NEW_THING.search(title))


def is_shortage(s: str) -> bool:
    return bool(_SHORTAGE.search(s)) and not _NOT_SHORTAGE.search(s)


def is_price_up(s: str) -> bool:
    return bool(_PRICE_UP.search(_INPUT.sub(" ", s))) and not _NOT_PRICE_UP.search(s)


def is_technology(s: str) -> bool:
    return bool(_TECHNOLOGY.search(s))


_MAYBE = re.compile(r"new|launch|introduc|unveil|roll|commerciali|suppl|sold|scarc|shortage|pric|reali[sz]|asp|arr|arpu|"
                    r"technolog|revolution|disrupt|breakthrough|game|path|first", I)


def topics(s: str) -> tuple[str, ...]:
    if not _MAYBE.search(s):               # most sentences have none of the words any pattern needs
        return ()
    out = []
    if is_product(s):
        out.append(PRODUCT)
        if percent(s) is not None and _SALES.search(s):
            out.append(SHARE)
    if is_shortage(s):
        out.append(SHORTAGE)
    if is_price_up(s):
        out.append(PRICE)
    if is_technology(s):
        out.append(TECHNOLOGY)
    return tuple(out)
