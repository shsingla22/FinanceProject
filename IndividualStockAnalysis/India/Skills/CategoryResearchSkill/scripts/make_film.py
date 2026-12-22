"""
make_film.py — a cinematic explainer: real footage, large type, a narrator, music.

  python3 make_film.py <film.json> [--out DIR] [--work DIR] [--proof]   # --proof: one still per shot, to check first

make_video.py makes narrated slides; this makes a film. The film file lists
shots. Each shot has a clip (full-screen footage), the lines spoken over it,
and one overlay that animates on top:

  none       footage and captions only
  stamp      a small clock or label             {"text", "sub"}
  statement  one or two big lines               {"l1", "l2", "at"}      l2 is amber
  title      the film's title card              {"l1", "l2", "sub"}
  number     a figure that counts               {"from", "to", "pre", "post", "label", "source"}
  switch     one figure replaced by another     {"a", "a_label", "b", "b_label", "at", "source"}
  steps      three named steps, one lit         {"items", "on"}
  company    a company tag and its fact card    {"name", "does", "fact", "fact_label", "watch"}
  split      a hundred blocks, some lit         {"lit", "l1", "l2", "note"}
  end        the closing card                   {"l1", "l2", "items"}
  chapter    a chapter opening                  {"n", "l1", "l2"}
  list       points, one per spoken line        {"head", "items", "first"}   first = line of the first point
  layer      one layer of many                  {"n", "of", "name", "ask", "points", "first"}
  event      a moment in a timeline             {"time", "what", "result", "good": true|false|null, "at"}
  bars       a bar per item                     {"head", "items": [{"label", "value", "text"}], "per_line", "first"}

A line is a string, or {"text": what the caption shows, "say": what the voice
says} for names the voice would misread. "at" is the number of the line at
which a second element appears (0 is the first).

Footage and music are fetched from the addresses in the film file into the work
folder and are not stored in the repository. Use only clips whose licence
allows it, and record each in "credits". The voice is Kokoro, which runs on
this machine. Needs: ffmpeg, node with playwright, pip install kokoro-onnx.
"""
from __future__ import annotations
import argparse, hashlib, inspect, json, os, re, subprocess, sys, urllib.request, wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
W, H, FPS, RATE = 1920, 1080, 25, 24000
LOOK = "eq=contrast=1.08:saturation=0.78:brightness=-0.05:gamma=0.9"
KINDS = ("none", "stamp", "statement", "title", "number", "switch", "steps", "company", "split", "end", "chapter", "list", "layer", "event", "bars")
VOICE_URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
VOICE_DIR = Path(os.environ.get("KOKORO_DIR") or Path.home() / ".cache/category_research/kokoro")
AGENT = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) ExplainerFilmBuilder/1.0"}


def aloud(text, names=None):
    """Money, percentages and years as a person would say them; then the names the voice misreads."""
    n = r"(\d[\d,]*(?:\.\d+)?)"; big = r"((?: (?:crore|lakh|million|billion))?)"
    text = re.sub(rf"₹{n}{big}", r"\1\2 rupees", text); text = re.sub(rf"US\${n}{big}", r"\1\2 dollars", text)
    text = re.sub(rf"£{n}{big}", r"\1\2 pounds", text); text = re.sub(rf"{n}%", r"\1 percent", text)
    text = re.sub(r"(?<=\d),(?=\d)", "", text); text = re.sub(r"\b20([1-9]\d)\b", r"twenty \1", text)
    for a, b in (names or {}).items(): text = text.replace(a, b)
    return text


def spoken(line, names=None): return line["say"] if isinstance(line, dict) and "say" in line else aloud(shown(line), names)
def shown(line): return line if isinstance(line, str) else line["text"]


