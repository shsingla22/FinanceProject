"""
seats.py — who took the top seat and who left it, read from a filing's headline or from the first pages of its letter.

    moves(text)    every statement that a named person was appointed to, or left, the seat of the chief executive
                   (managing director, chief executive officer, chairman & managing director, executive chairman),
                   of the chairman, or of the chief financial officer

A move is {"move": "in" | "out", "seat": "chief" | "chairman" | "cfo", "name", "role", "quote"}.

These are patterns over words, as in text.py. A re-appointment, an extension of a term, a deputy or joint managing
director, and the chief executive of a division or of a subsidiary are not moves of the top seat and are left out.
"""
from __future__ import annotations

import re

I = re.I
CHIEF, CHAIRMAN, CFO = "chief", "chairman", "cfo"

_TITLE = r"(?:Mr|Ms|Mrs|Shri|Smt|Dr|Capt|Prof|CA|Sri|Kum|Col|Lt|Maj|Gen|Cdr|Cmde|Brig|Sh)\b\.?"
_NOT_A_NAME = (r"(?!(?:Managing|Director|Chief|Chairman|Chairperson|Executive|Whole|Wholetime|Group|Global|Joint|Non|Independent|"
               r"Additional|Company|Limited|Ltd|Bank|CEO|CFO|MD|CMD|KMP|Key|Senior|President|Vice|Officer|Head|DIN|Promoter|"
               r"Nominee|Interim|Deputy|Board|The|As|And|Of|Has|Is|Was|Will|With|From|To|On|In|For|By|Who|Currently|Presently)\b)")
_WORD = _NOT_A_NAME + r"(?-i:[A-Z][\w'’]*)\.?"   # a name word starts with a capital, whatever the pattern's flags
# a person's name: a title and one to six name words (initials allowed)
_NAME = r"(?P<name>" + _TITLE + r"(?:\s*" + _TITLE + r")?\s*" + _WORD + r"(?:[ .]+" + _WORD + r"){0,5})"
_DIN = r"(?:\s*[\[(][^)\]]{0,60}[\])])?"            # "(DIN: 01234567)" after a name

_CHIEF = (r"(?:(?:chairman|chairperson)\s*(?:and|&|cum|-)\s*managing\s+director(?:\s*(?:and|&|cum)\s*(?:chief\s+executive\s+officer|ceo))?"
          r"|managing\s+director\s*(?:and|&|cum)\s*(?:group\s+|global\s+)?(?:chief\s+executive\s+officer|ceo)"
          r"|(?:group\s+|global\s+)?(?:chief\s+executive\s+officer|ceo)\s*(?:and|&|cum)\s*(?:managing|whole[- ]?time|executive)\s+director"
          r"|(?:whole[- ]?time|executive)\s+director\s*(?:and|&|cum)\s*(?:group\s+|global\s+)?(?:chief\s+executive\s+officer|ceo)"
          r"|executive\s+(?:chairman|chairperson)|managing\s+director|(?:group\s+|global\s+)?chief\s+executive\s+officer"
          r"|md\s*(?:&|and)\s*ceo|\bcmd\b|\bceo\b)")
_CFO = r"(?:(?:group\s+)?chief\s+financial\s+officer|\bcfo\b|director\s*\(\s*finance\s*\))"
_CHAIR = r"(?:(?:non[- ]?executive\s+|part[- ]?time\s+|independent\s+)*(?:chairman|chairperson))"
_ROLE = r"(?P<role>" + _CHIEF + "|" + _CFO + "|" + _CHAIR + ")"
_LESSER = re.compile(r"(?:\bjoint|\bjt\.?|\bdeputy|\bdy\.?|\bvice|\bassistant|\bassociate|\badditional charge of(?: the)?"
                     r"|\boffice of(?: the)?|\bto the|\breporting to(?: the)?|\bdesignate)\s*[-–]?\s*$", I)
