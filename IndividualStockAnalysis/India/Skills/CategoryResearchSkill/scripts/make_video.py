"""
make_video.py — a narrated explainer video from a storyboard.

  python3 make_video.py <technology folder>            # renders video/storyboard*.json into video/<title>.mp4
  python3 make_video.py <technology folder> --no-voice # captions only, no narration

A storyboard is a list of scenes. Each scene has a title, the narration
spoken over it, and one visual, built up step by step while the
narration runs:

  title    a title card                     {"type": "title", "subtitle": "…"}
  bullets  points appearing one at a time   {"type": "bullets", "items": ["…"]}
  cards    a grid of small cards            {"type": "cards", "items": [{"title", "text"}]}
  layers   a stack of layers, lit in turn   {"type": "layers", "items": [{"title", "text"}]}
  flow     a chain of boxes with arrows     {"type": "flow", "items": [{"title", "text"}]}
  attack   an attack against the defences   {"type": "attack", "items": [{"time", "attacker", "defence", "caught"}]}
  table    a small table, row by row        {"type": "table", "head": […], "rows": [[…]]}

The storyboard may also set how it is spoken: "pace" (1 is the voice's
own speed, 1.25 a quarter slower), "pause" (seconds of quiet after each
sentence) and "tail" (seconds of quiet after each scene).

How it is made: every step of every scene is an HTML page, photographed
at 1920×1080 by the Chromium that Playwright ships; the narration is
spoken by Piper, a text-to-speech engine that runs on this machine (no
text leaves it); ffmpeg lays the pictures over the sound. Beside the
video it writes the narration as text and as subtitles.

Needs: node with playwright, ffmpeg, and for the voice `pip install
piper-tts` plus a voice model (PIPER_VOICE names the .onnx file; the
default one is fetched once from the Piper voices repository).
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
W, H, FPS = 1920, 1080, 25
TYPES = ("title", "bullets", "cards", "layers", "flow", "attack", "table")
VOICE_NAME = "en_US-lessac-medium"
VOICE_URL = "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/"
VOICE_DIR = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "category_research" / "voices"
TAIL = 0.7                    # seconds of quiet after each scene
PACE = os.environ.get("PIPER_PACE", "1.1")   # above 1 the voice speaks more slowly; a storyboard's "pace" overrides
PAUSE = os.environ.get("PIPER_PAUSE", "0.3")  # seconds of quiet after each sentence; a storyboard's "pause" overrides
WORDS_PER_SECOND = 2.5        # reading pace when there is no voice
ACCENTS = ["#5eead4", "#7dd3fc", "#a5b4fc", "#f0abfc", "#fda4af", "#fdba74", "#fde047", "#86efac", "#67e8f9", "#c4b5fd"]

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1920px;height:1080px;background:#0b1220;color:#e5e7eb;font-family:'Inter','DejaVu Sans',sans-serif;overflow:hidden}
.frame{position:absolute;inset:0;padding:70px 96px 90px}
.kicker{font-size:26px;letter-spacing:.16em;text-transform:uppercase;color:#5eead4;font-weight:600;margin-bottom:14px}
h1{font-size:62px;line-height:1.12;font-weight:700;color:#f8fafc;margin-bottom:40px;max-width:1650px}
.foot{position:absolute;left:96px;right:96px;bottom:34px;display:flex;justify-content:space-between;font-size:22px;color:#64748b}
.bar{position:absolute;left:0;bottom:0;height:8px;background:#5eead4}
.dim{opacity:.16}
.titlecard{display:flex;flex-direction:column;justify-content:center;height:100%}
.titlecard h1{font-size:104px;margin-bottom:28px}
.titlecard .sub{font-size:44px;color:#94a3b8;max-width:1500px;line-height:1.3}
ul.bullets{list-style:none;display:flex;flex-direction:column;gap:26px}
ul.bullets li{font-size:42px;line-height:1.32;padding-left:54px;position:relative;max-width:1640px}
ul.bullets li:before{content:'';position:absolute;left:6px;top:18px;width:20px;height:20px;border-radius:50%;background:#5eead4}
.cards{display:grid;gap:24px}
.card{background:#111a2e;border:2px solid #1f2b45;border-radius:18px;padding:26px 28px}
.card h3{font-size:34px;color:#f8fafc;margin-bottom:10px}
.card p{font-size:27px;line-height:1.35;color:#cbd5e1}
.layers{display:flex;flex-direction:column;gap:12px}
.layer{display:flex;align-items:center;gap:26px;background:#111a2e;border-left:14px solid #334155;border-radius:14px;padding:13px 26px}
.layer h3{font-size:33px;color:#f8fafc;width:560px;flex:none}
.layer p{font-size:27px;color:#cbd5e1;line-height:1.3}
.layer.on{background:#16233f;outline:3px solid #5eead4}
.flow{display:flex;align-items:stretch;gap:0;margin-top:30px}
.node{flex:1;background:#111a2e;border:2px solid #1f2b45;border-radius:18px;padding:24px 22px;min-height:290px}
.node h3{font-size:32px;color:#f8fafc;margin-bottom:12px;line-height:1.2}
.node p{font-size:25px;line-height:1.35;color:#cbd5e1}
.node.on{border-color:#5eead4;background:#16233f}
.arrow{flex:none;width:54px;display:flex;align-items:center;justify-content:center;font-size:44px;color:#5eead4}
table.attack{width:100%;border-collapse:separate;border-spacing:0 10px}
table.attack th{font-size:24px;text-transform:uppercase;letter-spacing:.1em;color:#94a3b8;text-align:left;padding:0 20px 6px}
table.attack td{font-size:28px;line-height:1.3;padding:15px 20px;background:#111a2e;vertical-align:top}
table.attack td:first-child{border-radius:14px 0 0 14px;width:190px;color:#fde047;font-weight:600}
table.attack td:last-child{border-radius:0 14px 14px 0}
table.attack td.atk{color:#fecaca;width:640px}
table.attack td.def{color:#bbf7d0}
table.attack tr.on td{background:#16233f}
.tag{display:inline-block;font-size:21px;font-weight:700;border-radius:8px;padding:3px 12px;margin-right:12px;vertical-align:2px}
.tag.yes{background:#14532d;color:#bbf7d0}.tag.no{background:#7f1d1d;color:#fecaca}
table.plain{width:100%;border-collapse:collapse}
table.plain th{font-size:27px;text-align:left;color:#5eead4;padding:12px 18px;border-bottom:3px solid #1f2b45}
table.plain td{font-size:29px;line-height:1.3;padding:14px 18px;border-bottom:1px solid #1f2b45;color:#e5e7eb;vertical-align:top}
"""