def check(film):
    """Everything wrong with a film file, in words; empty when it can be made."""
    bad = [f"the film has no {k}" for k in ("title", "voice", "clips", "shots", "music") if not film.get(k)]
    for n, s in enumerate(film.get("shots") or [], 1):
        kind = (s.get("overlay") or {}).get("type", "none")
        if kind not in KINDS: bad.append(f"shot {n}: unknown overlay '{kind}'")
        if s.get("clip") not in (film.get("clips") or {}): bad.append(f"shot {n}: clip '{s.get('clip')}' is not listed in clips")
        if not s.get("lines"): bad.append(f"shot {n}: nothing is spoken")
        for c in s.get("cuts", []):
            if c.get("clip") not in (film.get("clips") or {}): bad.append(f"shot {n}: cut to '{c.get('clip')}', which is not listed in clips")
            if not 0 < c.get("line", 0) < len(s.get("lines") or []): bad.append(f"shot {n}: a cut must name one of its later lines")
        o = s.get("overlay") or {}
        for key in ("at", "at2", "watch_at", "first"):
            if s.get("lines") and not 0 <= o.get(key, 0) < len(s["lines"]): bad.append(f"shot {n}: '{key}' {o[key]} is past its last line")
        if film.get("music") and not 0 <= s.get("music", 0) < len(tracks(film)): bad.append(f"shot {n}: there is no music {s['music']}")
    for name, c in (film.get("clips") or {}).items():
        if not c.get("licence"): bad.append(f"clip '{name}' has no licence recorded")
    return bad


def timeline(film, lengths):
    """When every shot and line starts. lengths[i][j] = seconds line j of shot i takes to say."""
    t, out = 0.0, []
    for s, ls in zip(film["shots"], lengths):
        lead, gap, tail = s.get("lead", .35), s.get("gap", film.get("gap", .38)), s.get("tail", .55)
        u, lines = lead, []
        for i, d in enumerate(ls):
            lines.append([round(u, 3), round(u + d, 3)]); u += d + (gap if i < len(ls) - 1 else 0)
        frames = round((u + tail) * FPS)
        out.append({"start": round(t, 3), "frames": frames, "lines": lines}); t += frames / FPS
    return out


def fetch(url, path):
    if path.exists() and path.stat().st_size: return path
    path.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=120) as r: data = r.read()
    path.write_bytes(data); return path


def speak(film, work):
    import numpy as np
    d = work / "voice"; d.mkdir(parents=True, exist_ok=True)
    todo, table = [], []
    for s in film["shots"]:
        row = []
        for l in s["lines"]:
            key = hashlib.md5(f"{film['voice']}|{film.get('speed', 1)}|{spoken(l, film.get('names'))}".encode()).hexdigest()[:16]
            p = d / f"{key}.npy"; row.append(p)
            if not p.exists(): todo.append((spoken(l, film.get('names')), p))
        table.append(row)
    if todo:
        from kokoro_onnx import Kokoro
        k = Kokoro(str(fetch(VOICE_URL + "kokoro-v1.0.onnx", VOICE_DIR / "kokoro-v1.0.onnx")),
                   str(fetch(VOICE_URL + "voices-v1.0.bin", VOICE_DIR / "voices-v1.0.bin")))
        lang = "en-gb" if film["voice"].startswith("b") else "en-us"
        for text, p in todo:
            x, rate = k.create(text, voice=film["voice"], speed=film.get("speed", 1), lang=lang); assert rate == RATE
            loud = np.where(np.abs(x) > .01)[0]
            if len(loud): x = x[max(0, loud[0] - 600): loud[-1] + 2400]     # trim silence so that pauses are ours
            np.save(p, x.astype("float32"))
    return [[np.load(p) for p in row] for row in table]


def boom(np, big=True):
    t = np.arange(int(RATE * 2.2)) / RATE
    f = 46 + 50 * np.exp(-t * 9)
    x = np.sin(2 * np.pi * np.cumsum(f) / RATE) * np.exp(-t * (2.2 if big else 4))
    return x * (.55 if big else .3)


def rise(np, secs=1.1):
    n = int(RATE * secs); x = np.random.default_rng(3).normal(size=n)
    k = np.ones(24) / 24; x = np.convolve(x, k, "same")
    return x * np.linspace(0, 1, n) ** 3 * .35


def tracks(film): return film["music"] if isinstance(film["music"], list) else [film["music"]]


def sections(film, plan):
    """(track, seconds) for each run of shots that share a piece of music; a shot's "music" switches it from there on."""
    out, now = [], 0
    for s, p in zip(film["shots"], plan):
        new = s.get("music", now)
        if out and new == now: out[-1][1] += p["frames"] / FPS
        else: out.append([new, p["frames"] / FPS])
        now = new
    return out


