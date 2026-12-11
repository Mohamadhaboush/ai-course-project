"""Send every case to every model in both languages and keep the raw, unedited responses.

Usage:
  python src/run_models.py --list-models     # show models available with your key
  python src/run_models.py --pilot           # 10 cases (one per hop count)
  python src/run_models.py                   # all 50 cases

Needs the GROQ_API_KEY environment variable. Uses only the Python standard library.
Already finished requests are skipped, so the script can be re-run after an interruption.
Output: results/raw/<run>/<model>__<lang>.jsonl
"""

import argparse
import http.client
import json
import os
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.groq.com/openai/v1"
PILOT_INDEXES = list(range(0, 50, 5))   # the first case of each hop count (1-10)


def api_key():
    key = os.environ.get("GROQ_API_KEY")
    if not key and os.name == "nt":            # set with setx but shell not restarted
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
                key = winreg.QueryValueEx(k, "GROQ_API_KEY")[0]
        except OSError:
            key = None
    if not key:
        raise SystemExit("GROQ_API_KEY is not set.")
    return key


def request(path, body=None):
    req = urllib.request.Request(
        API + path,
        data=json.dumps(body).encode() if body is not None else None,
        headers={
            "Authorization": f"Bearer {api_key()}",
            "Content-Type": "application/json",
            "User-Agent": "course-project-runner",
        },
        method="POST" if body is not None else "GET",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read().decode())


def ask(model_cfg, prompt, settings):
    body = {
        "model": model_cfg["id"],
        "messages": [{"role": "user", "content": prompt}],
        "temperature": settings["temperature"],
        "max_tokens": settings["max_tokens"],
        **model_cfg.get("extra", {}),
    }
    for attempt in range(8):
        try:
            return request("/chat/completions", body)
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503):
                wait = float(e.headers.get("retry-after") or 0) or 5 * (attempt + 1)
                print(f"  HTTP {e.code}, waiting {wait:.0f}s")
                time.sleep(wait)
                continue
            raise SystemExit(f"HTTP {e.code}: {e.read().decode()[:500]}")
        except (urllib.error.URLError, TimeoutError, ConnectionError,
                http.client.HTTPException) as e:
            print(f"  network error {e}, retrying")
            time.sleep(10)
    raise SystemExit("too many failed attempts")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pilot", action="store_true")
    ap.add_argument("--list-models", action="store_true")
    args = ap.parse_args()

    if args.list_models:
        for m in sorted(request("/models")["data"], key=lambda m: m["id"]):
            print(m["id"])
        return

    config = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
    cases = json.loads((ROOT / "data" / "cases.json").read_text(encoding="utf-8"))
    run = "pilot" if args.pilot else "full"
    if args.pilot:
        cases = [cases[i] for i in PILOT_INDEXES]
    out_dir = ROOT / "results" / "raw" / run
    out_dir.mkdir(parents=True, exist_ok=True)

    for model in config["models"]:
        for lang in ("tr", "en"):
            path = out_dir / f"{model['name']}__{lang}.jsonl"
            done = set()
            if path.exists():
                done = {json.loads(l)["id"] for l in path.read_text(encoding="utf-8").splitlines() if l}
            todo = [c for c in cases if c["id"] not in done]
            print(f"{model['name']} [{lang}]: {len(todo)} to run")
            for c in todo:
                prompt = c[f"prompt_{lang}"]
                resp = ask(model, prompt, config["settings"])
                choice = resp["choices"][0]
                record = {
                    "id": c["id"],
                    "model": model["name"],
                    "model_id": model["id"],
                    "returned_model": resp.get("model"),
                    "lang": lang,
                    "prompt": prompt,
                    "response": choice["message"].get("content"),
                    "finish_reason": choice.get("finish_reason"),
                    "usage": resp.get("usage"),
                    "time_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                }
                with open(path, "a", encoding="utf-8") as fh:
                    fh.write(json.dumps(record, ensure_ascii=False) + "\n")
                time.sleep(config["settings"]["delay_seconds"])


if __name__ == "__main__":
    main()