# Enlarges the picture until it fills the space under the heading (never
# past 1.6 times, never past the bottom margin) and centres what is left.
# Dimmed items take the same room as lit ones, so every step of a scene
# gets the same size.
FIT_JS = """<script>
(function () {
  var f = document.getElementById('fit');
  if (!f) return;
  var room = 1080 - 96 - f.getBoundingClientRect().top;
  var z = parseFloat(f.getAttribute('data-most')) || 1.6;
  for (var i = 0; i < 40; i++) {
    f.style.zoom = z;
    if (f.getBoundingClientRect().height <= room) break;
    z -= 0.025;
  }
  var spare = room - f.getBoundingClientRect().height;
  if (spare > 0) f.style.marginTop = Math.round(spare * 0.35) + 'px';
})();
</script>"""


# ---------------------------------------------------------------- storyboard

def validate(sb: dict) -> list[str]:
    """What is wrong with a storyboard. [] when it can be rendered."""
    bad = []
    if not str(sb.get("title", "")).strip():
        bad.append("the storyboard has no title")
    for knob, low, high in (("pace", 0.7, 1.6), ("pause", 0.0, 2.0), ("tail", 0.0, 5.0)):
        if knob in sb and not (isinstance(sb[knob], (int, float)) and low <= sb[knob] <= high):
            bad.append(f"'{knob}' must be a number between {low} and {high}")
    scenes = sb.get("scenes") or []
    if not scenes:
        bad.append("the storyboard has no scenes")
    seen = set()
    for i, s in enumerate(scenes, 1):
        sid = str(s.get("id", "")).strip() or f"scene {i}"
        if sid in seen:
            bad.append(f"{sid}: the id is used twice")
        seen.add(sid)
        if not str(s.get("title", "")).strip():
            bad.append(f"{sid}: no title")
        n = len(re.findall(r"\w+", str(s.get("narration", ""))))
        if n < 8:
            bad.append(f"{sid}: the narration is missing or too short to speak ({n} words)")
        if n > 190:
            bad.append(f"{sid}: {n} words of narration over one picture is too long — split the scene")
        v = s.get("visual") or {}
        t = v.get("type")
        if t not in TYPES:
            bad.append(f"{sid}: unknown visual type '{t}'")
            continue
        if t == "title":
            continue
        if t == "table":
            if not v.get("head") or not v.get("rows"):
                bad.append(f"{sid}: a table needs a head and rows")
            elif any(len(r) != len(v["head"]) for r in v["rows"]):
                bad.append(f"{sid}: a table row does not have {len(v['head'])} cells")
            continue
        items = v.get("items") or []
        if not items:
            bad.append(f"{sid}: the visual has no items")
        most = {"bullets": 7, "cards": 9, "layers": 10, "flow": 6, "attack": 7}[t]
        if len(items) > most:
            bad.append(f"{sid}: {len(items)} items will not fit a {t} picture (at most {most})")
        if t == "attack" and any(not {"time", "attacker", "defence"} <= set(x) for x in items):
            bad.append(f"{sid}: every attack step needs time, attacker and defence")
        if t in ("cards", "layers", "flow") and any(not isinstance(x, dict) or not x.get("title") for x in items):
            bad.append(f"{sid}: every item needs a title")
    return bad