def music_bed(film, plan, work):
    parts, ts = [], tracks(film)
    for k, (n, secs) in enumerate(sections(film, plan)):
        src, out = fetch(ts[n]["url"], work / "music" / Path(ts[n]["url"]).name), work / f"bed_{k}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-i", src, "-t", f"{secs:.3f}", "-af",
            f"loudnorm=I={ts[n].get('level', -23)}:TP=-6:LRA=9,aresample=48000,afade=t=in:d=1.5,afade=t=out:st={max(0, secs - 2.5):.2f}:d=2.5", "-ac", "2", "-ar", "48000", out], check=True)
        parts.append(out)
    (work / "beds.txt").write_text("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", work / "beds.txt", "-c", "copy", work / "bed.wav"], check=True)
    return work / "bed.wav"


def sound(film, voices, plan, work):
    import numpy as np
    total = plan[-1]["start"] + plan[-1]["frames"] / FPS
    v, fx = np.zeros(int(total * RATE) + RATE * 3), np.zeros(int(total * RATE) + RATE * 3)
    def put(track, x, at):
        i = max(0, int(at * RATE)); track[i:i + len(x)] += x[:len(track) - i]
    for s, row, p in zip(film["shots"], voices, plan):
        for x, (a, _) in zip(row, p["lines"]): put(v, x, p["start"] + a)
        if s.get("hit"):
            at = p["start"] + (p["lines"][s["overlay"].get("at", 0)][0] if s["hit"] == "line" else 0)
            put(fx, boom(np), at); put(fx, rise(np), at - 1.1)
    def save(x, name):
        with wave.open(str(work / name), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
            w.writeframes((np.clip(x[:int(total * RATE)], -1, 1) * 32000).astype("<i2").tobytes())
    save(v, "voice.wav"); save(fx, "fx.wav")
    bed = music_bed(film, plan, work)
    # the music sits low and ducks further whenever the narrator speaks
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", work / "voice.wav", "-i", work / "fx.wav", "-i", bed, "-filter_complex",
        "[0]aresample=48000,highpass=f=70,equalizer=f=160:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,"
        "loudnorm=I=-17:TP=-2,aresample=48000,asplit=2[v][key];"
        "[2]aresample=48000[m];[m][key]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=700[d];[1]aresample=48000[f];"
        "[v][d][f]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.9:level=false,aformat=channel_layouts=stereo[o]",
        "-map", "[o]", "-t", f"{total:.3f}", "-ar", "48000", work / "sound.wav"], check=True)
    return work / "sound.wav"


def pieces(s, p):
    """The clips that fill a shot, each with its frames: the shot's own clip, then each of its "cuts" from the start of a line."""
    out = [dict(clip=s["clip"], start=0, **{k: s[k] for k in ("from", "shift", "look") if k in s})]
    for c in s.get("cuts", []): out.append(dict(c, start=round((p["lines"][c["line"]][0] - .15) * FPS)))
    for a, b in zip(out, out[1:] + [{"start": p["frames"]}]): a["frames"] = b["start"] - a["start"]
    return out


def clips_of(film): return {c for s in film["shots"] for c in [s["clip"]] + [x["clip"] for x in s.get("cuts", [])]}


def render_shot(film, i, plan, work, folder):
    s, p = film["shots"][i], plan[i]
    zoom, secs, given, chain, names = s.get("zoom", .05), p["frames"] / FPS, [], [], ""
    for k, c in enumerate(pieces(s, p)):
        clip, need = folder[c["clip"]], c["frames"] / FPS + .2
        have = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", clip]))
        ss = min(c.get("from", 0), max(0, have - need))
        slow = max(1.0, need / max(.1, have - ss - .1))      # a clip that is too short is played slower, never frozen
        x = int(W * c.get("shift", 0))                       # slides the picture right, for a clip whose subject sits under the type
        slide = f"pad={W + x}:{H}:{x}:0:black,crop={W}:{H}:0:0," if x else ""
        look = c.get("look", film.get("look", LOOK))
        given += ["-ss", f"{ss:.2f}", "-i", clip]; names += f"[c{k}]"
        chain.append(f"[{k}:v]setpts={slow:.4f}*(PTS-STARTPTS),fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,{slide}{look},"
                     f"tpad=stop_mode=clone:stop_duration=1,trim=end_frame={c['frames']},setpts=PTS-STARTPTS,format=yuv420p[c{k}]")
    out, n = work / f"shot_{i:02d}.mp4", len(chain)
    grow = f"1+{zoom}*t/{secs:.3f}"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *given, "-framerate", str(FPS), "-i", work / f"ov_{i:02d}" / "%05d.png", "-filter_complex",
        ";".join(chain) + f";{names}concat=n={n}:v=1:a=0,hqdn3d=1.5:1.5:4:4,"
        f"scale=w='trunc({W}*({grow})/2)*2':h='trunc({H}*({grow})/2)*2':eval=frame,crop={W}:{H},format=gbrp[b];"
        f"[b][{n}:v]overlay=0:0:format=gbrp:shortest=0,fade=t=in:d={s.get('fade', .12)},format=yuv420p[o]",
        "-map", "[o]", "-an", "-frames:v", str(p["frames"]), "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-threads", "1", out], check=True)
    return out


