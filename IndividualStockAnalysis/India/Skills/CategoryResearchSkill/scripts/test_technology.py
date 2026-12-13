"""
test_technology.py — the technology explainer's tests: the concept map
and sweep (technology.py), the folder's contract, and the video renderer
(make_video.py).

  python3 -m pytest scripts/test_technology.py -q

Offline. The last section holds every committed technology folder to the
contract; the render test needs node with playwright and ffmpeg and is
skipped where they are missing (it renders captions only — no voice).
"""

from __future__ import annotations

import csv
import json
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import analyze as A          # noqa: E402
import make_video as V       # noqa: E402
import report as R           # noqa: E402
import technology as T       # noqa: E402

RAW = {"category": "Widgets", "layers": [
    {"key": "locks", "title": "Locks and keys", "question": "Who may open it?", "concepts": [
        {"name": "Security operations centre (SOC)", "plain": "The control room.", "terms": ["SOC", "security operations centre"]},
        {"name": "Firewalls", "plain": "The gate.", "terms": ["firewall"]}]},
    {"key": "proof", "title": "Proof and audit", "question": "Does it work?", "concepts": [
        {"name": "Penetration testing (VAPT)", "plain": "A hired break-in.", "terms": ["VAPT", "penetration test"]}]}]}


def doc(store, text, label="x"):
    return {"store": store, "text": text, "label": label, "ref": label, "date": "2026-01-01"}


# ---------------------------------------------------------------- the map

def test_a_map_is_parsed_and_its_faults_are_named():
    cmap = T.parse_map(RAW)
    assert [l["title"] for l in cmap["layers"]] == ["Locks and keys", "Proof and audit"]
    assert cmap["layers"][0]["concepts"][0]["rx"].search("our SOC runs 24x7")
    for broken, word in [({"layers": []}, "at least one layer"),
                         ({"layers": [{"key": "a", "title": ""}]}, "key and a title"),
                         ({"layers": [{"key": "a", "title": "A", "concepts": []}]}, "no concept"),
                         ({"layers": [{"key": "a", "title": "A", "concepts": [{"name": "X", "plain": "", "terms": ["x"]}]}]}, "plain-words"),
                         ({"layers": [RAW["layers"][0], RAW["layers"][0]]}, "twice")]:
        with pytest.raises(ValueError, match=word):
            T.parse_map(broken)


def test_short_capital_terms_match_only_as_written():
    rx = T.concept_pattern(["SOC", "security operations centre"])
    assert rx.search("a 24x7 SOC") and rx.search("Security Operations Centre")
    assert not rx.search("social media") and not rx.search("the soc of it") and not rx.search("ASSOCIATE")


def test_every_committed_map_loads():
    maps = sorted(T.MAPS.glob("*.yaml"))
    assert maps
    for p in maps:
        cmap = T.load_map(p.stem)
        assert len(cmap["layers"]) >= 3
        assert all(c["plain"] and c["terms"] for l in cmap["layers"] for c in l["concepts"])


def test_a_missing_map_says_what_to_write():
    with pytest.raises(FileNotFoundError, match="reference/technology/no_such_thing.yaml"):
        T.load_map("no_such_thing")


# -------------------------------------------------------------- the sweep

def test_the_sweep_counts_concepts_by_store_and_keeps_a_passage():
    cmap = T.parse_map(RAW)
    docs = [doc("calls", "We offer a managed SOC to banks. Our SOC grew 40%. Customers ask for firewall upgrades."),
            doc("annual_reports", "The company conducts VAPT on its own systems every year.")]
    got = T.sweep_company("X", cmap, docs)
    assert got["Security operations centre (SOC)"]["by_store"] == {"calls": 2}
    assert got["Security operations centre (SOC)"]["quote"]["store"] == "calls"
    assert got["Penetration testing (VAPT)"]["by_store"] == {"annual_reports": 1}
    assert "Firewalls" in got