def steps_of(scene: dict) -> int:
    """How many pictures a scene is built up in."""
    v = scene["visual"]
    if v["type"] == "title":
        return 1
    if v["type"] == "table":
        return len(v["rows"])
    return len(v["items"])


# -------------------------------------------------------------------- pictures

def _e(s) -> str:
    return html.escape(str(s if s is not None else ""))


def _body(v: dict, step: int) -> str:
    """The visual at build-up step `step` (0-based): items after it are dimmed."""
    t = v["type"]
    if t == "bullets":
        return "<ul class='bullets'>" + "".join(
            f"<li class='{'' if i <= step else 'dim'}'>{_e(x)}</li>" for i, x in enumerate(v["items"])) + "</ul>"
    if t == "cards":
        n = len(v["items"])
        cols = 2 if n <= 4 else 3
        return f"<div class='cards' style='grid-template-columns:repeat({cols},1fr)'>" + "".join(
            f"<div class='card {'' if i <= step else 'dim'}' style='border-top:8px solid {ACCENTS[i % len(ACCENTS)]}'>"
            f"<h3>{_e(x['title'])}</h3><p>{_e(x.get('text', ''))}</p></div>" for i, x in enumerate(v["items"])) + "</div>"
    if t == "layers":
        return "<div class='layers'>" + "".join(
            f"<div class='layer {'on' if i == step else ''} {'dim' if i > step else ''}' "
            f"style='border-left-color:{ACCENTS[i % len(ACCENTS)]}'><h3>{_e(x['title'])}</h3><p>{_e(x.get('text', ''))}</p></div>"
            for i, x in enumerate(v["items"])) + "</div>"
    if t == "flow":
        parts = []
        for i, x in enumerate(v["items"]):
            if i:
                parts.append(f"<div class='arrow {'dim' if i > step else ''}'>➜</div>")
            parts.append(f"<div class='node {'on' if i == step else ''} {'dim' if i > step else ''}'>"
                         f"<h3>{_e(x['title'])}</h3><p>{_e(x.get('text', ''))}</p></div>")
        return "<div class='flow'>" + "".join(parts) + "</div>"
    if t == "attack":
        rows = []
        for i, x in enumerate(v["items"]):
            tag = ""
            if "caught" in x:
                tag = f"<span class='tag {'yes' if x['caught'] else 'no'}'>{'STOPPED' if x['caught'] else 'MISSED'}</span>"
            rows.append(f"<tr class='{'on' if i == step else ''} {'dim' if i > step else ''}'><td>{_e(x['time'])}</td>"
                        f"<td class='atk'>{_e(x['attacker'])}</td><td class='def'>{tag}{_e(x['defence'])}</td></tr>")
        return ("<table class='attack'><tr><th>When</th><th>What the attacker does</th><th>What the defence does</th></tr>"
                + "".join(rows) + "</table>")
    if t == "table":
        return ("<table class='plain'><tr>" + "".join(f"<th>{_e(h)}</th>" for h in v["head"]) + "</tr>" + "".join(
            f"<tr class='{'' if i <= step else 'dim'}'>" + "".join(f"<td>{_e(c)}</td>" for c in r) + "</tr>"
            for i, r in enumerate(v["rows"])) + "</table>")
    raise ValueError(t)


