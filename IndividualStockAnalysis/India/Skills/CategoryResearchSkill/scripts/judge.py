"""
judge.py — one cached, strict-JSON question to the reading model.

The sweep finds passages; the judge reads them and decides. Every answer
is cached under a stamp of the question, so a re-run asks only what
changed. The model is `CATEGORY_JUDGE_MODEL` (else `ANALYST_MODEL`, else
the default below), run through the `claude` CLI; no key is stored here.
The cache file is `.judge_cache.json` in the skill's folder
(`CATEGORY_JUDGE_CACHE` names another). One run at a time writes it: two
runs at once would each rewrite the whole file.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import threading
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = Path(os.environ.get("CATEGORY_JUDGE_CACHE") or HERE.parent / ".judge_cache.json")
MODEL = os.environ.get("CATEGORY_JUDGE_MODEL") or os.environ.get("ANALYST_MODEL") or "claude-opus-5"
TIMEOUT = 900
_LOCK = threading.Lock()
_MEM: dict | None = None


def available() -> bool:
    return shutil.which("claude") is not None


def _cache() -> dict:
    global _MEM
    if _MEM is None:
        try:
            _MEM = json.loads(CACHE.read_text()) if CACHE.exists() else {}
        except json.JSONDecodeError:
            _MEM = {}
    return _MEM


def parse_json(out: str) -> dict | None:
    """The first complete JSON object in the answer, tolerant of code
    fences, prose around it and trailing commas; None when there is none."""
    text = re.sub(r"```(?:json)?", "", out or "")
    dec = json.JSONDecoder()
    for m in re.finditer(r"\{", text):
        chunk = text[m.start():]
        for cand in (chunk, re.sub(r",\s*([}\]])", r"\1", chunk)):
            try:
                obj, _ = dec.raw_decode(cand)
            except json.JSONDecodeError:
                continue
            if isinstance(obj, dict) and obj:
                return obj
    return None


def stamp_of(*parts: str) -> str:
    return hashlib.md5(("\x1f".join(parts) + MODEL).encode("utf-8", "replace")).hexdigest()


def _call(prompt: str) -> str:
    proc = subprocess.run(["claude", "-p", "--model", MODEL], input=prompt, capture_output=True, text=True,
                          timeout=TIMEOUT)
    if proc.returncode != 0:
        raise RuntimeError((proc.stderr or proc.stdout or "")[-200:])
    return proc.stdout


def ask(key: str, stamp: str, prompt: str, allow_ai: bool = True, runner=None,
        require: tuple[str, ...] = ()) -> dict:
    """{'status': 'cached' | 'judged' | 'not assessed' | 'judge failed: …', **answer}.
    `runner(prompt) -> str` replaces the CLI (tests). A malformed answer,
    or one missing a required key, is asked once more."""
    with _LOCK:
        hit = _cache().get(key) or {}
    if hit.get("stamp") == stamp and all(k in hit.get("answer", {}) for k in require):
        return {**hit["answer"], "status": "cached"}
    if not allow_ai or (runner is None and not available()):
        return {"status": "not assessed"}
    answer = None
    for attempt in range(2):
        q = prompt if attempt == 0 else (
            prompt + "\n\nYour previous answer was not valid JSON. Reply with ONE JSON object only — no prose, "
                     "no code fence, every string properly escaped.")
        try:
            out = runner(q) if runner is not None else _call(q)
        except Exception as e:                              # noqa: BLE001
            return {"status": f"judge failed: {str(e)[-160:]}"}
        answer = parse_json(out)
        if answer is not None and all(k in answer for k in require):
            break
        answer = None
    if answer is None:
        return {"status": "judge failed: no valid JSON"}
    if runner is None:
        answer["_model"] = MODEL
        with _LOCK:
            cache = _cache()
            cache[key] = {"stamp": stamp, "answer": answer}
            tmp = CACHE.with_suffix(".json.tmp")
            tmp.write_text(json.dumps(cache, indent=1, ensure_ascii=False, sort_keys=True))
            tmp.replace(CACHE)
    return {**answer, "status": "judged"}


def ok(res: dict | None) -> bool:
    return bool(res) and res.get("status") in ("judged", "cached")