def test_a_company_speaks_of_a_concept_only_when_it_is_its_business():
    q = lambda role: {"role": role}
    voiced = {"a": {"by_store": {"calls": 3}, "quote": q("mention")},
              "b": {"by_store": {"calls": 1}, "quote": q("sells")},
              "c": {"by_store": {"calls": 1}, "quote": q("mention")},
              "d": {"by_store": {"annual_reports": 9}, "quote": q("sells")}}
    assert T.speaks(voiced, voiced["a"]) and T.speaks(voiced, voiced["b"])
    assert not T.speaks(voiced, voiced["c"])
    assert not T.speaks(voiced, voiced["d"]), "a company with calls is not read from its annual reports"
    silent = {"e": {"by_store": {"annual_reports": 5}, "quote": q("mention")},
              "f": {"by_store": {"annual_reports": 2, "overview": 0}, "quote": q("sells")},
              "g": {"by_store": {"annual_reports": 4}, "quote": q("mention")}}
    assert T.speaks(silent, silent["e"]) and T.speaks(silent, silent["f"])
    assert not T.speaks(silent, silent["g"])


def test_the_tally_ranks_and_the_files_are_written(tmp_path):
    cmap = T.parse_map(RAW)
    found = {"AAA": T.sweep_company("AAA", cmap, [doc("calls", "Our SOC. Our SOC. Our SOC serves banks. We sell firewall kits.")]),
             "BBB": T.sweep_company("BBB", cmap, [doc("presentations", "SOC SOC SOC and more SOC")]),
             "CCC": T.sweep_company("CCC", cmap, [])}
    rows = {r["concept"]: r for r in T.tally(found, cmap)}
    assert set(rows["Security operations centre (SOC)"]["companies_speaking"]) == {"AAA", "BBB"}
    assert rows["Penetration testing (VAPT)"]["companies_speaking"] == []
    members = {s: {"company": f"{s} Ltd", "tier": "pure play"} for s in found}
    res = T.write_generated(tmp_path, "Widgets", members, found, cmap)
    assert res["concepts"] == 3 and res["spoken"] >= 1
    concepts = (tmp_path / "concepts_in_company_documents.md").read_text()
    assert "Security operations centre (SOC)" in concepts and "The control room." in concepts
    sits = (tmp_path / "where_each_company_sits.md").read_text()
    assert "Locks and keys" in sits and "**CCC**" in sits
    with open(tmp_path / "_concepts.csv", newline="") as fh:
        table = list(csv.DictReader(fh))
    assert {r["concept"]: r["companies_speaking"] for r in table}["Security operations centre (SOC)"] == "2"
    assert T.most_spoken(tmp_path, cmap, None, 5)[0] == "Security operations centre (SOC)"
    assert T.most_spoken(tmp_path, cmap, found, 5)[0] == "Security operations centre (SOC)"


# ------------------------------------------------------------ the contract

def _folder(tmp_path, cmap):
    """A folder that keeps the contract, to break one thing at a time."""
    for name, (_about, least) in T.CHAPTERS.items():
        (tmp_path / name).write_text("word " * (least + 5))
    (tmp_path / "02_the_layers_and_how_each_works.md").write_text(
        " ".join(l["title"] for l in cmap["layers"]) + " word" * 1600)
    (tmp_path / "03_a_working_system_end_to_end.md").write_text(
        "\n".join(f"### Step {i}\n" + "word " * 200 for i in range(1, 7)))
    (tmp_path / "05_recent_developments.md").write_text("In 2024 and 2025 and 2026. " * 5 + "word " * 700)
    (tmp_path / "08_glossary.md").write_text("SOC firewalls penetration testing " + "word " * 500)
    (tmp_path / "09_sources.md").write_text("\n".join(f"- https://example.org/{i}" for i in range(16)) + " word" * 150)
    found = {"AAA": T.sweep_company("AAA", cmap, [doc("calls", "Our SOC. Our SOC. Our SOC. firewall firewall firewall")])}
    T.write_generated(tmp_path, "Widgets", {"AAA": {"company": "AAA", "tier": "pure play"}}, found, cmap)
    (tmp_path / "video").mkdir()
    (tmp_path / "video" / "storyboard.json").write_text(json.dumps({"title": "x"}))
    (tmp_path / "video" / "x.mp4").write_bytes(b"0")
    return found