# "CEO – Retail", "Chief Executive Officer of XYZ Limited, a subsidiary": the head of a part, not of the company
_OF_A_PART = re.compile(r"\s*(?:[-–—]\s*\w|,\s*(?!w\.?\s?e)[A-Z]\w+ (?:business|division|operations)"
                        r"|\(\s*(?!designate|kmp|key|din\b|a/c|md\b|ceo\b|cmd\b|additional|w\.?\s?e)[A-Za-z]"
                        r"|\s(?:of|for|at)\s+[^.;]{0,90}?\b(?:subsidiar(?:y|ies)|division|business(?:es)?|vertical|unit|segment|"
                        r"region|operations|joint venture|associate|arm)\b)", I)
_COMMITTEE = re.compile(r"\s*(?:of|for)\s+(?:the\s+)?(?:\w+\s+){0,4}?(?:committee|meeting|agm|board meeting)\b", I)

# (a "re-" before "appointment" is caught as `re`: a re-appointment is not a move)
_IN = (r"(?:(?P<re>\bre-?\s?)?appoint(?:ment|ed|s|ing)?|elevat(?:ion|ed|es|ing)|re-?\s?designat(?:ion|ed|es|ing)|designat(?:ion|ed|es|ing)"
       r"|promot(?:ion|ed|es|ing)|induct(?:ion|ed|s)|assumption of (?:the )?(?:charge|office)|taking over of (?:the )?charge)")
_IN_VERB = r"(?:(?:has |have |had |is |was |will be |shall be |being |been ){0,3}(?:(?P<re>re-?\s?)?appointed|elevated|re-?\s?designated|designated|promoted|named|inducted)" \
           r"|(?:will |shall |has |to )?(?:take|takes|taken|took|taking) (?:over )?(?:charge |office |the role |the position |over )+" \
           r"|(?:will |shall |has |to )?(?:assume|assumes|assumed|assuming) (?:the )?(?:charge|office|role|position)" \
           r"|(?:will |shall |to )?(?:succeed|succeeds|succeeded) [^.;]{0,80}?" \
           r"|(?:will |shall |has |to )?(?:join|joins|joined|joining)(?: the (?:company|bank))?)"
_OUT = r"(?:resignation|retirement|superannuation|cessation|demise|stepping down|step(?:ping)? down|relinquishment|completion of (?:the )?(?:term|tenure)(?: of office)?)"
_OUT_VERB = r"(?:(?:has |have |had |is |was |will be |shall be |will |shall |would ){0,2}(?:tendered (?:his|her) resignation|resign(?:ed|s|ing)?|retir(?:ed|es|ing|e)|superannuat(?:ed|es|ing|e)" \
            r"|step(?:ped|s|ping)? down|ceas(?:ed|es|ing|e) to be|relinquish(?:ed|es|ing)?(?: (?:the|his|her) (?:office|position|charge|role))?|demit(?:ted|s)?(?: (?:the|his|her) office)?" \
            r"|passed away|complet(?:ed|es|ing|e) (?:his|her) (?:term|tenure)))"
_GAP = r"(?:[^.;]|\.(?! (?-i:[A-Z]))){0,160}?"     # between the name and the seat, inside one sentence ("i.e. on" is not its end)

_PATTERNS = (
    # "appointment of Mr X (DIN …) as … Managing Director", "the Board appointed Mr X as …"
    ("in", re.compile(r"\b" + _IN + r"\s+(?:(?:of|by)\s+)?" + _NAME + _DIN + r",?\s*" + _GAP +
                      r"\b(?:as|to the (?:post|position|office) of|designated as)\s+(?:the |an? )?" + _GAP + _ROLE, I)),
    # "Mr X has been appointed as … Managing Director", "Mr X will take over as CEO"
    ("in", re.compile(_NAME + _DIN + r",?\s*" + _GAP + r"\b" + _IN_VERB + r"\s*" + _GAP +
                      r"\b(?:as|of|to the (?:post|position|office) of)\s+(?:the |an? |its |our )?" + _GAP + _ROLE, I)),
    # "resignation of Mr X as Managing Director", "retirement of Mr X, Managing Director"
    ("out", re.compile(r"\b" + _OUT + r"\s+(?:of|by)\s+" + _NAME + _DIN + r",?\s*" + _GAP + _ROLE, I)),
    # "Mr X, Managing Director, has resigned", "Mr X has stepped down as CEO", "Mr X ceased to be the Managing Director"
    ("out", re.compile(_NAME + _DIN + r",?\s*" + _GAP + _ROLE + _GAP + r"\b" + _OUT_VERB, I)),
    ("out", re.compile(_NAME + _DIN + r",?\s*" + _GAP + r"\b" + _OUT_VERB + r"\s*" + _GAP +
                       r"\b(?:as|from the (?:post|position|office|role) of|from (?:his|her) (?:post|position|office|role) (?:as|of)|the)\s+"
                       r"(?:the |an? )?" + _GAP + _ROLE, I)),
)
_NOT_NEW = re.compile(r"\bre-?\s?appoint|\bcontinu(?:e|es|ed|ation)\b|\bextension of|\bextend(?:ed|ing)? the (?:term|tenure)"
                      r"|\badditional charge\b|\bsecond term\b|\bfurther (?:term|period)\b|\bnot (?:been )?appointed", I)
