"""Tests for make_film.py — python3 -m pytest test_film.py -q"""
import copy, json, re
from pathlib import Path
import pytest
import make_film as F

FILMS = sorted((Path(__file__).resolve().parents[3] / "Analysis/NiftyTotalMarketAnalysis/CategoryResearch").glob("*/technology/video/film/*.json"))
BASE = {"title": "T", "voice": "bm_george", "clips": {"a": {"url": "u", "licence": "free"}}, "music": {"url": "m"},
        "shots": [{"clip": "a", "lines": ["One.", {"text": "₹10", "say": "ten rupees"}], "overlay": {"type": "statement", "at": 1}}]}

def test_a_sound_film_has_no_faults(): assert F.check(BASE) == []

@pytest.mark.parametrize("change,word", [
    (lambda f: f["shots"][0].update(clip="zzz"), "zzz"), (lambda f: f["shots"][0]["overlay"].update(type="odd"), "odd"),
    (lambda f: f["shots"][0]["overlay"].update(at=5), "past its last line"), (lambda f: f["shots"][0].update(lines=[]), "nothing is spoken"),
    (lambda f: f["clips"]["a"].pop("licence"), "no licence")])
def test_each_fault_is_named(change, word):
    f = copy.deepcopy(BASE); change(f); assert any(word in b for b in F.check(f))

def test_the_voice_and_the_caption_may_differ():
    l = BASE["shots"][0]["lines"][1]; assert F.shown(l) == "₹10" and F.spoken(l) == "ten rupees"

def test_shots_follow_each_other_without_a_gap_and_lines_never_overlap():
    f = {"shots": [{"lines": ["a", "b"]}, {"lines": ["c"]}]}; p = F.timeline(f, [[1.0, 2.0], [1.5]])
    assert p[1]["start"] == pytest.approx(p[0]["frames"] / F.FPS)
    (a, b), (c, d) = p[0]["lines"]; assert a < b < c < d <= p[0]["frames"] / F.FPS

def test_subtitles_carry_the_shown_text_in_order():
    p = F.timeline(BASE, [[1.0, 1.0]]); s = F.srt(BASE, p); assert "₹10" in s and "ten rupees" not in s and s.index("One.") < s.index("₹10")

def test_every_overlay_type_is_drawn():
    js = (Path(F.__file__).parent / "film_overlay.js").read_text(); draw = js[js.index("const DRAW"):]
    for k in F.KINDS: assert re.search(rf"^ {k}:", draw, re.M), k

@pytest.mark.parametrize("path", FILMS, ids=lambda p: p.stem)
def test_stored_films_are_sound_and_only_use_free_footage(path):
    f = json.loads(path.read_text()); assert F.check(f) == [] and f["sources"]
    assert not [n for n, c in f["clips"].items() if "restricted" in c["licence"].lower()]
    assert F.clips_of(f) == set(f["clips"])


@pytest.mark.parametrize("text,said", [("Sales fell to ₹261 crore.", "Sales fell to 261 crore rupees."), ("about £300 million of profit", "about 300 million pounds of profit"),
    ("US$3.4 billion", "3.4 billion dollars"), ("62% abroad in 2025", "62 percent abroad in twenty 25"), ("over 10,000 clients", "over 10000 clients"), ("2030", "twenty 30")])
def test_figures_are_said_the_way_people_say_them(text, said): assert F.aloud(text) == said

def test_names_the_voice_misreads_are_replaced_only_in_speech():
    assert F.spoken("eMudhra sells", {"eMudhra": "E-moodra"}) == "E-moodra sells" and F.shown("eMudhra sells") == "eMudhra sells"

def test_music_changes_where_a_shot_says_so():
    f = {"music": [{}, {}], "shots": [{}, {"music": 1}, {}, {"music": 0}]}; plan = [{"frames": 25}] * 4
    assert F.sections(f, plan) == [[0, 1.0], [1, 2.0], [0, 1.0]]

def test_cuts_share_out_the_whole_shot():
    p = {"frames": 100, "lines": [[.35, 1], [2.15, 3]]}
    assert [(x["clip"], x["frames"]) for x in F.pieces({"clip": "a", "cuts": [{"clip": "b", "line": 1}]}, p)] == [("a", 50), ("b", 50)]

def test_talk_track_has_every_line_with_its_time():
    f = {"title": "T", "shots": [{"clip": "a", "lines": ["One.", {"text": "₹5 crore.", "say": "five"}]}]}; plan = [{"start": 60, "frames": 100, "lines": [[1, 2], [3, 3.5]]}]
    t = F.talk_track(f, plan); assert "`1:01`  One." in t and "`1:03`  ₹5 crore." in t and "Shot 1 · 1:00–1:04" in t