def test_an_empty_folder_owes_everything(tmp_path):
    owed = T.check(tmp_path, T.parse_map(RAW))
    assert sum("is missing" in o for o in owed) >= len(T.CHAPTERS) + len(T.GENERATED) + 1


def test_a_complete_folder_owes_nothing_and_each_gap_is_named(tmp_path):
    cmap = T.parse_map(RAW)
    found = _folder(tmp_path, cmap)
    assert T.check(tmp_path, cmap, found) == []
    assert T.check(tmp_path, cmap) == [], "the stored tally serves when no sweep was just made"

    def broken(name, text, expect):
        keep = (tmp_path / name).read_text()
        (tmp_path / name).write_text(text)
        owed = T.check(tmp_path, cmap, found)
        (tmp_path / name).write_text(keep)
        assert any(expect in o for o in owed), owed

    broken("01_the_basics.md", "too short", "too thin")
    broken("02_the_layers_and_how_each_works.md", "Locks and keys " + "word " * 1600, "never names the layer 'Proof and audit'")
    broken("03_a_working_system_end_to_end.md", "word " * 1000, "step by step")
    broken("05_recent_developments.md", "word " * 700, "dates fewer than ten")
    broken("08_glossary.md", "firewalls " + "word " * 500, "does not define 'Security operations centre (SOC)'")
    broken("09_sources.md", "https://example.org/1 " + "word " * 150, "fewer than 15")
    (tmp_path / "video" / "x.mp4").unlink()
    assert any("not been rendered" in o for o in T.check(tmp_path, cmap, found))


def test_explain_without_a_map_or_a_run_says_what_to_do(tmp_path, capsys):
    args = type("a", (), {"category": "No such thing", "out": str(tmp_path), "no_sweep": True, "video": False, "no_voice": True})
    with pytest.raises(SystemExit) as e:
        A.cmd_explain(args)
    assert "reference/technology/no_such_thing.yaml" in str(e.value)
    args.category = "Cyber security"
    with pytest.raises(SystemExit) as e:
        A.cmd_explain(args)
    assert "run the category first" in str(e.value)


# ---------------------------------------------------------------- the video

def _board(n=2):
    scenes = [{"id": "a", "kicker": "One", "title": "A title", "narration": "This is the opening line of the test video, spoken slowly.",
               "visual": {"type": "title", "subtitle": "sub"}},
              {"id": "b", "title": "Three layers", "narration": "First the lock. Then the gate. Then the control room that watches both.",
               "visual": {"type": "layers", "items": [{"title": "Lock", "text": "who"}, {"title": "Gate", "text": "what"},
                                                      {"title": "Room", "text": "watch"}]}}]
    return {"title": "Test film", "scenes": scenes[:n]}


def test_a_good_storyboard_validates_and_each_fault_is_named():
    assert V.validate(_board()) == []
    assert "no title" in " ".join(V.validate({"scenes": _board()["scenes"]}))
    assert "no scenes" in " ".join(V.validate({"title": "x", "scenes": []}))

    def fault(change):
        sb = _board()
        change(sb["scenes"][1])
        return " ".join(V.validate(sb))

    assert "used twice" in fault(lambda s: s.update(id="a"))
    assert "too short" in fault(lambda s: s.update(narration="Too short."))
    assert "split the scene" in fault(lambda s: s.update(narration="word " * 200))
    assert "unknown visual type" in fault(lambda s: s.update(visual={"type": "hologram"}))
    assert "will not fit" in fault(lambda s: s["visual"].update(items=[{"title": "x"}] * 11))
    assert "needs a title" in fault(lambda s: s["visual"].update(items=[{"text": "x"}]))
    assert "time, attacker and defence" in fault(lambda s: s.update(visual={"type": "attack", "items": [{"time": "9"}]}))
    assert "does not have 2 cells" in fault(lambda s: s.update(visual={"type": "table", "head": ["a", "b"], "rows": [["1"]]}))