def srt(film, plan):
    def f(x): ms = round(x * 1000); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    rows = [(p["start"] + a, p["start"] + b, shown(l)) for s, p in zip(film["shots"], plan) for l, (a, b) in zip(s["lines"], p["lines"])]
    return "\n".join(f"{n}\n{f(a)} --> {f(b)}\n{t}\n" for n, (a, b, t) in enumerate(rows, 1))


def talk_track(film, plan):
    """The script for a person to read: every line with its time in the film and what is on screen."""
    clock = lambda s: f"{int(s) // 60}:{int(s) % 60:02d}"
    total, words = plan[-1]["start"] + plan[-1]["frames"] / FPS, sum(len(shown(l).split()) for s in film["shots"] for l in s["lines"])
    out = [f"# {film['title']} — talk track", f"**Length {clock(total)} · about {words:,} words · {len(film['shots'])} shots**",
        "## How to record", "\n".join([
        "- Each heading gives the shot's start and end in the film. Each line gives the moment the present voice begins it.",
        "- Speak at your own pace. The picture can be re-timed to your recording, so do not rush to match the clock.",
        "- Leave a second of silence between shots. If you slip, pause and say the whole line again.",
        "- Change any wording that does not sound like you, but keep the figures and company names as written: they were checked against the sources.",
        "- Record in a quiet room with soft furnishings, a hand's width from the microphone, with no music. WAV is best; a phone's voice memo also works.",
        "- One file per part is easiest. Record the first part and listen back before doing the rest."]), "---", "## Opening"]
    for n, (s, p) in enumerate(zip(film["shots"], plan), 1):
        o = s.get("overlay") or {}
        if o.get("type") == "chapter": out.append(f"---\n\n## Part {o['n']}: {o['l1']} {o.get('l2', '')}".rstrip())
        see = o.get("name") or " ".join(str(o[k]) for k in ("text", "time", "head", "kicker", "l1", "l2", "a", "b", "what") if o.get(k)) or (f"{o.get('pre', '')}{o['to']}{o.get('post', '')}" if "to" in o else "") or ", ".join(x["title"] for x in o.get("items", []) if isinstance(x, dict) and "title" in x)
        out.append(f"### Shot {n} · {clock(p['start'])}–{clock(p['start'] + p['frames'] / FPS)}" + (f" · on screen: {see}" if see else ""))
        out += [f"`{clock(p['start'] + at[0])}`  {shown(l)}" for l, at in zip(s["lines"], p["lines"])]
    return "\n\n".join(out) + "\n"


def credits(film):
    rows = [f"| {n} | {c.get('title', '')} | {c['licence']} | {c.get('page', c['url'])} |" for n, c in film["clips"].items()]
    return (f"# {film['title']} — footage, music and sources\n\n*The footage is stock film used as illustration. It does not show the companies named, their staff or their customers.*\n\n"
            "| Clip | What it shows | Licence | From |\n|---|---|---|---|\n" + "\n".join(rows) +
            "\n\n" + "\n".join(f"Music: {m.get('title', '')} — {m.get('licence', '')} — {m['url']}  " for m in tracks(film)) + "\n\n## Where the facts come from\n\n" + "\n".join(f"- {x}" for x in film.get("sources", [])) + "\n")