_BARE_NAME = re.compile(r"\b" + _IN + r"\s+of\s+(?P<name>" + _WORD + r"(?:[ .]+" + _WORD + r"){1,5})\s+as\s+(?:the |an? )?"
                        + _GAP + _ROLE, I)


def seat_of(role: str) -> str:
    r = role.lower()
    if re.search(_CHIEF, r, I):
        return CHIEF
    if re.search(_CFO, r, I):
        return CFO
    return CHAIRMAN


def tidy_name(name: str) -> str:
    """The name without its title (and without a possessive 's), on one line."""
    n = re.sub(r"^(?:\s*" + _TITLE + r")+\s*", "", name.strip(), flags=I)
    return re.sub(r"[’']s$", "", re.sub(r"\s+", " ", n).strip(" .,"))


def same_person(a: str, b: str) -> bool:
    """Two spellings of one name: the same last word and the same first initial, or one inside the other."""
    wa, wb = [w for w in re.split(r"[ .]+", tidy_name(a).lower()) if w], [w for w in re.split(r"[ .]+", tidy_name(b).lower()) if w]
    if not wa or not wb:
        return False
    if set(wa) <= set(wb) or set(wb) <= set(wa):
        return True
    return wa[-1] == wb[-1] and wa[0][0] == wb[0][0]


_BODY = r"(?P<whom>(?-i:[A-Z])[\w'’.-]*(?:\s+(?:&\s+|and\s+)?(?-i:[A-Z])[\w'’.-]*){0,5})"
_OF_WHOM = re.compile(r"\s*(?:\((?:ceo|md|cmd|cfo|kmp|key managerial personnel)\))?\s*,?\s*(?:of|for|at)\s+"
                      r"(?!(?:the|our|your|this)\s+(?:company|bank|corporation|board)\b)(?:the\s+)?" + _BODY, I)
_BOARD_OF = re.compile(r"\bboard(?: of directors)? of\s+(?!directors\b)(?!(?:the|our|your|this)\s+(?:company|bank|corporation)\b)"
                       r"(?:the\s+)?" + _BODY, I)
_NOT_NAME_WORDS = ("limited", "ltd", "pvt", "private", "the", "and", "of", "company", "co", "corporation", "corp", "india")


def _words(name: str) -> list[str]:
    ws = [re.sub(r"\W", "", w).lower() for w in name.split()]
    return [w for w in ws if w and w not in _NOT_NAME_WORDS]


def same_body(named: str, company: str) -> bool:
    """A body named in a letter is the company itself: its name's words begin the company's name ("NHPC Limited",
    "Greaves Cotton"), or it is the company's initials ("SAIL"). "Greaves Electric Mobility Limited" in a letter
    from Greaves Cotton is another body."""
    w, c = _words(named), _words(company)
    if not w or not c:
        return True                                    # nothing to tell them apart by
    if len(w) == 1:
        initials = "".join(x[0] for x in [re.sub(r"\W", "", y).lower() for y in company.split()] if x and x not in ("of", "and", "the"))
        return c[0].startswith(w[0]) or w[0].startswith(c[0]) or (len(w[0]) >= 2 and initials.startswith(w[0]))
    return len(w) <= len(c) and all(x == y for x, y in zip(w, c))