def test_a_scene_is_built_up_one_item_at_a_time():
    sb = _board()
    assert [V.steps_of(s) for s in sb["scenes"]] == [1, 3]
    first, last = V.page(sb, sb["scenes"][1], 1, 0), V.page(sb, sb["scenes"][1], 1, 2)
    assert first.count("dim") > last.count("dim") and "Three layers" in first and "2 / 2" in first
    assert "&lt;b&gt;" in V.page(sb, {"title": "<b>", "visual": {"type": "bullets", "items": ["x"]}}, 0, 0)
    for v in ({"type": "bullets", "items": ["a", "b"]}, {"type": "cards", "items": [{"title": "a", "text": "b"}]},
              {"type": "flow", "items": [{"title": "a"}, {"title": "b"}]},
              {"type": "attack", "items": [{"time": "09:00", "attacker": "a", "defence": "d", "caught": True}]},
              {"type": "table", "head": ["h"], "rows": [["r"]]}):
        assert "id='fit'" in V.page(sb, {"title": "t", "visual": v}, 0, 0)


def test_narration_is_made_speakable_and_subtitles_keep_time():
    assert V.spoken_text("₹250 crore — up 12% at R&D") == "rupees 250 crore, up 12 percent at R and D"
    srt = V.subtitles([("One. Two is longer.", 0.0, 4.0), ("Three.", 5.0, 2.0)])
    stamps = re.findall(r"(\d\d):(\d\d):(\d\d),(\d\d\d) --> (\d\d):(\d\d):(\d\d),(\d\d\d)", srt)
    secs = [(int(a) * 3600 + int(b) * 60 + int(c) + int(d) / 1000, int(e) * 3600 + int(f) * 60 + int(g) + int(h) / 1000)
            for a, b, c, d, e, f, g, h in stamps]
    assert len(secs) == 3 and secs[0][0] == 0 and secs[1][1] == pytest.approx(4.0) and secs[2] == (5.0, 7.0)
    assert all(a < b for a, b in secs) and secs[0][1] == secs[1][0]


def test_sound_parts_are_padded_to_their_exact_length(tmp_path):
    part = tmp_path / "p.wav"
    with wave.open(str(part), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(22050); w.writeframes(b"\x01\x00" * 22050)
    out = tmp_path / "o.wav"
    V.join_audio([(part, 1.5), (None, 0.5), (part, 0.5)], out)
    with wave.open(str(out)) as w:
        assert w.getnframes() / w.getframerate() == pytest.approx(2.5, abs=0.001)


@pytest.mark.skipif(not (shutil.which("node") and shutil.which("ffmpeg") and shutil.which("ffprobe")),
                    reason="needs node and ffmpeg")
def test_a_storyboard_renders_into_a_video(tmp_path):
    (tmp_path / "video").mkdir()
    (tmp_path / "video" / "storyboard.json").write_text(json.dumps(_board()))
    try:
        res = V.build(tmp_path, voice=False, note=lambda m: None)
    except RuntimeError as e:
        if "photograph" in str(e):
            pytest.skip("playwright is not available to node")
        raise
    assert res["scenes"] == 2 and res["pictures"] == 4 and not res["voice"]
    mp4 = tmp_path / "video" / "test_film.mp4"
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_name,width,height",
                            "-of", "default=nw=1", str(mp4)], capture_output=True, text=True).stdout
    assert "codec_name=h264" in probe and "width=1920" in probe and "height=1080" in probe and "codec_name=aac" in probe
    assert float(re.search(r"duration=([\d.]+)", probe).group(1)) == pytest.approx(res["minutes"] * 60, abs=1.5)
    assert "## 0:00 — A title" in (tmp_path / "video" / "test_film.narration.md").read_text()
    assert (tmp_path / "video" / "test_film.srt").read_text().startswith("1\n00:00:00,000")
    assert (tmp_path / "video" / "test_film.cover.png").stat().st_size > 1000


def test_a_broken_storyboard_is_refused_before_anything_is_made(tmp_path):
    (tmp_path / "video").mkdir()
    (tmp_path / "video" / "storyboard.json").write_text(json.dumps({"title": "x", "scenes": []}))
    with pytest.raises(ValueError, match="cannot be rendered"):
        V.build(tmp_path, voice=False)
    assert not list((tmp_path / "video").glob("*.mp4"))


# ------------------------------------------------- the committed explainers