def make(path, out, work, proof=False):
    film = json.loads(path.read_text()); bad = check(film)
    if bad: raise SystemExit("the film cannot be made:\n  " + "\n  ".join(bad))
    work.mkdir(parents=True, exist_ok=True); out.mkdir(parents=True, exist_ok=True)
    voices = speak(film, work); plan = timeline(film, [[len(x) / RATE for x in r] for r in voices])
    print(f"{len(plan)} shots, {plan[-1]['start'] + plan[-1]['frames'] / FPS:.1f} seconds", flush=True)
    used = clips_of(film)
    folder = {n: fetch(film["clips"][n]["url"], work / "clips" / f"{n}.mp4") for n in used}
    (work / "job.json").write_text(json.dumps({"film": film, "plan": plan, "captions": [[shown(l) for l in s["lines"]] for s in film["shots"]], "work": str(work), "fps": FPS}))
    if proof:                                                # one still per shot, to look over before the long render
        subprocess.run(["node", HERE / "film_overlay.js", work / "job.json", "0", "1", "proof"], check=True)
        parts = [(i, c) for i, (s, p) in enumerate(zip(film["shots"], plan)) for c in pieces(s, p)]
        def still(n):
            i, c = parts[n]; x = int(W * c.get("shift", 0))
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(c.get("from", 0) + 1), "-i", folder[c["clip"]], "-i", work / "proof" / f"{i:03d}.png", "-filter_complex",
                f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},pad={W + x}:{H}:{x}:0:black,crop={W}:{H}:0:0,{c.get('look', film.get('look', LOOK))}[b];[b][1:v]overlay=0:0,scale=640:-1",
                "-frames:v", "1", work / "proof" / f"still_{n:03d}.png"], check=True)
        with ThreadPoolExecutor(4) as ex: list(ex.map(still, range(len(parts))))
        for i, c in parts:                                   # a clip stretched too far looks like slow motion
            have = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", folder[c["clip"]]]))
            if c["frames"] / FPS > have * 1.3: print(f"shot {i + 1}: '{c['clip']}' is {have:.0f} s but must fill {c['frames'] / FPS:.0f} s")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "1", "-i", work / "proof" / "still_%03d.png", "-vf", "tile=5x5", work / "proof" / "sheet_%d.jpg"], check=True)
        print("proof sheets in", work / "proof"); return None
    # a shot whose words, timing and settings have not changed since the last run is kept
    code = (HERE / "film_overlay.js").read_text() + inspect.getsource(render_shot) + inspect.getsource(pieces)
    marks = [hashlib.md5(json.dumps([s, p["frames"], p["lines"], [film["clips"][c["clip"]]["url"] for c in pieces(s, p)], film.get("mark"), film.get("look"), code]).encode()).hexdigest() for s, p in zip(film["shots"], plan)]
    kept = [work / f"kept_{m}.mp4" for m in marks]; todo = [i for i, k in enumerate(kept) if not k.exists()]
    print(f"{len(todo)} shots to draw", flush=True)
    job = json.loads((work / "job.json").read_text()); job["todo"] = todo; (work / "job.json").write_text(json.dumps(job))
    jobs = min(4, os.cpu_count() or 1)
    with ThreadPoolExecutor(jobs) as ex:
        list(ex.map(lambda k: subprocess.run(["node", HERE / "film_overlay.js", work / "job.json", str(k), str(jobs)], check=True), range(jobs)))
    print("overlays drawn", flush=True)
    with ThreadPoolExecutor(jobs) as ex: list(ex.map(lambda i: render_shot(film, i, plan, work, folder).replace(kept[i]), todo))
    print("shots made", flush=True)
    (work / "list.txt").write_text("".join(f"file '{p}'\n" for p in kept))
    audio, name = sound(film, voices, plan, work), path.stem
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", work / "list.txt", "-i", audio, "-map", "0:v", "-map", "1:a",
        "-c:v", "libx264", "-preset", "medium", "-crf", str(film.get("crf", 21)), "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out / f"{name}.mp4"], check=True)
    (out / f"{name}.srt").write_text(srt(film, plan)); (out / f"{name}.credits.md").write_text(credits(film)); (out / f"{name}.talk_track.md").write_text(talk_track(film, plan))
    print("made", out / f"{name}.mp4"); return out / f"{name}.mp4"


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("film", type=Path); a.add_argument("--out", type=Path); a.add_argument("--work", type=Path, default=Path.home() / ".cache/category_research/film")
    a.add_argument("--proof", action="store_true", help="only draw one still per shot"); a = a.parse_args(); make(a.film, a.out or a.film.parent, a.work, a.proof)
