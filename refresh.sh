#!/usr/bin/env bash
# Rebuild the platform-strategy-2036 corpus from official and public sources.
# Graph extraction and the Qwen review are agent steps; see README.md.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
RAW="$ROOT/sources/raw"
PAGES="$ROOT/sources/pages"
CORPUS="$ROOT/corpus"
mkdir -p "$RAW" "$PAGES" "$CORPUS" "$CORPUS/raw_md" "$ROOT/graph_input"

UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/120 Safari/537.36"
pravo() { # $1 = eoNumber, $2 = output name
  curl -sL -m 180 -A "$UA" "http://publication.pravo.gov.ru/file/pdf?eoNumber=$1" -o "$RAW/$2.pdf"
  echo "  $2.pdf: $(pdfinfo "$RAW/$2.pdf" | awk '/^Pages/{print $2}') стр."
}

echo "[1/6] официальные акты"
pravo 0001202507310020 289fz
pravo 0001202608040039 295fz
pravo 0001202606260095 pp768
pravo 0001202607020011 pp821

echo "[2/6] поручения и выступления"
curl -sL -m 60 -A "$UA" "http://kremlin.ru/d/80286" -o "$RAW/kremlin_pr1758.html"
curl -sL -m 60 -A "$UA" "http://kremlin.ru/events/president/news/81358" -o "$RAW/kremlin_ai_journey_2026.html"
curl -sL -m 60 -A "$UA" "http://www.kremlin.ru/acts/assignments/orders/78992" -o "$RAW/kremlin_ai_journey_2025.html"

echo "[3/6] OCR сканированных PDF"
for d in 289fz 295fz pp768 pp821; do
  if [ ! -f "$PAGES/$d/page-01.txt" ]; then
    "$ROOT/tools/ocr_pdf.sh" "$RAW/$d.pdf" "$PAGES/$d"
  fi
done

echo "[4/6] Markdown для HTML"
for f in "$RAW"/*.html; do
  [ -e "$f" ] || continue
  base="$(basename "$f" .html)"
  markitdown "$f" -o "$CORPUS/raw_md/$base.md" 2>/dev/null || true
done

echo "[5/6] постраничный индекс 289-ФЗ"
python3 - "$ROOT" <<'PY'
import re, pathlib, sys
root = pathlib.Path(sys.argv[1])
pages = sorted((root/'sources/pages/289fz').glob('page-*.txt'),
               key=lambda p: int(p.stem.split('-')[1]))
rows, parts, amap = [], [], {}
for p in pages:
    n = int(p.stem.split('-')[1])
    t = p.read_text(encoding='utf-8', errors='ignore')
    parts.append(f'\n\n===== стр. {n} =====\n\n' + t)
    lines = [l.strip() for l in t.splitlines() if l.strip()]
    arts = []
    for a in re.findall(r'Статья\s+\d+(?:\.\d+)?', t):
        if a not in arts:
            arts.append(a)
        num = a.split()[-1]
        amap.setdefault(num, n)
    first = next((l for l in lines if not re.fullmatch(r'\d+', l)), '')
    rows.append(f"{n}\t{'; '.join(arts[:10])}\t{first[:90]}")
(root/'sources/page_index.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
(root/'sources/article_pages.tsv').write_text(
    '\n'.join(f'{k}\t{v}' for k, v in amap.items()), encoding='utf-8')
(root/'sources/289fz_ocr.txt').write_text(''.join(parts), encoding='utf-8')
print(f'  pages: {len(pages)}')
PY

echo "[6/6] корпус законов"
python3 - "$ROOT" <<'PY'
import pathlib, subprocess, sys
root = pathlib.Path(sys.argv[1])
docs = {
 '289fz': ('03_law_289fz.md', 'Федеральный закон № 289-ФЗ «Об отдельных вопросах регулирования платформенной экономики в Российской Федерации»', '31.07.2025', '57'),
 '295fz': ('04_law_295fz_koap.md', 'Федеральный закон № 295-ФЗ: штрафы за нарушение правил платформенной экономики', '04.08.2026', '18'),
 'pp768': ('05a_pp768.md', 'Постановление Правительства № 768: проверка партнёров платформы', '20.06.2026', '13'),
 'pp821': ('05b_pp821.md', 'Постановление Правительства № 821: взаимодействие платформ с ГИС', '02.07.2026', '23'),
}
for key, (fn, title, date, pages) in docs.items():
    src = pathlib.Path(f'sources/pages/{key}')
    if not src.exists():
        continue
    txt = root/f'sources/{key}_ocr.txt'
    if not txt.exists():
        parts = []
        for p in sorted(src.glob('page-*.txt'), key=lambda x: int(x.stem.split('-')[1])):
            n = int(p.stem.split('-')[1])
            parts.append(f'\n\n===== стр. {n} =====\n\n' + p.read_text(encoding='utf-8', errors='ignore'))
        txt.write_text(''.join(parts), encoding='utf-8')
    tmp = root/'corpus'/f'.{key}_raw.md'
    subprocess.run(['markitdown', str(txt), '-o', str(tmp)], check=False, stdout=subprocess.DEVNULL)
    body = tmp.read_text(encoding='utf-8') if tmp.exists() else txt.read_text(encoding='utf-8')
    tmp.unlink(missing_ok=True)
    head = (f'# {title}\n\n**Дата:** {date}. **Страниц в PDF:** {pages}.\n\n'
            '> Текст получен OCR официального PDF, затем конвертирован markitdown; '
            'возможны артефакты распознавания.\n')
    (root/'corpus'/fn).write_text(head + body, encoding='utf-8')
    print(f'  {fn}')
PY

echo
echo "Готово. Дальше — агентские шаги:"
echo "  1) проверить ссылки [стр. N] и [R…] по sources/page_index.tsv;"
echo "  2) пересобрать граф: см. README.md;"
echo "  3) прогнать ревью: review_prompt.md."