EXPLAINED = sorted(p.parent.parent.name for p in R.OUT_ROOT.glob("*/technology/00_START_HERE.md"))


def test_cyber_security_is_explained():
    assert "cyber_security" in EXPLAINED


@pytest.mark.parametrize("slug", EXPLAINED)
def test_the_committed_folder_keeps_the_contract(slug):
    folder = R.OUT_ROOT / slug / T.FOLDER
    assert T.check(folder, T.load_map(slug)) == []


@pytest.mark.parametrize("slug", EXPLAINED)
def test_the_committed_videos_match_their_storyboards(slug):
    video = R.OUT_ROOT / slug / T.FOLDER / "video"
    boards = V.storyboards(R.OUT_ROOT / slug / T.FOLDER)
    assert boards
    words = 0
    for b in boards:
        sb = json.loads(b.read_text())
        assert V.validate(sb) == [], b.name
        name = V.name_of(sb)
        assert (video / f"{name}.mp4").stat().st_size > 1_000_000
        assert (video / f"{name}.srt").exists() and (video / f"{name}.cover.png").exists()
        narration = (video / f"{name}.narration.md").read_text()
        assert len(re.findall(r"^## \d+:\d\d — ", narration, re.M)) == len(sb["scenes"])
        assert all(s["narration"] in narration for s in sb["scenes"]), f"{b.name} was not re-rendered after it changed"
        words += sum(len(re.findall(r"\w+", s["narration"])) for s in sb["scenes"])
    assert len({V.name_of(json.loads(b.read_text())) for b in boards}) == len(boards), "two storyboards share a title"
    assert words >= 900, "too short to cover both the basics and the depth"


def test_a_series_of_storyboards_is_rendered_one_video_each(tmp_path, monkeypatch):
    (tmp_path / "video").mkdir()
    for i, title in ((1, "Part one"), (2, "Part two")):
        (tmp_path / "video" / f"storyboard_{i}.json").write_text(json.dumps(dict(_board(1), title=title)))
    (tmp_path / "video" / "notes.json").write_text("{}")
    seen = []
    monkeypatch.setattr(V, "build_one", lambda d, b, voice, note: seen.append(b.name) or
                        {"video": d / "video" / (b.stem + ".mp4"), "minutes": 1.0, "scenes": 1, "pictures": 1})
    res = V.build(tmp_path, voice=False)
    assert seen == ["storyboard_1.json", "storyboard_2.json"] and res["minutes"] == 2.0 and len(res["videos"]) == 2
    cmap = T.parse_map(RAW)
    assert sum("has not been rendered" in o for o in T.check(tmp_path, cmap)) == 2
    (tmp_path / "video" / "part_one.mp4").write_bytes(b"0")
    assert sum("has not been rendered" in o for o in T.check(tmp_path, cmap)) == 1


@pytest.mark.parametrize("slug", EXPLAINED)
def test_the_chapters_name_only_companies_of_the_category(slug):
    """A bold name followed by a bracketed code, or a bold ticker in the
    generated map, must be a member: the explainer is anchored to the
    category's own run."""
    members = T.members_of(R.OUT_ROOT / slug)
    folder = R.OUT_ROOT / slug / T.FOLDER
    codes = set()
    for name in T.CHAPTERS:
        codes |= set(re.findall(r"\((\d{6})\b", (folder / name).read_text()))
    assert codes <= set(members), sorted(codes - set(members))
    sits = (folder / "where_each_company_sits.md").read_text()
    assert set(re.findall(r"^\| \*\*([^*]+)\*\*", sits, re.M)) == set(members)


@pytest.mark.parametrize("slug", EXPLAINED)
def test_the_sources_are_links_and_the_chapters_point_to_them(slug):
    folder = R.OUT_ROOT / slug / T.FOLDER
    links = re.findall(r"https?://[^\s)>\]]+", (folder / "09_sources.md").read_text())
    assert len(set(links)) >= 15 and all(re.match(r"https?://[\w.-]+\.[a-z]{2,}(/|$)", u) for u in links)
    for name in list(T.CHAPTERS)[1:8]:
        assert "09_sources.md" in (folder / name).read_text(), f"{name} does not say where its facts come from"