def page(sb: dict, scene: dict, index: int, step: int) -> str:
    """One picture as a self-contained HTML page."""
    total = len(sb["scenes"])
    v = scene["visual"]
    if v["type"] == "title":
        inner = (f"<div class='titlecard'><div class='kicker'>{_e(scene.get('kicker', ''))}</div><h1>{_e(scene['title'])}</h1>"
                 f"<div class='sub'>{_e(v.get('subtitle', ''))}</div></div>")
    else:
        # a chain of five or six boxes turns into thin columns if enlarged much
        most = 1.25 if v["type"] == "flow" and len(v["items"]) >= 5 else 1.6
        inner = (f"<div class='kicker'>{_e(scene.get('kicker', ''))}</div><h1>{_e(scene['title'])}</h1>"
                 f"<div id='fit' data-most='{most}'>{_body(v, step)}</div>{FIT_JS}")
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='frame'>{inner}</div>"
            f"<div class='foot'><span>{_e(sb['title'])}</span><span>{index + 1} / {total}</span></div>"
            f"<div class='bar' style='width:{(index + 1) / total * 100:.1f}%'></div></body></html>")


SHOOT_JS = """
const {chromium} = require('playwright');
const jobs = JSON.parse(require('fs').readFileSync(process.argv[2], 'utf8'));
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({viewport: {width: %d, height: %d}});
  for (const j of jobs) {
    await page.goto('file://' + j.html);
    await page.screenshot({path: j.png});
  }
  await browser.close();
})().catch(e => { console.error(String(e)); process.exit(1); });
""" % (W, H)


def shoot(jobs: list[dict], work: Path) -> None:
    """Photograph every HTML page (jobs: [{html, png}])."""
    manifest, script = work / "jobs.json", work / "shoot.js"
    manifest.write_text(json.dumps(jobs))
    script.write_text(SHOOT_JS)
    env = dict(os.environ)
    root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    if root:
        env["NODE_PATH"] = root + (os.pathsep + env["NODE_PATH"] if env.get("NODE_PATH") else "")
    proc = subprocess.run(["node", str(script), str(manifest)], capture_output=True, text=True, env=env, timeout=1800)
    if proc.returncode != 0:
        raise RuntimeError("could not photograph the pictures: " + (proc.stderr or proc.stdout)[-300:])


# ----------------------------------------------------------------------- sound

def voice_model() -> Path:
    """The Piper voice to speak with; the default one is fetched once."""
    named = os.environ.get("PIPER_VOICE")
    if named:
        return Path(named)
    VOICE_DIR.mkdir(parents=True, exist_ok=True)
    model = VOICE_DIR / f"{VOICE_NAME}.onnx"
    for f in (model, Path(str(model) + ".json")):
        if not f.exists() or f.stat().st_size == 0:
            urllib.request.urlretrieve(VOICE_URL + f.name, f)
    return model