def of_another(after: str, company: str) -> bool:
    """The seat is said to be of a named body that is not the company itself ("Managing Director of ZHL", "CEO of
    Ascelis Peptides Private Limited" in a letter from the parent). Without the company's name nothing is ruled out."""
    m = _OF_WHOM.match(after)
    return bool(m) and not same_body(m.group("whom"), company)


def by_another(before: str, company: str) -> bool:
    """The appointment is made by the board of a named body that is not the company ("the Board of Directors of
    Greaves Electric Mobility Limited has approved the appointment of …" in a release filed by its parent)."""
    ms = list(_BOARD_OF.finditer(before))
    return bool(ms) and not same_body(ms[-1].group("whom"), company)


_ITS = re.compile(r"\bits (?:new |next |first )?$", I)
_A_PART_OF = re.compile(r"\b(?:subsidiary|arm|division|unit|joint venture|associate|part) of\b", I)


def moves(text: str, company: str = "") -> list[dict]:
    """The moves of the top seats the text states, in the order it states them; one per (move, seat, person).
    `company` is the name of the company whose filing it is: a seat said to be of another named body is left out."""
    flat = re.sub(r"\s+", " ", text or "")
    found, seen = [], []
    pats = list(_PATTERNS) + [("in", _BARE_NAME)]
    for move, rx in pats:
        for m in rx.finditer(flat):
            role, before, after = m.group("role"), flat[max(0, m.start("role") - 30):m.start("role")], flat[m.end("role"):m.end("role") + 60]
            seat = seat_of(role)
            if _LESSER.search(before) or _COMMITTEE.match(after):
                continue
            more = re.match(r"\s*(?:,|and|&|cum|-)\s*(?:" + _CHIEF + ")", after, I)
            if seat != CHIEF and more:                     # "Chairman, Managing Director and CEO": the chief's seat
                seat, role, after = CHIEF, role + more.group(0), after[more.end():]
            if seat == CHIEF and _OF_A_PART.match(after):
                continue
            if of_another(after, company) or by_another(flat[max(0, m.start() - 200):m.start("role")], company):
                continue
            # "X, the e-mobility arm of Y, announces the appointment of Mr Z as its new Managing Director": X's seat, not Y's
            if _ITS.search(before) and _A_PART_OF.search(flat[max(0, m.start() - 250):m.start("role")]):
                continue
            if seat == CHAIRMAN and re.match(r"\s*(?:and|&|cum|-)\s*managing", after, I):
                continue                                   # the chairman & managing director is matched as the chief
            quote = flat[max(0, m.start() - 40):min(len(flat), m.end() + 80)].strip()
            if move == "in" and ((m.groupdict().get("re") or "") or _NOT_NEW.search(flat[max(0, m.start() - 60):m.end() + 40])):
                continue
            name = tidy_name(m.group("name"))
            if len(name) < 4 or any(s == seat and mv == move and same_person(n, name) for mv, s, n in seen):
                continue
            seen.append((move, seat, name))
            found.append({"move": move, "seat": seat, "name": name, "role": re.sub(r"\s+", " ", role), "quote": quote,
                          "at": m.start()})
    found.sort(key=lambda f: f.pop("at"))
    return found


_SUCCESSION = re.compile(r"\bin place of\b|\bsucceed(?:s|ed|ing)?\b|\bsuccessor\b|\bsuccession\b|\bvice (?:" + _TITLE + r")"
                         r"|\bconsequent (?:up)?on\b|\btakes? over from\b|\btaking over from\b|\bleadership (?:transition|change)\b"
                         r"|\bhand(?:s|ed|ing)? over\b|\bpursuant to the (?:resignation|retirement|cessation|superannuation)\b", I)


def says_succession(text: str) -> bool:
    """The letter says the appointment follows someone else's leaving."""
    return bool(_SUCCESSION.search(re.sub(r"\s+", " ", text or "")))
