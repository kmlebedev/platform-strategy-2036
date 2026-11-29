#!/usr/bin/env python3
"""Run the Russian-text and 1C benchmark against GigaChat 4 via Cloud.ru.

Requires CLOUDRU_API_KEY in the environment. The endpoint is OpenAI-compatible:
https://foundation-models.api.cloud.ru/v1

Usage:
  python3 benchmarks/run.py --list-models
  python3 benchmarks/run.py --dry-run
  python3 benchmarks/run.py --model GigaChat/GigaChat-4-708B-A41 --limit 3
  python3 benchmarks/run.py --only qa
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

BASE = os.environ.get("CLOUDRU_BASE_URL", "https://foundation-models.api.cloud.ru/v1")
KEY = os.environ.get("CLOUDRU_API_KEY", "")
DATA = Path(__file__).parent / "data"
RESULTS = Path(__file__).parent / "results"


def load_jsonl(name):
    path = DATA / name
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def api(path, payload=None, method="GET", timeout=90):
    if not KEY:
        raise SystemExit("CLOUDRU_API_KEY is not set")
    data = None if payload is None else json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(BASE + path, data=data, method=method)
    req.add_header("Authorization", "Bearer " + KEY)
    req.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def chat(model, messages, max_tokens=256, temperature=0.0, retries=2):
    payload = {
        "model": model,
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": temperature,
        "stream": False,
    }
    last = None
    for attempt in range(retries):
        started = time.time()
        try:
            body = api("/chat/completions", payload, method="POST")
            elapsed = time.time() - started
            choice = (body.get("choices") or [{}])[0]
            text = (choice.get("message") or {}).get("content") or ""
            usage = body.get("usage") or {}
            return {
                "ok": True,
                "text": text,
                "usage": usage,
                "latency_s": round(elapsed, 3),
                "model": body.get("model", model),
            }
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}: {e.read().decode('utf-8', errors='ignore')[:500]}"
        except Exception as e:  # noqa: BLE001
            last = f"{type(e).__name__}: {e}"
        time.sleep(2 + attempt * 3)
    return {"ok": False, "error": last, "usage": {}, "latency_s": None}


def norm(s):
    s = (s or "").lower().replace("ё", "е")
    s = re.sub(r"[^a-zа-я0-9,.:%\-\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def run_tokens(model, corpus):
    rows = []
    baseline = chat(model, [{"role": "user", "content": "ОК"}], max_tokens=1)
    base_tokens = (baseline.get("usage") or {}).get("prompt_tokens", 0)
    for item in corpus:
        messages = [
            {"role": "system", "content": "Отвечай одним словом."},
            {"role": "user", "content": item["text"]},
        ]
        res = chat(model, messages, max_tokens=1)
        usage = res.get("usage") or {}
        prompt_tokens = usage.get("prompt_tokens", 0)
        rows.append({
            "id": item["id"],
            "genre": item["genre"],
            "chars": len(item["text"]),
            "words": len(item["text"].split()),
            "prompt_tokens": prompt_tokens,
            "tokens_net": max(0, prompt_tokens - base_tokens) if base_tokens else prompt_tokens,
            "latency_s": res.get("latency_s"),
            "ok": res.get("ok"),
            "error": res.get("error"),
        })
        print(f"  tokens {item['id']}: {prompt_tokens} prompt tokens, {res.get('latency_s')}s", flush=True)
    return {"baseline_tokens": base_tokens, "rows": rows}


def is_correct(expected, answer):
    e, a = norm(expected), norm(answer)
    if e and e in a:
        return True
    tokens = [t for t in e.split() if len(t) > 1]
    return bool(tokens) and all(t in a for t in tokens)


def run_qa(model, qa, corpus, limit=None):
    by_id = {x["id"]: x for x in corpus}
    rows = []
    items = qa[:limit] if limit else qa
    for item in items:
        ctx = by_id[item["corpus"]]["text"]
        messages = [
            {"role": "system", "content": "Отвечай кратко, только ответ. Не объясняй."},
            {"role": "user", "content": f"Текст:\n{ctx}\n\nВопрос: {item['q']}"},
        ]
        res = chat(model, messages, max_tokens=64)
        answer = (res.get("text") or "").strip()
        rows.append({
            "id": item["id"],
            "corpus": item["corpus"],
            "question": item["q"],
            "expected": item["a"],
            "answer": answer,
            "correct": is_correct(item["a"], answer),
            "latency_s": res.get("latency_s"),
            "usage": res.get("usage"),
            "ok": res.get("ok"),
            "error": res.get("error"),
        })
        print(f"  qa {item['id']}: {'OK' if rows[-1]['correct'] else 'FAIL'} — {answer[:80]}", flush=True)
    return rows


def run_1c(model, tasks, limit=None, max_tokens=700):
    global MAX_1C
    MAX_1C = max_tokens
    rows = []
    items = tasks[:limit] if limit else tasks
    for item in items:
        messages = [
            {"role": "system", "content": "Ты — программист 1С. Верни только код или запрос, без пояснений."},
            {"role": "user", "content": item["prompt"]},
        ]
        res = chat(model, messages, max_tokens=MAX_1C, temperature=0.0)
        text = res.get("text") or ""
        low = text.lower()
        must = [bool(re.search(p, text, flags=re.IGNORECASE)) for p in item.get("must", [])]
        must_not = [bool(re.search(p, text, flags=re.IGNORECASE)) for p in item.get("must_not", [])]
        passed = sum(must)
        total = len(must)
        rows.append({
            "id": item["id"],
            "type": item["type"],
            "must": item.get("must", []),
            "must_hit": must,
            "must_not": item.get("must_not", []),
            "must_not_hit": must_not,
            "score": round(passed / total, 3) if total else 0.0,
            "clean": not any(must_not),
            "answer": text,
            "latency_s": res.get("latency_s"),
            "usage": res.get("usage"),
            "ok": res.get("ok"),
            "error": res.get("error"),
        })
        print(f"  1c {item['id']}: {passed}/{total} checks, clean={rows[-1]['clean']}", flush=True)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default=os.environ.get("GIGACHAT_MODEL", "GigaChat/GigaChat-4-708B-A41"))
    ap.add_argument("--only", choices=["tokens", "qa", "1c"], default=None)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--max-tokens-1c", type=int, default=700)
    ap.add_argument("--list-models", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    corpus = load_jsonl("ru_corpus.jsonl")
    qa = load_jsonl("ru_qa.jsonl")
    tasks = load_jsonl("one_c_tasks.jsonl")

    if args.list_models:
        body = api("/models")
        for m in body.get("data", []):
            print(m.get("id"))
        return

    if args.dry_run:
        print(f"corpus: {len(corpus)} texts, {sum(len(x['text']) for x in corpus)} chars")
        print(f"qa: {len(qa)} questions")
        print(f"1c: {len(tasks)} tasks")
        print("dry run ok; CLOUDRU_API_KEY present:", bool(KEY))
        return

    if not KEY:
        raise SystemExit("CLOUDRU_API_KEY is not set. Export it in the shell and rerun.")

    started = datetime.now(timezone.utc).isoformat()
    out = {"model": args.model, "started": started, "base_url": BASE}
    RESULTS.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe = re.sub(r"[^a-zA-Z0-9_.-]+", "_", args.model)
    partial = RESULTS / f"partial_{stamp}_{safe}.json"

    def save_partial():
        partial.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

    if args.only in (None, "tokens"):
        print("Token efficiency", flush=True)
        out["tokens"] = run_tokens(args.model, corpus)
        save_partial()
    if args.only in (None, "qa"):
        print("Russian QA", flush=True)
        out["qa"] = run_qa(args.model, qa, corpus, args.limit)
        save_partial()
    if args.only in (None, "1c"):
        print("1C tasks", flush=True)
        out["1c"] = run_1c(args.model, tasks, args.limit, args.max_tokens_1c)
        save_partial()

    path = RESULTS / f"run_{stamp}_{safe}.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"saved: {path}")


if __name__ == "__main__":
    main()
