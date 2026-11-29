#!/usr/bin/env python3
"""Score a benchmark run and write a Markdown report.

Usage:
  python3 benchmarks/score.py                     # latest run
  python3 benchmarks/score.py results/run_....json
"""
import json
import sys
from datetime import datetime
from pathlib import Path

RESULTS = Path(__file__).parent / "results"


def pct(x):
    return f"{100 * x:.1f}%"


def main():
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])
    else:
        runs = sorted(RESULTS.glob("run_*.json"))
        if not runs:
            raise SystemExit("no runs in benchmarks/results")
        path = runs[-1]
    data = json.loads(path.read_text(encoding="utf-8"))
    lines = [f"# Замер: {data.get('model')}", "", f"Файл: `{path.name}`", f"Старт: {data.get('started')}", ""]

    tokens = data.get("tokens")
    if tokens:
        rows = [r for r in tokens["rows"] if r.get("ok")]
        total_chars = sum(r["chars"] for r in rows)
        total_words = sum(r["words"] for r in rows)
        total_tokens = sum(r["tokens_net"] for r in rows)
        lines += [
            "## Токены на русском тексте",
            "",
            f"- Текстов: {len(rows)}",
            f"- Символов: {total_chars:,}".replace(",", " "),
            f"- Слов: {total_words:,}".replace(",", " "),
            f"- Токенов (за вычетом базовой инструкции): {total_tokens:,}".replace(",", " "),
            f"- Токенов на 1000 символов: {1000 * total_tokens / total_chars:.1f}" if total_chars else "",
            f"- Токенов на слово: {total_tokens / total_words:.2f}" if total_words else "",
            "",
            "| Текст | Жанр | Символов | Слов | Токенов | На 1000 символов | На слово |",
            "|---|---|---:|---:|---:|---:|---:|",
        ]
        for r in rows:
            lines.append(
                f"| {r['id']} | {r['genre']} | {r['chars']} | {r['words']} | {r['tokens_net']} | "
                f"{1000 * r['tokens_net'] / r['chars']:.1f} | {r['tokens_net'] / r['words']:.2f} |"
            )
        lines.append("")

    qa = data.get("qa")
    if qa:
        correct = sum(1 for r in qa if r.get("correct"))
        lines += [
            "## Понимание русского текста",
            "",
            f"- Вопросов: {len(qa)}",
            f"- Верных: {correct} ({pct(correct / len(qa))})",
            "",
        ]
        wrong = [r for r in qa if not r.get("correct")]
        if wrong:
            lines += ["| Вопрос | Ожидалось | Ответ |", "|---|---|---|"]
            for r in wrong:
                a = (r.get("answer") or "").replace("\n", " ")[:120]
                lines.append(f"| {r['question']} | {r['expected']} | {a} |")
            lines.append("")

    onec = data.get("1c")
    if onec:
        mean = sum(r["score"] for r in onec) / len(onec)
        clean = sum(1 for r in onec if r.get("clean"))
        lines += [
            "## 1С",
            "",
            f"- Задач: {len(onec)}",
            f"- Средняя структурная оценка: {pct(mean)}",
            f"- Без запрещённых конструкций: {clean} ({pct(clean / len(onec))})",
            "",
            "| Задача | Тип | Проверки | Чисто | Задержка, с |",
            "|---|---|---:|---|---:|",
        ]
        for r in onec:
            hit = sum(1 for x in r["must_hit"] if x)
            lines.append(f"| {r['id']} | {r['type']} | {hit}/{len(r['must'])} | {'да' if r['clean'] else 'нет'} | {r.get('latency_s')} |")
        weak = [r for r in onec if r["score"] < 1.0]
        if weak:
            lines += ["", "### Что не сошлось", ""]
            for r in weak:
                missing = [p for p, ok in zip(r["must"], r["must_hit"]) if not ok]
                lines.append(f"- `{r['id']}`: не найдено {missing}")
        lines.append("")

    lines += [
        "## Ограничения",
        "",
        "- Проверка 1С структурная: регулярные выражения по обязательным конструкциям, а не исполнение в 1С.",
        "- Вендорские и независимые бенчмарки не заменяются этим замером: выборка небольшая.",
        "- Ответы моделей сохраняются в JSON, чтобы решение можно было перепроверить.",
        "",
    ]
    report = "\n".join(lines)
    out = RESULTS / f"report_{path.stem}.md"
    out.write_text(report, encoding="utf-8")
    print(report)
    print(f"\nsaved: {out}")


if __name__ == "__main__":
    main()