def speak(text: str, wav: Path, model: Path, pace: str = PACE, pause: str = PAUSE) -> float:
    """Speak `text` into `wav`; its length in seconds."""
    proc = subprocess.run([sys.executable, "-m", "piper", "-m", str(model), "-f", str(wav), "--length-scale", str(pace),
                           "--sentence-silence", str(pause)],
                          input=text,
                          capture_output=True, text=True, timeout=900)
    if proc.returncode != 0 or not wav.exists():
        raise RuntimeError("the voice failed: " + (proc.stderr or "")[-300:])
    with wave.open(str(wav)) as w:
        return w.getnframes() / w.getframerate()


def spoken_text(text: str) -> str:
    """Narration as the voice should say it: symbols it would stumble on, in words."""
    text = text.replace("₹", "rupees ").replace("%", " percent").replace("&", " and ")
    text = re.sub(r"\s*[—–]\s*", ", ", text)
    return re.sub(r"\s+", " ", text).strip()


def join_audio(parts: list[tuple[Path | None, float]], out: Path, rate: int = 22050) -> None:
    """One sound track: each part's wav (or silence) padded to its exact length."""
    with wave.open(str(out), "wb") as o:
        o.setnchannels(1)
        o.setsampwidth(2)
        o.setframerate(rate)
        for wav, seconds in parts:
            want = int(round(seconds * rate))
            data = b""
            if wav is not None:
                with wave.open(str(wav)) as w:
                    if (w.getframerate(), w.getnchannels(), w.getsampwidth()) != (rate, 1, 2):
                        raise RuntimeError(f"{wav.name} is not {rate} Hz mono 16-bit")
                    data = w.readframes(w.getnframes())
            data = data[:want * 2] + b"\x00\x00" * max(0, want - len(data) // 2)
            o.writeframes(data)


# -------------------------------------------------------------------- subtitles

def _clock(t: float) -> str:
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def subtitles(timed: list[tuple[str, float, float]]) -> str:
    """SubRip text: each scene's narration split into sentences, each given
    a share of the scene's time in proportion to its length."""
    out, n = [], 1
    for text, start, length in timed:
        sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]
        total = sum(len(s) for s in sentences) or 1
        t = start
        for s in sentences:
            d = length * len(s) / total
            out.append(f"{n}\n{_clock(t)} --> {_clock(t + d)}\n{s}\n")
            t += d
            n += 1
    return "\n".join(out)


# ------------------------------------------------------------------------ build

def storyboards(tech_dir: Path) -> list[Path]:
    """The storyboards of a technology folder, in order: `video/storyboard.json`
    or, for a series of shorter videos, `video/storyboard_1_….json`, `_2_…`."""
    return sorted((tech_dir / "video").glob("storyboard*.json"))


def build(tech_dir: Path, voice: bool = True, note=print) -> dict:
    """Render every storyboard in <tech_dir>/video. Returns what was made."""
    boards = storyboards(tech_dir)
    if not boards:
        raise FileNotFoundError(f"no storyboard in {tech_dir / 'video'}")
    made = [build_one(tech_dir, b, voice, note) for b in boards]
    return {"video": made[0]["video"], "videos": made, "minutes": round(sum(m["minutes"] for m in made), 2),
            "scenes": sum(m["scenes"] for m in made), "pictures": sum(m["pictures"] for m in made), "voice": bool(voice)}


def name_of(sb: dict) -> str:
    return re.sub(r"[^a-z0-9]+", "_", sb["title"].lower()).strip("_")


