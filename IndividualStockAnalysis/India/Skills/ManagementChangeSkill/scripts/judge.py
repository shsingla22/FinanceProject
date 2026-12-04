"""
judge.py — one cached, strict-JSON question to the reading model.

The mechanical read finds candidates; the judge reads the COMPLETE
documents of a company and decides. Every answer is cached under a stamp
of the documents, the model and the prompt version, so a re-run asks only
what changed. When the model refuses for a usage limit and
`MGMT_JUDGE_FALLBACK` names another, that one answers instead; the answer
is cached under the main model's stamp and records `_model`. The model is `MGMT_JUDGE_MODEL`, else the default below, run
through the `claude` CLI; no key is ever stored here.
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
CACHE = HERE.parent / ".judge_cache.json"
MODEL = os.environ.get("MGMT_JUDGE_MODEL", "claude-fable-5-2")
# Asked only when MODEL refuses for a usage limit. The answer is cached under MODEL's stamp, so the
# readings MODEL has already made are kept, and carries `_model` — the model that actually answered.
FALLBACK = os.environ.get("MGMT_JUDGE_FALLBACK", "")
LIMIT_RX = re.compile(r"hit your [^.\n]{0,40}limit|usage limit|rate limit|switch to another model|overloaded", re.I)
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
        try:
            obj, _ = dec.raw_decode(chunk)
        except json.JSONDecodeError:
            try:
                obj, _ = dec.raw_decode(re.sub(r",\s*([}\]])", r"\1", chunk))
            except json.JSONDecodeError:
                continue
        if isinstance(obj, dict) and obj:
            return obj
    return None


def stamp_of(*parts: str) -> str:
    return hashlib.md5(("\x1f".join(parts) + MODEL).encode("utf-8", "replace")).hexdigest()


def _call(model: str, prompt: str) -> tuple[int, str, str]:
    """One question to the reading model through the CLI: (return code, stdout, stderr)."""
    proc = subprocess.run(["claude", "-p", "--model", model], input=prompt, capture_output=True, text=True, timeout=900)
    return proc.returncode, proc.stdout, proc.stderr


def ask(key: str, stamp: str, prompt: str, allow_ai: bool = True, runner=None, require: tuple[str, ...] = ()) -> dict:
    """{'status': 'cached' | 'judged' | 'not assessed' | 'judge failed: …', **answer}.
    A malformed answer is asked once more. `require` names the top-level keys
    the answer must have: when a model's JSON is broken, the first object
    that parses can be an INNER one (an 'incoming' block), and that is a
    malformed answer, not an answer."""
    with _LOCK:
        hit = _cache().get(key) or {}
    if hit.get("stamp") == stamp and all(k in hit.get("answer", {}) for k in require):
        return {**hit["answer"], "status": "cached"}        # the wrapper's status wins over any field of that name in the answer
    if not allow_ai or (runner is None and not available()):
        return {"status": "not assessed", "note": "judge not run — mechanical read only"}
    answer, failure, model = None, "unparseable", MODEL
    for attempt in range(2):
        q = prompt if attempt == 0 else (
            prompt + "\n\nYour previous answer was not valid JSON. Reply with ONE JSON object only — "
                     "no prose before or after it, no code fence, every string value properly escaped.")
        try:
            if runner is not None:
                out = runner(q)
            else:
                code, out, err = _call(model, q)
                said = (err or "") + (out or "")
                if (code != 0 or LIMIT_RX.search((out or "")[:300])) and FALLBACK and model != FALLBACK and LIMIT_RX.search(said):
                    model = FALLBACK                       # the main model is at its limit: the fallback answers
                    code, out, err = _call(model, q)
                    said = (err or "") + (out or "")
                if code != 0:
                    return {"status": f"judge failed: {said[-160:]}"}
        except Exception as e:                             # noqa: BLE001
            return {"status": f"judge failed: {e}"}
        answer = parse_json(out)
        if answer is not None and not all(k in answer for k in require):
            answer = None
        if answer is not None:
            break
        failure = "bad json" if "{" in (out or "") else "unparseable"
    if answer is None:
        return {"status": f"judge failed: {failure}"}
    if runner is None:
        answer["_model"] = model
    with _LOCK:
        cache = _cache()
        cache[key] = {"stamp": stamp, "answer": answer}
        tmp = CACHE.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(cache, indent=1, ensure_ascii=False))
        tmp.replace(CACHE)
    return {**answer, "status": "judged"}


def ok(res: dict | None) -> bool:
    return bool(res) and res.get("status") in ("judged", "cached")