def build_one(tech_dir: Path, board: Path, voice: bool = True, note=print) -> dict:
    """Render one storyboard: <title>.mp4, .srt, .narration.md, .cover.png."""
    vdir = tech_dir / "video"
    sb = json.loads(board.read_text())
    bad = validate(sb)
    if bad:
        raise ValueError(f"the storyboard {board.name} cannot be rendered:\n- " + "\n- ".join(bad))
    for tool in ("ffmpeg", "node"):
        if not shutil.which(tool):
            raise RuntimeError(f"{tool} is not installed")
    name = name_of(sb)
    work = Path(tempfile.mkdtemp(prefix="category_video_"))
    try:
        model = voice_model() if voice else None
        jobs, shots, audio, timed, clock = [], [], [], [], 0.0
        tail = float(sb.get("tail", TAIL))
        for i, scene in enumerate(sb["scenes"]):
            if voice:
                wav = work / f"s{i:03d}.wav"
                length = speak(spoken_text(scene["narration"]), wav, model, sb.get("pace", PACE), sb.get("pause", PAUSE)) + tail
            else:
                wav, length = None, max(4.0, len(re.findall(r"\w+", scene["narration"])) / WORDS_PER_SECOND) + tail
            n = steps_of(scene)
            # the first picture gets a little less, the last holds through the tail
            lead = min(1.2, length / (n + 1)) if n > 1 else length
            each = (length - lead) / (n - 1) if n > 1 else 0.0
            for step in range(n):
                h, p = work / f"s{i:03d}_{step:02d}.html", work / f"s{i:03d}_{step:02d}.png"
                h.write_text(page(sb, scene, i, step), encoding="utf-8")
                jobs.append({"html": str(h), "png": str(p)})
                shots.append((p, lead if step == 0 else each))
            audio.append((wav, length))
            timed.append((scene["narration"], clock, length - tail))
            clock += length
            note(f"[video] scene {i + 1}/{len(sb['scenes'])}: {scene['title']} — {length:.1f}s, {n} picture(s)")
        shoot(jobs, work)
        listing = work / "pictures.txt"
        listing.write_text("".join(f"file '{p}'\nduration {d:.3f}\n" for p, d in shots) + f"file '{shots[-1][0]}'\n")
        track = work / "track.wav"
        rate = 22050
        if voice:
            with wave.open(str(audio[0][0])) as w:
                rate = w.getframerate()
        join_audio(audio, track, rate)
        out = vdir / f"{name}.mp4"
        proc = subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(listing), "-i", str(track),
             "-vf", f"fps={FPS},format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-tune", "stillimage", "-crf", "24",
             "-c:a", "aac", "-b:a", "96k", "-shortest", "-movflags", "+faststart", str(out)],
            capture_output=True, text=True, timeout=3600)
        if proc.returncode != 0:
            raise RuntimeError("ffmpeg failed: " + proc.stderr[-400:])
        (vdir / f"{name}.srt").write_text(subtitles(timed), encoding="utf-8")
        script = [f"# {sb['title']} — the narration", "",
                  f"*{len(sb['scenes'])} scenes, {clock / 60:.1f} minutes. Spoken by a text-to-speech voice running on "
                  f"this machine; the pictures are built from `{board.name}`.*" if voice else
                  f"*{len(sb['scenes'])} scenes, {clock / 60:.1f} minutes, captions only.*", ""]
        t = 0.0
        for scene, (_w, length) in zip(sb["scenes"], audio):
            script += [f"## {int(t // 60)}:{int(t % 60):02d} — {scene['title']}", "", scene["narration"].strip(), ""]
            t += length
        (vdir / f"{name}.narration.md").write_text("\n".join(script), encoding="utf-8")
        shutil.copy(shots[0][0], vdir / f"{name}.cover.png")
        return {"video": out, "minutes": round(clock / 60, 2), "scenes": len(sb["scenes"]), "pictures": len(shots),
                "voice": bool(voice)}
    finally:
        shutil.rmtree(work, ignore_errors=True)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("technology_dir")
    ap.add_argument("--no-voice", action="store_true")
    a = ap.parse_args()
    res = build(Path(a.technology_dir), voice=not a.no_voice, note=lambda m: print(m, file=sys.stderr))
    for v in res["videos"]:
        print(f"wrote {v['video']} — {v['minutes']} minutes, {v['scenes']} scenes, {v['pictures']} pictures")


if __name__ == "__main__":
    main()
