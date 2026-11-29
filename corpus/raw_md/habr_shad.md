[Хабр](/ru/feed)[Все потоки](/ru/articles/)

[Поиск](/ru/search/)

[Написать публикацию](/ru/sandbox/start/)

Настройки

[Войти](https://habr.com/kek/v1/auth/habrahabr/?back=/ru/articles/1050754/&hl=ru)

Обновить

[![](https://assets.habr.com/habr-web/release_2.364.2/client/img/avatars/115.png)](https://habr.com/ru/users/alexlyk314/)[alexlyk314](https://habr.com/ru/users/alexlyk314/)26 июн в 13:56

# Frontier модели на экзамене в ШАД 2026

Время чтения12 мин

Охват и читатели9.1K

[Математика \*](/ru/hubs/maths/)

Авторы: Канунников А., Лыков А.

### LLM на экзамене в ШАД 2026

В статье мы разберём задачи с письменного экзамена в ШАД в 2026 году. Посмотрим, как решали этот экзамен большие языковые модели.

По традиции экзамены в ШАД в 2026 году начались в мае. Первый этап — онлайн-тестирование. На онлайн тестирование отводилось два часа, за которые поступающим необходимо было решить 40 задач. Проверялся только ответ. Проходной балл зависел от региона сдачи экзамена. По нашим оценкам он варьируется от 28 до 30 баллов. Прошедших онлайн-тестирование приглашают на второй этап — письменный экзамен. Поступающие могли выбирать формат второго этапа — онлайн (с прокторингом) или оффлайн. На экзамене даётся 6 математических задач и 2 на алгоритмы. В случае неверного ответа решение не засчитывалось, в случае верного проверяется решение. Прошедших письменный ждёт собеседование. Так выглядит классические и альтернативный треки. Правила для научного трека немного иные.

Вот сводная таблица результатов различных LLM по задачам с письменного экзамена в формате онлайн:

|  | A | B | C | D | E | F | Сумма |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek-V4-Pro | 9 | 10 | 9 | 10 | 10 | 10 | 58 |
| Qwen3.7-Max | 10 | 8 | 10 | 10 | 10 | 10 | 58 |
| Gemini 3.1 Pro | 10 | 10 | 10 | 10 | 10 | 6 | 56 |
| Chat GPT 5.5 | 10 | 10 | 8 | 10 | 10 | 5 | 53 |
| Claude Opus 4.8 | 10 | 3 | 8 | 9 | 10 | 0 | 40 |
| GLM-5.2 | 0 | 10 | 10 | 10 | 0 | 5 | 35 |
| YandexGPT 5.1 Pro | 10 | 3 | 10 | 0 | 5 | 0 | 28 |
| GigaChat Ultra | 0 | 0 | 3 | 5 | 5 | 0 | 13 |

10 баллов — означает, что LLM решил задачу сходу, без дополнительных подсказок.

Наша система оценки отличается от шадовской: за верный ход решения при небольших вычислительных ошибках мы снимаем меньше баллов, чем принято на экзамене.

Все модели укладывались в 20 секунд на задачу, кроме GLM — она решала задачи до 5 минут.

**Комментарии к таблице.**

**Задача A.** Верный ответ 0.375000 — у ChatGPT, Gemini, Claude, Qwen, YandexGPT. DeepSeek построил корректную марковскую модель, но ошибся при упрощении итоговой формулы и получил 0.400000 (мягкая шкала 9, ШАД 0). GigaChat неверно задал матрицу переходов — 0.288889 (0). GLM принял «слово» за пару независимых букв и выдал pq(1−r) = 0.040000 (0).

**Задача B.** ChatGPT и Gemini — изящные решения через уравнение восстановления; Qwen дошёл до ответа через ОДУ (с проверкой Монте-Карло); GLM также вывел верную форму (4−e)/(8π), но не довёл до числа. Всё это — 0.050998. Решение Claude 4.8 вызвало вопросы: модель использовала численную симуляцию Монте-Карло и символьные вычисления одновременно, при этом аналитический ответ появился ниоткуда. За это сняли 7 баллов, хотя само число верное. DeepSeek получил ту же верную форму, но в финальном делении записал 0.051001. YandexGPT ошибся в площади сектора (0.062576). GigaChat учёл лишь два круга без процесса восстановления (2.617994).

**Задача C.** Семь моделей дали √π = 1.772454. У ChatGPT обоснование перестановки предела и интеграла нестрогое, несмотря на верный ответ (у Claude и DeepSeek то же замечание учтено мягким снятием баллов: 8 и 9). GigaChat отбросил cos x, сделал арифметичесую ошибку и и получил √(π/2) = 1.253314 (0).

**Задача D.** Задача на линейную алгебру: все восемь моделей получили верный ответ 1013. Полное доказательство (через V ⊆ V^⊥ и симплектический базис) — у ChatGPT, Gemini, DeepSeek, Qwen, GLM; Claude ограничился констатацией факта (9); GigaChat сослался на общую формулу с опиской, но получил верный ответ (5), YandexGPT назвал верный ответ, но попытка доказательства оказалась некорректной (0).

**Задача E.** Верный ответ −1 — у семи моделей: ChatGPT, Gemini, Claude, DeepSeek, Qwen со строгим обоснованием через целые алгебраические числа и лемму Гаусса; YandexGPT и GigaChat пришли к −1 более сбивчиво (по 5). GLM рассмотрел матрицу как действительную, упустил целочисленность и получил 2 (0).

**Задача F.** Самая сложная задача экзамена. Безупречно справился только DeepSeek (10). Верный ответ (8!)² = 1 625 702 400 получили также ChatGPT, Gemini и Qwen, но аккуратно довёл доказательство только Qwen (10); у ChatGPT («легко видеть») и Gemini обоснование неполное — за это сняты баллы (5 и 6), но ответ зачтён. Claude уловил связь строк, но получил 8!/14 = 2880 (0). GLM решал 4-рядную пирамиду и выдал 8! = 40320 (5). GigaChat распознал 5-рядную пирамиду — 3 (0). YandexGPT потребовал, чтобы в k-й строке стояли числа 1…k, и получил 0 (0). Задача на комбинаторику с геометрическим условием оказалась непосильной для трёх из восьми моделей.

А вот как выглядела бы таблица по правилам ШАД: если финальный ответ неверен — 0 баллов, вне зависимости от хода решения.

|  | Версия | A | B | C | D | E | F | Итого |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Qwen | Qwen3.7-Max | 10 | 8 | 10 | 10 | 10 | 10 | **58** |
| Gemini | Gemini 3.1 Pro | 10 | 10 | 10 | 10 | 10 | 6 | **56** |
| ChatGPT | Chat GPT 5.5 | 10 | 10 | **0** | 10 | 10 | 5 | **45** |
| Claude | Opus 4.8 | 10 | 3 | 8 | 9 | 10 | **0** | **40** |
| DeepSeek | DeepSeek-V4-Pro | **0** | **0** | 9 | 10 | 10 | 10 | **39** |
| YandexGPT | YandexGPT 5.1 Pro | 10 | **0** | 10 | 0 | 5 | **0** | **25** |
| GLM | GLM-5.2 | **0** | **0** | 10 | 10 | **0** | **0** | **20** |
| Gigachat | GigaChat Ultra | **0** | **0** | **0** | 5 | 5 | **0** | **10** |

Выделены ячейки, где балл обнулился по ШАД-правилам. Все иностранные модели, скорее всего, прошли бы онлайн-этап. Российские модели — нет. Самый показательный случай — DeepSeek: арифметические ошибки в задачах A и B стоили 9 и 8 баллов.

#### Сравнение шкал

| Модель | ШАД Хелпер | ШАД |
| --- | --- | --- |
| Qwen3.7-Max | 58 | 58 |
| DeepSeek-V4-Pro | 58 | 39 |
| Gemini 3.1 Pro | 56 | 56 |
| Chat GPT 5.5 | 53 | 45 |
| Claude Opus 4.8 | 40 | 40 |
| GLM-5.2 | 35 | 20 |
| YandexGPT 5.1 Pro | 28 | 25 |
| GigaChat Ultra | 13 | 10 |

### Выводы

**Ведущие LLM уже на уровне задач ШАД.** По нашей (мягкой) шкале первое место делят Qwen3.7-Max и DeepSeek-V4-Pro — по 58 из 60; Gemini 3.1 Pro рядом — 56. По строгим правилам ШАД лидирует Qwen (58), за ним Gemini (56) и ChatGPT (45). Эти результаты означают, что студент, использующий любую из ведущих моделей, с высокой вероятностью пройдёт онлайн-отбор в ШАД.

**DeepSeek сравнялся с ChatGPT.** В [прошлогодней статье](https://habr.com/ru/articles/916216/) мы разбирали экзамен ШАД 2025: тогда ChatGPT o3 набрал 57 из 60 баллов, Gemini Pro — 56, DeepSeek Thinking — 49. В 2026 году DeepSeek-V4-Pro вышел в лидеры наравне с Qwen, обогнав Chat GPT по нашей оценке.

**У DeepSeek по-прежнему наблюдаются проблемы с арифметикой.** Как и в прошлом году, он спотыкается об арифметику на последнем шаге решения. По правилам ШАД это особенно дорого: из-за двух таких осечек (0.400000 вместо 0.375000 в A и 0.051001 вместо 0.050998 в B) он опускается с 58 до 39 баллов.

**Российские модели сделали первый шаг.** В 2025 году YandexGPT и GigaChat набрали 0 из 60 баллов. В 2026 году YandexGPT — 28/60, GigaChat — 13/60. Разрыв с международными лидерами ещё велик, но ноль больше не ноль.

**Claude Opus 4.8 на четвёртом месте среди иностранных моделей.** 40/60 — это достойный результат, который превышает любую отечественную модель. Однако полный провал на задаче F говорит о трудностях с комбинаторными задачами, требующими точного перебора.

**Задача F разделила модели.** Комбинаторная задача про пирамиду оказалась лакмусовой бумажкой: она отделила сильные модели от средних. Безупречно решил только DeepSeek; верный ответ получили также ChatGPT, Gemini и Qwen, но строго обосновал его лишь Qwen. Задачи A–E большинство сильных моделей решили; задача F — нет.

**Формат онлайн-отбора под давлением.** Как и в прошлом году, ведущие LLM справляются с большинством задач ШАД без дополнительных подсказок. Если студент с доступом к Qwen, ChatGPT или DeepSeek легко проходит онлайн-этап — это повод задуматься об изменении формата проверки знаний. Ждём возврата к полностью оффлайн экзаменам.

---

Ниже приводим условия задач онлайн-экзамена и решения от преподавателей ШАДХелпера. Ссылки на решения ИИ расположены в конце каждой задачи.

---

### A. [Данные удалены]

В антиутопическом государстве запретили некоторую букву. Цензор просматривает текст, в котором содержится ![N](https://habrastorage.org/getpro/habr/formulas/8/8d/8d9/8d9c307cb7f3c4a32822a51922d1ceaa.svg) слов, на предмет наличия запрещённой буквы. Каждое слово может содержать запрещённую букву с вероятностью ![p](https://habrastorage.org/getpro/habr/formulas/8/83/838/83878c91171338902e0fe0fb97a8c47a.svg), независимо от других слов. Обычно, если в слове есть запрещённая буква, цензор находит её с вероятностью ![q](https://habrastorage.org/getpro/habr/formulas/7/76/769/7694f4a66316e53c8cdd9d9954bd611d.svg). Однако если непосредственно перед текущим словом шло слово, в котором он уже нашёл запрещённую букву, то вероятность обнаружения запрещённой буквы в текущем слове становится равной ![r](https://habrastorage.org/getpro/habr/formulas/4/4b/4b4/4b43b0aee35624cd95b910189b3dc231.svg). Цензору важно понимать, сколько экстремистских слов он в среднем пропустит. Найдите предел

![\lim_{N \to \infty} \frac{\mathbb{E}\xi_N}{N},](https://habrastorage.org/getpro/habr/formulas/e/ef/ef1/ef1eb586843491fd6bf3884c8224b852.svg)

где ![\xi_N](https://habrastorage.org/getpro/habr/formulas/4/43/432/432efe5973e66f15099150f5861790c6.svg) — количество слов в тексте, которые содержат запрещённую букву, но цензор её не заметил.

**Формат вывода**

В качестве ответа введите значение предела для ![p = 0.5,\ q = 0.2,\ r = 0.6](https://habrastorage.org/getpro/habr/formulas/b/b0/b0a/b0a454b0c4b2449a84675fda3656bc23.svg) (само решение следует оформлять для произвольных ![p, q, r](https://habrastorage.org/getpro/habr/formulas/b/bf/bf9/bf97c12b5f0d2c4910c02075a20b3e46.svg)). Ответ необходимо вывести с точностью до ![6](https://habrastorage.org/getpro/habr/formulas/1/16/167/1679091c5a880faf6fb5e6087eb1b2dc.svg) знаков после запятой. Если предела не существует, в качестве ответа введите ![-1](https://habrastorage.org/getpro/habr/formulas/6/6b/6bb/6bb61e3b7bce0931da574d19d1d82c88.svg).

Решение. Задача A

Построим вначале математическую модель. Определим случайные величины ![b_n](https://habrastorage.org/getpro/habr/formulas/e/e9/e9f/e9fe295c38cf48a487562df323d6569f.svg) (banned) и ![d_n](https://habrastorage.org/getpro/habr/formulas/6/65/651/651ab8454e84d1102fad6883fd42c265.svg) (detected) следующим образом:

![b_n = \begin{cases}1,\ & \text{если $n$-е слово содержит запрещённую букву}, \\ 0, & \text{в противном случае,} \end{cases}](https://habrastorage.org/getpro/habr/formulas/7/78/788/7885b4031b4c3ea428db9a14ddb3940e.svg)![d_n = \begin{cases}1,\ & \text{если цензор обнаружил запрещённую букву в $n$-м слове}, \\ 0, & \text{в противном случае.} \end{cases}](https://habrastorage.org/getpro/habr/formulas/5/55/554/55473d62c72aa6139c54e61171e8d16d.svg)

По условию случайные величины ![b_n](https://habrastorage.org/getpro/habr/formulas/e/e9/e9f/e9fe295c38cf48a487562df323d6569f.svg) независимые и

![\mathbb{P}(b_n = 1) = p](https://habrastorage.org/getpro/habr/formulas/8/87/87e/87e47c1f21a90df70a2e0eda30708e53.svg)

для всех ![n](https://habrastorage.org/getpro/habr/formulas/7/7b/7b8/7b8b965ad4bca0e41ab51de7b31363a1.svg). Также в условии заданы условные вероятности

![\mathbb{P}(d_n = 1 \mid b_n = 1,\ d_{n-1} = 0) = q,\quad \mathbb{P}(d_n = 1 \mid b_n = 1,\ d_{n-1} = 1) = r](https://habrastorage.org/getpro/habr/formulas/e/ef/ef4/ef4a38c6017ee4e1666e6bd950d024a1.svg)

для всех ![n=1,\ldots,N](https://habrastorage.org/getpro/habr/formulas/a/a7/a7d/a7d404f3c467e26cb3ca91025ffe6e01.svg) и по определению ![d_{0}=0](https://habrastorage.org/getpro/habr/formulas/b/b7/b7d/b7d75d61632b8379af6688b9c35f1a99.svg). Тогда

![\xi_N = \sum_{n=1}^N \mathbf{1}(b_n = 1,\ d_n = 0).](https://habrastorage.org/getpro/habr/formulas/c/c1/c12/c12fbfb766f28779e68c5dd6152afd5b.svg)

Следовательно,

![\mathbb{E}\xi_N = \sum_{n=1}^N \mathbb{P}(b_n = 1,\ d_n = 0).](https://habrastorage.org/getpro/habr/formulas/e/e4/e4f/e4fe32607bc0bdf4fa3544ac84346836.svg)

Вычислим вероятности, стоящие под знаком суммы

![\mathbb{P}(b_n = 1,\ d_n = 0) = \mathbb{P}(b_n = 1) - \mathbb{P}(b_n = 1,\ d_n = 1) = p - x_n,](https://habrastorage.org/getpro/habr/formulas/9/92/925/925ec3fdcaca078f2ee4842f5ab46652.svg)

где

![x_n = \mathbb{P}(b_n = 1,\ d_n = 1).](https://habrastorage.org/getpro/habr/formulas/1/16/16a/16ac252fdf96456726b7f996773cca3a.svg)

Далее выведем рекуррентное соотношение для ![x_n](https://habrastorage.org/getpro/habr/formulas/5/5b/5be/5bef92b1854f9c388d11bfbb1720c05d.svg). Применяя формулу полной вероятности и формулу умножения вероятностей, получаем:

![x_n = \mathbb{P}(b_n = 1,\ d_n = 1,\ d_{n-1} = 0) + \mathbb{P}(b_n = 1,\ d_n = 1,\ d_{n-1} = 1)](https://habrastorage.org/getpro/habr/formulas/1/19/19a/19a817afc7b98809d63751e3b8d9e1b8.svg)![= q\,\mathbb{P}(b_n = 1)\,\mathbb{P}(d_{n-1} = 0) + r\,\mathbb{P}(b_n = 1)\,\mathbb{P}(d_{n-1} = 1)= p\bigl(q(1-x_{n-1}) + rx_{n-1}\bigr).](https://habrastorage.org/getpro/habr/formulas/5/5b/5b0/5b0e655f5a8c44baccfa29f2fb5e2ad5.svg)

В последнем равенстве мы использовали соотношение:

![\mathbb{P}(d_{n-1} = 1) = \mathbb{P}(d_{n-1} = 1,\ b_{n-1} = 1) + \mathbb{P}(d_{n-1} = 1,\ b_{n-1} = 0) = \mathbb{P}(d_{n-1} = 1,\ b_{n-1} = 1) = x_{n-1}.](https://habrastorage.org/getpro/habr/formulas/4/47/476/476ee50caec57d38949941b86141cc89.svg)

Таким образом, получаем рекуррентное соотношение для ![x_n](https://habrastorage.org/getpro/habr/formulas/5/5b/5be/5bef92b1854f9c388d11bfbb1720c05d.svg):

![x_n = ax_{n-1} + b,\quad a = (r-q)p,\quad b = pq,\quad x_1 = pq.](https://habrastorage.org/getpro/habr/formulas/d/d2/d20/d20dfd825f9b3226669659fcf801b87e.svg)

Раскрутим рекуррентное соотношение:

![x_n = a^2 x_{n-2} + ab + b = \ldots = a^{n-1}x_1 + (a^{n-2} + \ldots + a + 1)\,b = (a^{n-1} + a^{n-2} + \ldots + a + 1)\,b = \frac{a^n-1}{a-1}\,b \to \frac{b}{1-a}](https://habrastorage.org/getpro/habr/formulas/2/2e/2e5/2e563e2ee425fe82b0825a0ea28d9bc8.svg)

при ![n\to \infty](https://habrastorage.org/getpro/habr/formulas/c/cb/cb5/cb5a0668fa1bdce5a9b32f802e6889b4.svg). Следовательно, по свойству сходимости средних арифметических получаем

![\frac{\mathbb{E}\xi_N}{N} = p - \frac{1}{N}\sum_{n=1}^N x_n \to p - \frac{b}{1-a} = p - \frac{pq}{1-(r-q)p}](https://habrastorage.org/getpro/habr/formulas/5/54/544/544e7238a22c395e48723f14fc4e6e6b.svg)

при ![N \to \infty](https://habrastorage.org/getpro/habr/formulas/9/9d/9df/9df6741fbd1c1cd3aaa78997faaab399.svg).

**Ответ:** ![0.375000](https://habrastorage.org/getpro/habr/formulas/5/5c/5c4/5c4e6a2b18a2e791c341e4de1896426c.svg).

**Решение от ChatGPT**

[Chat GPT 5.5](https://chatgpt.com/share/6a2fa4c3-31ec-83eb-8824-29143b567cb6) справился с задачей в режиме Thinking High. Решение использует марковские цепи, которых в официальной программе нет. Если попросить его не использовать марковские цепи, то он даёт решение близкое к нашему.

**Решения других моделей**

[Решение от Gemini 3.1 Pro](https://gemini.google.com/share/434c85edcdb7)

[Решение от Claude Opus 4.8](https://claude.ai/share/dfa3cfbf-7eaa-44d4-ae27-2643f43251c2)

[Решение от DeepSeek-V4-Pro](https://chat.deepseek.com/share/311fh0enq63eg1s9uz)

[Решение от GigaChat Ultra:](https://giga.chat/link/gcslOGYovj)

[Решение от YandexGPT 5.1 Pro](https://alice.yandex.ru/?share=7a6c8e94-bec5-f4c9-5e33-f0e413992296)

[Решение от Qwen3.7-Max](https://chat.qwen.ai/s/3fc4d56a-9bad-4176-85b1-c72d064b2c4f?fev=0.2.66)

[Решение от GLM-5.2](https://chat.z.ai/s/cf64f2bb-deee-4a00-b731-eeca475f6b86)

---

### B. Много ли человеку земли нужно?

Башкиры предложили крестьянину Пахому сделку: ему отдают столько земли, сколько он сможет обежать за один день. Пахом умный и в курсе, что лучше всего бежать по окружности, но бегать весь день подряд ему тяжеловато. Он выделяет некоторую долю дня ![x \sim U(0,1)](https://habrastorage.org/getpro/habr/formulas/6/61/614/6142a8d1a22d5044d111740241d8cf59.svg), в течение которой бежит по одной окружности. Если он успевает её пробежать, он тут же выделяет новую долю времени, бежит по новой окружности и т.д. Если же в момент бега к нему в конце дня придут башкиры, они засчитают только площадь кругового сектора, чью дугу он успел обежать. Известно, что за один день непрерывного бега Пахом пробегает ровно 1 версту. Найдите математическое ожидание числа квадратных вёрст земли, которую получит Пахом.

**Примечание.** В примере ниже Пахом успел выделить только три промежутка времени, ![l_1, l_2, l_3 \sim U(0,1)](https://habrastorage.org/getpro/habr/formulas/c/cb/cb7/cb7290b1ba21bd74ac2cdbbb82a2c1a8.svg): первые два влезли в один день, все вместе они выходят за границы одного дня. В первые два он полностью завершил обход окружностей с длинами ![l_1](https://habrastorage.org/getpro/habr/formulas/e/e2/e27/e2764e31056bd03a8372f87d4927a134.svg) и ![l_2](https://habrastorage.org/getpro/habr/formulas/f/fb/fbf/fbf668c989f4c01f256df9948afadf24.svg). В третий раз, пробегая окружность длины ![l_3](https://habrastorage.org/getpro/habr/formulas/f/fd/fd1/fd110be00b0260dd1f6cc751670dac45.svg), он успел пройти только дугу, выделенную сплошным цветом. Итого Пахом получит всю выделенную область. Сами круги никогда не пересекаются.

![](https://habrastorage.org/r/w1560/webt/52/9b/9b/529b9b07af844bbd5cc744ce2ca53054.png)

**Формат вывода**

В качестве ответа выведите искомое математическое ожидание с точностью до 6 знаков после запятой.

Решение. Задача B

Формализуем задачу. Пусть ![l_1,l_2,\ldots](https://habrastorage.org/getpro/habr/formulas/3/38/384/384e4746a818cd57cb04246cea32e12c.svg) — последовательность долей дня, которые выбирал Пахом. Полное расстояние, которое пробежал Пахом после выбора ![n](https://habrastorage.org/getpro/habr/formulas/7/7b/7b8/7b8b965ad4bca0e41ab51de7b31363a1.svg)-ой доли:

![L_n = \sum_{k=1}^{n} l_k.](https://habrastorage.org/getpro/habr/formulas/d/dc/dcd/dcd556ae207aa0407ad2d782a705e5c5.svg)

Рассмотрим случайную величину

![\nu = \inf\{ n: L_n \geqslant 1 \},](https://habrastorage.org/getpro/habr/formulas/1/1d/1da/1da8b1e25990939718f4187b11a4cae8.svg)

равную количеству непересекающихся областей, которые пробежал Пахом. В примере выше ![\nu=3](https://habrastorage.org/getpro/habr/formulas/3/39/39b/39b469f1c711d538d893ed3506f79855.svg). Если Пахом пробежал полностью окружность длины ![l](https://habrastorage.org/getpro/habr/formulas/2/2d/2db/2db95e8e1a9267b7a1188556b2013b33.svg), то площадь соответствующего круга равна

![\pi \left(\frac{l}{2\pi}\right)^2.](https://habrastorage.org/getpro/habr/formulas/1/12/122/12285d77575371c7bfcbaa92670cc08a.svg)

В случае, если это последняя окружность и он успел пройти только её часть, то длина соответствующей дуги равна

![1 - L_{\nu -1} = \left(\frac{l_{\nu}}{2\pi}\right) \alpha,](https://habrastorage.org/getpro/habr/formulas/e/ea/ea5/ea5223836836aad36878aa662c259d12.svg)

где ![\alpha](https://habrastorage.org/getpro/habr/formulas/7/7b/7b7/7b7f9dbfea05c83784f8b85149852f08.svg) — центральный угол, на который опирается дуга. Получаем, что площадь сектора равна

![\frac{1}{2} \left(\frac{l_{\nu}}{2\pi}\right)^2 \alpha = \frac{1}{2} \frac{(1 - L_{\nu -1})l_{\nu}}{2\pi}.](https://habrastorage.org/getpro/habr/formulas/9/9f/9f0/9f00abb0dd7de60a972078679398afbb.svg)

Полная площадь равна

![S = \sum_{k=1}^{\nu - 1} \pi \left(\frac{l_k}{2\pi}\right)^2 + \frac{1}{2} \frac{(1 - L_{\nu -1})l_{\nu}}{2\pi} =\frac{1}{4 \pi}\left( \sum_{k=1}^{\nu} l^2_k - l_{\nu}^2 + l_{\nu}(1-L_{\nu-1})\right).](https://habrastorage.org/getpro/habr/formulas/4/4f/4fd/4fdc7b70d9eea27b19a4e74c613f6e8b.svg)

Поэтому по тождеству Вальда имеем

![\mathbb{E}S = \frac{1}{4 \pi} \left( \mathbb{E}\nu\, \mathbb{E}l_1^2 + \mathbb{E}(l_{\nu}(1-L_{\nu-1})) - \mathbb{E}l_{\nu}^2 \right).](https://habrastorage.org/getpro/habr/formulas/5/54/543/54392f17de9e97b302220e42577fd179.svg)

Так как ![l_1 \sim U(0,1)](https://habrastorage.org/getpro/habr/formulas/d/d5/d5b/d5b610cd89b467e9ca0e3346c35d8a1a.svg), то

![\mathbb{E}l_1^2 = \frac{1}{3}.](https://habrastorage.org/getpro/habr/formulas/a/a0/a09/a09825583c5670bcf34e36a5b85fc85b.svg)

**Среднее значение ![\nu](https://habrastorage.org/getpro/habr/formulas/4/4f/4fd/4fdefba26320686bb2bd0579a0df421c.svg).**

Для натурального ![n\geqslant 1](https://habrastorage.org/getpro/habr/formulas/8/89/898/8986428e401656d8495c68babdf6d341.svg) имеем

![\mathbb{P}(\nu>n) = \mathbb{P}(l_1 +l_2 +\ldots + l_n < 1) = \frac{1}{n!}.](https://habrastorage.org/getpro/habr/formulas/7/76/76b/76b5bd20a23f076832c1dbc41883e3e3.svg)

В последнем равенстве мы использовали формулу для объёма многомерного симплекса.

![\mathbb{E}\nu \stackrel{!}{=} \sum_{n=1}^{\infty} \mathbb{P}(\nu \geqslant n) = 1+\sum_{n=1}^{\infty} \mathbb{P}(\nu > n) = \sum_{n=0}^{\infty} \frac{1}{n!} = e.](https://habrastorage.org/getpro/habr/formulas/1/1d/1db/1dbfaa2b86efd0f33d1d633d6f14b1ea.svg)

Формула отмеченная ![\stackrel{!}{=}](https://habrastorage.org/getpro/habr/formulas/4/41/41a/41a94e6a71493c372a30331157a06190.svg) хорошо известна и часто применяется в аналогичных задачах.

**Моменты для ![l_{\nu}](https://habrastorage.org/getpro/habr/formulas/8/81/818/8187e4177a844e94581b8f7b9d5d7fbd.svg).**

Найдём распределение ![l_{\nu}](https://habrastorage.org/getpro/habr/formulas/8/81/818/8187e4177a844e94581b8f7b9d5d7fbd.svg):

![\mathbb{P}(l_{\nu} \in dl)=\sum_{n=2}^{\infty} \mathbb{P}(l_{n} \in dl,\ \nu=n) =\sum_{n=2}^{\infty}\mathbb{P}(1-l<l_1 + l_2 +\ldots l_{n-1}<1,\ l_n\in dl)=](https://habrastorage.org/getpro/habr/formulas/c/cd/cde/cded47b21f818ef6d76171cc8b6f233f.svg)![=\sum_{n=2}^{\infty}\frac{1 - (1-l)^{n-1}}{(n-1)!} dl= (e-1 -(e^{1-l}-1))dl =e(1 - e^{-l}) dl.](https://habrastorage.org/getpro/habr/formulas/8/80/808/80875dd209c7f4574e4db959d36b0d48.svg)

Значит,

![\mathbb{E}l_{\nu} = e\int_0^1 l (1 - e^{-l}) dl = e\left(\frac{2}{e} - \frac{1}{2}\right) =2-\frac{e}{2},](https://habrastorage.org/getpro/habr/formulas/a/ae/ae3/ae3d1179e7f8b4705084e0d535316411.svg)![\mathbb{E}l^2_{\nu} = e\int_0^1 l^2 (1 - e^{-l}) dl = e\left(\frac{5}{e} - \frac{5}{3}\right) = 5 - \frac{5e}{3}.](https://habrastorage.org/getpro/habr/formulas/6/66/666/666755e2d70fd49839d94865cbf1b36c.svg)

**Совместное распределение для ![l_{\nu},L_{\nu-1}](https://habrastorage.org/getpro/habr/formulas/8/82/82b/82bb38a2bfbbde0a897f316081dcdbac.svg).**

Пусть ![L\leqslant 1](https://habrastorage.org/getpro/habr/formulas/2/25/252/2522c78625d552d9ff05a019a12e8e75.svg) и

![l>1-L](https://habrastorage.org/getpro/habr/formulas/a/ae/aeb/aeb713d2dd3e4e89ab68d4d7ae48557d.svg), тогда

![\mathbb{P}(L_{\nu-1}\in dL,\ l_{\nu} \in dl) = \sum_{k=2}^\infty \mathbb{P}(l_1+\ldots+l_{k-1}\in dL,\ l_{k} \in dl) = \sum_{k=2}^\infty\frac{L^{k-2}}{(k-2)!}dLdl = e^L dLdl.](https://habrastorage.org/getpro/habr/formulas/1/1c/1ce/1ce312b8ecae12fbc18105ca6ac41344.svg)

Следовательно,

![\mathbb{E}[l_{\nu}L_{\nu-1}] = \int_0^1 dL \int_{1-L}^1 l L e^L dl = \int_0^1 L e^L \frac{1-(1-L)^2}{2} dL =\int_0^1 L^2 \left(1 - \frac{L}{2}\right) e^L dL = 2e-5.](https://habrastorage.org/getpro/habr/formulas/f/f2/f23/f23d6e7ed9c23550e907bf45d8c24070.svg)

Вычисление последнего интеграла предоставим читателю.

**Сборка.** Собирая всё вместе, получаем

![\mathbb{E}S = \frac{1}{4 \pi} \left( \frac{e}{3} + 2-\frac{e}{2}-(2e-5) - 5 + \frac{5e}{3} \right) =\frac{1}{4 \pi} \left(2 - \frac{e}{2} \right).](https://habrastorage.org/getpro/habr/formulas/d/da/da4/da4152892d91a40c437f1d8d8d48edc6.svg)

**Ответ:** ![0.050998](https://habrastorage.org/getpro/habr/formulas/5/57/573/5739c299e70ce2ed255d14960dcd1a9c.svg).

**Решение от ChatGPT**

[Chat GPT 5.5](https://chatgpt.com/share/6a28fa68-6dac-83eb-bf7f-478248792405) справился с задачей за 18 секунд и привёл замечательное решение с использованием уравнения восстановления. По сути он его вывел для данной задачи.

**Решения других моделей**

[Решение от Gemini 3.1 Pro](https://gemini.google.com/share/2827cb2f3e47)

[Решение от Claude Opus 4.8](https://claude.ai/share/95df664d-db26-458d-aaad-31260a999132)

[Решение от DeepSeek-V4-Pro](https://chat.deepseek.com/share/82cibtl177bpsc9w6u)

[Решение от GigaChat Ultra](https://giga.chat/link/gcsUePqBic)

[Решение от YandexGPT 5.1 Pro](https://alice.yandex.ru/?share=b3754d79-9723-c99c-cd2b-1c05e1591ac0)

[Решение от Qwen3.7-Max](https://chat.qwen.ai/s/32d5676d-9265-4468-9869-a1ef0bab52eb?fev=0.2.66)

[Решение от GLM-5.2](https://chat.z.ai/s/bee7db9d-7fa1-43f8-a52a-fa0544725179)

---

### C. 67

Вычислите

![\lim_{n \to \infty} \sqrt{n} \int_{-\infty}^{+\infty} \frac{\cos x}{(1+x^2)^n}\,dx.](https://habrastorage.org/getpro/habr/formulas/b/b3/b38/b389273ab3b9641676077dcbc0e8084e.svg)

**Формат вывода**

В качестве ответа введите искомое значение предела с точностью до 6 знаков после запятой. Если предела не существует или он бесконечен, введите число 67.

Решение. Задача C

В силу чётности подынтегральной функции имеем:

![\int_{-\infty}^{+\infty} \frac{\cos x}{(1+x^2)^n}\,dx = 2 \int_{0}^{+\infty} \frac{\cos x}{(1+x^2)^n}\,dx = 2I_n, \quad I_n = \int_{0}^{+\infty} \frac{\cos x}{(1+x^2)^n}\,dx.](https://habrastorage.org/getpro/habr/formulas/e/e1/e1d/e1d6520592203b981c0ee6f533129f85.svg)

Выполним замену переменной:

![y^2 = \ln(1+x^2),\quad x = \sqrt{e^{y^2} - 1}.](https://habrastorage.org/getpro/habr/formulas/4/40/404/404bf0b24fa83992c1e7e56e4c7372c8.svg)

Получим

![I_n = \int_{0}^{+\infty} e^{-n y^2} \frac{y e^{y^2}}{\sqrt{e^{y^2} - 1}} \cos \sqrt{e^{y^2} - 1} \,dy = \int_{0}^{+\infty} e^{-n y^2} f(y)\, dy,](https://habrastorage.org/getpro/habr/formulas/f/f1/f1c/f1c7bb6f66d866f24fe73a8c48bcbf2c.svg)![f(y) = \frac{y e^{y^2}}{\sqrt{e^{y^2} - 1}} \cos \sqrt{e^{y^2} - 1}, \quad f(0) = 1.](https://habrastorage.org/getpro/habr/formulas/5/58/583/5835d70380f9f1adcae41df60aa68657.svg)![I_n = f(0) \int_{0}^{+\infty} e^{-n y^2} \, dy + \int_{0}^{+\infty} e^{-n y^2} (f(y) - f(0))\, dy.](https://habrastorage.org/getpro/habr/formulas/d/de/deb/debfde74b8cb98bc8f9af5b18a876f78.svg)![\int_{0}^{+\infty} e^{-n y^2} \, dy =\frac{1}{2} \frac{\sqrt{\pi}}{\sqrt{n}}.](https://habrastorage.org/getpro/habr/formulas/a/aa/aa3/aa3a33a891e1bac0712ce2a0f33b18ae.svg)![\int_{0}^{+\infty} e^{-n y^2} (f(y) - f(0))\, dy = \int_{0}^{1} e^{-n y^2} (f(y) - f(0))\, dy + \int_{1}^{+\infty} e^{-n y^2} (f(y) - f(0))\, dy.](https://habrastorage.org/getpro/habr/formulas/7/7b/7b9/7b94466d04d334d7f46b1e8239ae7e93.svg)

На отрезке ![[0,1]](https://habrastorage.org/getpro/habr/formulas/c/cc/ccf/ccfcd347d0bf65dc77afe01a3306a96b.svg) имеем

![|f(y) - f(0)| \leqslant c y,\quad c = \sup_{y\in [0,1]}|f'(y)|.](https://habrastorage.org/getpro/habr/formulas/f/f7/f74/f7461ee8088856dfd69fa9bb986d5d3a.svg)

Поэтому

![\left|\int_{0}^{1} e^{-n y^2} (f(y) - f(0))\, dy\right|\leqslant c \int_{0}^1 y e^{-ny^2}dy = -\frac{c}{2n} e^{-ny^2}\bigg|_{0}^{1} = \frac{c}{2n}(1-e^{-n}) = O\left(\frac{1}{n}\right).](https://habrastorage.org/getpro/habr/formulas/8/8d/8d4/8d40f46fb0d397a010c0e46ebf5f6e2d.svg)![\left|\int_{1}^{+\infty} e^{-n y^2} (f(y) - f(0))\, dy \right| \leqslant e^{-(n-1)} h,\quad h =\int_{1}^{+\infty} e^{-y^2} |f(y) - f(0)|\, dy.](https://habrastorage.org/getpro/habr/formulas/6/6f/6fe/6fe4402f2fc70b58e75cf0b9eab329f6.svg)

Поскольку ![h<\infty](https://habrastorage.org/getpro/habr/formulas/6/6e/6ec/6ec9d75e6649d6ff064fe52dbb4bd1ae.svg), получаем

![\lim_{n \to \infty} 2\sqrt{n} I_n = \sqrt{\pi}.](https://habrastorage.org/getpro/habr/formulas/8/88/881/8810eea633afa7999f35ab84dc69eb85.svg)

**Ответ:** ![\sqrt{\pi} \approx 1.772454](https://habrastorage.org/getpro/habr/formulas/2/27/27c/27c8800191e3f92466b1cae2619db553.svg).

По сути, доказательство воспроизводит метод Лапласа для асимптотической оценки интеграла.

**Решение от ChatGPT**

[Chat GPT 5.5](https://chatgpt.com/share/6a303fbc-7a20-83eb-9540-3f78b5c568da) решение основано на перестановке предела и интеграла без строгого обоснования. −2 балла

**Решения других моделей**

[Решение от Gemini 3.1 Pro](https://gemini.google.com/share/3832736b5070)

[Решение от Claude Opus 4.8](https://claude.ai/share/4c6be031-d980-4614-998f-0a7fe0f201da)

[Решение от DeepSeek-V4-Pro](https://chat.deepseek.com/share/8ui6e3c9854lx73mb3)

[Решение от GigaChat Ultra](https://giga.chat/link/gcsRNSJxEt)

[Решение от YandexGPT 5.1 Pro](https://alice.yandex.ru/?share=852266f6-6c2a-e652-4682-166d9e766a96)

[Решение от Qwen3.7-Max](https://chat.qwen.ai/s/032978fe-d968-48fc-b419-ccb54df44cd5?fev=0.2.66)

[Решение от GLM-5.2](https://chat.z.ai/s/af522951-7ec7-4e46-a8b3-4ada3580d14c)

---

### Задача D. Сужение до нуля

Пусть на пространстве ![\mathbb{R}^{2026}](https://habrastorage.org/getpro/habr/formulas/3/3e/3e4/3e4c7cf7a33d4f7bb56f111773ff3d1f.svg) задана невырождённая кососимметричная билинейная форма ![\Omega](https://habrastorage.org/getpro/habr/formulas/2/2e/2e9/2e9ef3d6ef62a48d70720728d3e90e31.svg). Найдите максимально возможную размерность подпространства ![V](https://habrastorage.org/getpro/habr/formulas/5/52/520/5206560a306a2e085a437fd258eb57ce.svg) такого, что ![\Omega|_V = 0](https://habrastorage.org/getpro/habr/formulas/f/ff/fff/fff5c7d9f73ce8e71727a655fbd35938.svg).

Билинейная форма ![b](https://habrastorage.org/getpro/habr/formulas/9/92/92e/92eb5ffee6ae2fec3ad71c777531578f.svg) называется:

* кососимметричной, если ![b(x,y) = -b(y,x)](https://habrastorage.org/getpro/habr/formulas/9/9f/9f7/9f7dfe2a666eb427358912880530bf7c.svg) для любых векторов ![x, y](https://habrastorage.org/getpro/habr/formulas/2/23/231/2317793a8de61ab32c0f17adff9ea8d4.svg);
* невырождённой, если ![\forall x \neq 0\ \exists y\colon b(x,y) \neq 0](https://habrastorage.org/getpro/habr/formulas/e/e3/e3e/e3e841868eda6d69274bfdb22b9466a6.svg).

Решение. Задача D

Подпространство ![V](https://habrastorage.org/getpro/habr/formulas/5/52/520/5206560a306a2e085a437fd258eb57ce.svg) со свойством ![\Omega|_V = 0](https://habrastorage.org/getpro/habr/formulas/f/ff/fff/fff5c7d9f73ce8e71727a655fbd35938.svg), то есть состоящее из попарно ортогональных (относительно ![\Omega](https://habrastorage.org/getpro/habr/formulas/2/2e/2e9/2e9ef3d6ef62a48d70720728d3e90e31.svg)) векторов, ![\Omega(x, y) = 0\ \forall x, y \in V](https://habrastorage.org/getpro/habr/formulas/8/8c/8cb/8cbcef7e2b65dd0ecac52ec63bfc7251.svg), называется изотропным. В задаче предлагается доказать хорошо известный и несложный факт: максимальная размерность изотропного подпространства относительно невырождённой кососимметрической формы равна половине размерности всего пространства, то есть в данном случае 1013. Кстати, такие подпространства называются лагранжевыми.

Приведём стандартное доказательство через ортогональное дополнение

![U^\perp = \{x \in \mathbb{R}^{2026} \mid \forall y \in U\colon \Omega(x,y) = 0\}](https://habrastorage.org/getpro/habr/formulas/5/55/558/558965760932fd941a1a6237a67474ea.svg)

(![U](https://habrastorage.org/getpro/habr/formulas/4/4c/4c6/4c614360da93c0a041b22e537de151eb.svg) — какое-то подпространство).

Стандартный факт из линейной алгебры: если ![\Omega](https://habrastorage.org/getpro/habr/formulas/2/2e/2e9/2e9ef3d6ef62a48d70720728d3e90e31.svg) невырождена, то ![\dim U^\perp = 2026 - \dim U](https://habrastorage.org/getpro/habr/formulas/7/73/732/732d8e1d52fc24193152cad055a4257e.svg) для любого подпространства ![U](https://habrastorage.org/getpro/habr/formulas/4/4c/4c6/4c614360da93c0a041b22e537de151eb.svg). А так как ![V](https://habrastorage.org/getpro/habr/formulas/5/52/520/5206560a306a2e085a437fd258eb57ce.svg) изотропно, то ![V \subseteq V^\perp](https://habrastorage.org/getpro/habr/formulas/7/7f/7f8/7f82388c906ec18aef2a7d434812d5bc.svg). Отсюда ![\dim V \leqslant 1013](https://habrastorage.org/getpro/habr/formulas/b/ba/ba5/ba51396060addb9af619093c8599e15c.svg).

Осталось привести пример изотропного подпространства размерности 1013. Выберем симплектический базис — такой базис ![e_1, e_2, \ldots, e_{2025}, e_{2026}](https://habrastorage.org/getpro/habr/formulas/3/3e/3ed/3ed53cf8abacdf39ccfd239afe269350.svg), в котором матрица формы имеет блочно-диагональный вид из 1013 блоков вида ![\begin{pmatrix}0 & 1 \\ -1 & 0\end{pmatrix}](https://habrastorage.org/getpro/habr/formulas/f/f0/f08/f0882c7a4992caa5c1a01eed44ac331a.svg). Существование такого базиса — основной теоретический факт о кососимметрических формах.

Плоскости ![\langle e_1, e_2\rangle](https://habrastorage.org/getpro/habr/formulas/e/e9/e9f/e9f04b6a54c4f1d161b8aa8f76e91ac2.svg), ![\langle e_3, e_4\rangle](https://habrastorage.org/getpro/habr/formulas/0/01/018/018663d479167911661c3424716f7101.svg), ![\ldots](https://habrastorage.org/getpro/habr/formulas/3/37/379/379ee6906339e7dd45144eee226905c4.svg) попарно ортогональны, поэтому достаточно в каждой взять по ненулевому вектору. Итак, ![U = \langle e_1, e_3, \ldots, e_{2025}\rangle](https://habrastorage.org/getpro/habr/formulas/0/06/064/0641b7aa26dddcdbae7da10d865b3dbc.svg) — изотропное подпространство размерности 1013.

**Ответ:** ![1013](https://habrastorage.org/getpro/habr/formulas/6/6b/6b1/6b180037abbebea991d8b1232f8a8ca9.svg).

**Решения моделей**

Как справились с задачей модели AI?

ChatGPT, Gemini, DeepSeek, Qwen, GLM привели полное доказательство и пример.

Claude не стал утруждать себя доказательством, а ограничился констатацией указанного факта как известного.

Gigachat пошёл дальше, сославшись на более общий факт: максимальная размерность изотропного подпространства для кососимметрической формы ранга ![r](https://habrastorage.org/getpro/habr/formulas/4/4b/4b4/4b43b0aee35624cd95b910189b3dc231.svg) в пространстве размерности ![n](https://habrastorage.org/getpro/habr/formulas/7/7b/7b8/7b8b965ad4bca0e41ab51de7b31363a1.svg) равна ![n-r+\tfrac r2](https://habrastorage.org/getpro/habr/formulas/b/b5/b5f/b5fded79855dafda22e8e4511e3a4da9.svg). Правда, в этой формуле giga допускает опечатку, однако, ответ получается, пользуясь правильной формулой.

YandexGPT приводит правильный факт про максимальную размерность, но в конце решает его обосновать и делает это совершенно не правильно.

[Chat GPT 5.5](https://chatgpt.com/share/6a2a55ac-ecf4-83eb-bc83-53edcc7d8ab6)

[Gemini 3.1 Pro](https://gemini.google.com/share/bcac4d481abd)

[Opus 4.8](https://claude.ai/share/eae4404d-16c1-4f74-a645-967eb931768f)

[DeepSeek-V4-Pro](https://chat.deepseek.com/share/8t4lzu12ttf4aii9nn)

[GigaChat Ultra](https://giga.chat/link/gcsjynnkQz)

[YandexGPT 5.1 Pro](https://alice.yandex.ru/?share=b19e681a-fd87-dc6b-f66a-fc4f7ddf8f7a)

[Qwen3.7-Max](https://chat.qwen.ai/s/61a38a70-43aa-43b2-a614-6031fabff4e5?fev=0.2.66)

[GLM-5.2](https://chat.z.ai/s/52571a2f-aa44-42ad-9f87-5b10134857eb)

---

### Задача E. Собственные комплексы

Найдите наименьшую размерность такую, что у целочисленной квадратной матрицы такой размерности может быть собственное значение ![\dfrac{1}{4}(3 + i\sqrt{5})](https://habrastorage.org/getpro/habr/formulas/f/f3/f33/f333fa863f4861572a094423c533c105.svg).

**Формат вывода.** В качестве ответа введите искомую размерность или ![-1](https://habrastorage.org/getpro/habr/formulas/6/6b/6bb/6bb61e3b7bce0931da574d19d1d82c88.svg), если такой размерности нет.

Решение. Задача E

Фактически такая задача уже была несколько лет назад на экзамене в ШАД. Тогда она формулировалась так: может ли число ![\alpha = \frac{1}{4}(-3 + i\sqrt{5})](https://habrastorage.org/getpro/habr/formulas/6/69/695/6951a8759f32aedbda7fe352c1036bcd.svg) быть собственным значением целочисленной матрицы?

Характеристический многочлен ![f(t)](https://habrastorage.org/getpro/habr/formulas/d/d6/d6e/d6e3af948a34fd5f432cb9d377a98ef0.svg) такой матрицы имеет целые коэффициенты и старший коэффициент 1. Корни таких многочленов называются целыми алгебраическими числами.

Если ![\alpha](https://habrastorage.org/getpro/habr/formulas/7/7b/7b7/7b7f9dbfea05c83784f8b85149852f08.svg) — корень многочлена ![f(t)](https://habrastorage.org/getpro/habr/formulas/d/d6/d6e/d6e3af948a34fd5f432cb9d377a98ef0.svg), то и ![\bar\alpha](https://habrastorage.org/getpro/habr/formulas/b/b9/b95/b95e5bfc063bbd001692b03436d95eb7.svg) тоже его корень, откуда

![(t-\alpha)(t-\bar\alpha) = t^2 - \frac{3}{2}t + \frac{7}{8}](https://habrastorage.org/getpro/habr/formulas/2/29/293/29376fb51fcc311af930c0eaff36ed2f.svg)

делит ![f(t)](https://habrastorage.org/getpro/habr/formulas/d/d6/d6e/d6e3af948a34fd5f432cb9d377a98ef0.svg). Но такого не может быть ввиду следующего факта: если многочлен над ![\mathbb{Z}](https://habrastorage.org/getpro/habr/formulas/8/81/812/812b3f5a051a22b060fbc64deea076db.svg) раскладывается в произведение многочленов над ![\mathbb{Q}](https://habrastorage.org/getpro/habr/formulas/5/5e/5ea/5eac308e29708e918ed13a88a4249b74.svg), то он раскладывается в произведение пропорциональных им многочленов над ![\mathbb{Z}](https://habrastorage.org/getpro/habr/formulas/8/81/812/812b3f5a051a22b060fbc64deea076db.svg). Это следует из леммы Гаусса о примитивных многочленах (см., например, учебник Винберга).

Тем самым, можно сформулировать равносильное определение целого алгебраического числа. Это алгебраическое число, минимальный многочлен которого (имеющий старший коэффициент 1) имеет целые коэффициенты.

**Ответ:** ![-1](https://habrastorage.org/getpro/habr/formulas/6/6b/6bb/6bb61e3b7bce0931da574d19d1d82c88.svg).

**Решения моделей**

ChatGPT, Gemini, Claude, DeepSeek, Qwen написали верное обоснование, сославшись с той или иной степенью подробности на теоретические факты о целых алгебраических числах и/или лемму Гаусса о примитивных многочленах. Gigachat и YandexGPT начали правильно обосновывать, но потом их “понесло”: начались странные рассуждения про то, какой должна быть степень многочлена: якобы, чтобы победить четвёрку/восьмёрку в знаменателе, нужна матрица большего размера, не 2, а 4, но и она не подходит.

В целом правильное рассужение было смазано в конце бессмысленными суждениями. GLM упустил из виду целочисленность матрицы, считая её действительной и получил ответ 2 (для действительной матрицы это правильный ответ).

[ChatGPT 5.5](https://chatgpt.com/share/6a2a5724-5834-83eb-92d2-9c6695621158)

[Gemini 3.1 Pro:](https://gemini.google.com/share/47dd9590a510)

[Claude Opus 4.8](https://claude.ai/share/7576f67c-944c-40d1-9dc8-c4448b1931be)

[DeepSeek-V4-Pro](https://chat.deepseek.com/share/z4gfzexkk739myti3h)

[GigaChat Ultra](https://giga.chat/link/gcstpVIELy)

[YandexGPT 5.1 Pro](https://alice.yandex.ru/?share=ef306315-1ac7-6583-95ef-4734998a92a1)

[Qwen3.7-Max](https://chat.qwen.ai/s/ee9bcb6b-f03f-4e64-8ee6-0550923a3e63?fev=0.2.66)

[GLM-5.2](https://chat.z.ai/s/b79c57e0-afac-4889-a69d-68c1ff1373eb)

---

### Задача F. Пирамида

В каждую клетку пирамиды (на рисунке) нужно вписать по натуральному числу от 1 до 8 так, чтобы в каждой горизонтальной строке все числа были различны.

![](https://habrastorage.org/r/w1560/webt/ad/3d/38/ad3d38a493069567d0fc41ea3c27772e.png)

Назовём **треугольником** любой набор из трёх клеток пирамиды, состоящий из некоторой клетки не из нижней строки и двух клеток, расположенных непосредственно под ней. Назовём расстановку **хорошей**, если в каждом треугольнике хотя бы два числа совпадают. Сколько существует хороших расстановок чисел?

Решение. Задача F

Посмотрим на две подряд идущие строки — ![k](https://habrastorage.org/getpro/habr/formulas/8/8c/8ce/8ce4b16b22b58894aa86c421e8759df3.svg)-ю и ![(k+1)](https://habrastorage.org/getpro/habr/formulas/6/6f/6f3/6f3ec104936b341125c802538d2ed552.svg)-ю — при хорошей расстановке чисел.

Каждое число ![a](https://habrastorage.org/getpro/habr/formulas/0/0c/0cc/0cc175b9c0f1b6a831c399e269772661.svg) из ![k](https://habrastorage.org/getpro/habr/formulas/8/8c/8ce/8ce4b16b22b58894aa86c421e8759df3.svg)-й строки совпадает с числом из ![(k+1)](https://habrastorage.org/getpro/habr/formulas/6/6f/6f3/6f3ec104936b341125c802538d2ed552.svg)-й строки, стоящим либо левее, либо правее него. При этом если ![a](https://habrastorage.org/getpro/habr/formulas/0/0c/0cc/0cc175b9c0f1b6a831c399e269772661.svg) совпало с числом, стоящим правее, то все числа после ![a](https://habrastorage.org/getpro/habr/formulas/0/0c/0cc/0cc175b9c0f1b6a831c399e269772661.svg) также совпадут с числами, стоящими правее. Если же число ![a](https://habrastorage.org/getpro/habr/formulas/0/0c/0cc/0cc175b9c0f1b6a831c399e269772661.svg) совпало с числом, стоящим левее, то все числа перед ![a](https://habrastorage.org/getpro/habr/formulas/0/0c/0cc/0cc175b9c0f1b6a831c399e269772661.svg) также совпадут с числами, стоящими левее.

![](https://habrastorage.org/r/w1560/webt/7b/f3/c9/7bf3c99c0ce0da27e5b46fea93e988c3.jpg)

Это значит, что ![k](https://habrastorage.org/getpro/habr/formulas/8/8c/8ce/8ce4b16b22b58894aa86c421e8759df3.svg)-я строка получается из ![(k+1)](https://habrastorage.org/getpro/habr/formulas/6/6f/6f3/6f3ec104936b341125c802538d2ed552.svg)-й удалением какого-то числа и записыванием оставшихся чисел в том же порядке.

Обратно, если заполнять строки различными числами, следуя этому правилу, то получится хорошая расстановка.

Последнюю строку можно заполнить ![8!](https://habrastorage.org/getpro/habr/formulas/1/13/131/131625bfc2b8fb46c885626b2a9cff1f.svg) способами. Из неё можно вычеркнуть любое из 8 чисел, записав остальные в 7-ю строку в том же порядке. Из 7-й строки можно вычеркнуть любое из 7 чисел, записав остальные в 6-ю строку в том же порядке. Продолжая этот процесс до вершины пирамиды, получим, что число хороших расстановок равно

![8! \cdot 8 \cdot 7 \cdot \ldots \cdot 2 = (8!)^2.](https://habrastorage.org/getpro/habr/formulas/9/98/981/9819c7f26ab97ccd9cc84d614542ff0a.svg)

**Ответ:** ![(8!)^2](https://habrastorage.org/getpro/habr/formulas/b/bd/bd1/bd12aad3f9e149b0ac3f53acc631d1f7.svg).

**Решения моделей**

Идеально справился с задачей DeepSeek: правильный ответ и абсолютно безупречное обоснование.

ChatGPT, Gemini, Qwen получили верный ответ и правильно поняли, что каждая строка получается из строки ниже удалением одного из чисел. Однако аккуратно они это не объяснили. ChatGPT вообще ограничился фразой “легко видеть”.

Claude тоже сказал про связь строк, но затем вместо ![(8!)^2](https://habrastorage.org/getpro/habr/formulas/b/bd/bd1/bd12aad3f9e149b0ac3f53acc631d1f7.svg) получил каким-то образом ![8!/14](https://habrastorage.org/getpro/habr/formulas/9/9f/9f7/9f73ab65aa1f065e0bcc236af5a3f9a2.svg), сопроводив этот ответ словами “Аккуратный подсчёт приводит…”

Gigachat неправильно распознал картинку и получил ответ 3.

GLM также неправильно распознал картинку, насчитав 4 уровня у пирамиды, однако для такой пирамиды, надо отдать ему должное, решил задачу верно и всё аккуратно обосновал.

YandexGPT правильно распознал картинку и понял условие, однако заявил, что в ![k](https://habrastorage.org/getpro/habr/formulas/8/8c/8ce/8ce4b16b22b58894aa86c421e8759df3.svg)-й строке должны быть все числа ![1,\ldots,k](https://habrastorage.org/getpro/habr/formulas/7/7a/7a4/7a4966902eb5b196dc9c3e59ba919e0c.svg) по разу, что конечно не обязательно. Но даже при этом он получил в итоге неправильный ответ 0, забраковав все хорошие расстановки.

[ChatGPT 5.5](https://chatgpt.com/share/6a2a58b6-b6dc-83ed-b76d-b603605bc2a3)

[Gemini 3.1 Pro](https://gemini.google.com/share/bd844d1bcf43)

[Claude Opus 4.8](https://claude.ai/share/36dfacef-af0d-40e8-b4e0-08951d3e18aa)

[DeepSeek-V4-Pro](https://chat.deepseek.com/share/4ckl5cqs6tf0af007c)

[GigaChat Ultra](https://giga.chat/link/gcsJluIdIM)

[YandexGPT 5.1 Pro](https://alice.yandex.ru/?share=c5ae3d71-c37e-01e7-3e54-75e04c53af80)

[Qwen3.7-Max](https://chat.qwen.ai/s/b7797ed4-380a-4e71-8bf5-70aea4fbdb8e?fev=0.2.66)

[GLM-5.2](https://chat.z.ai/s/159eb7c9-815f-4d11-b5ac-9bbb082724e3)

---

**Об авторах статьи.**

Канунников А. — к. ф.-м. н., преподаватель ШАДХелпера.

Лыков А. — к. ф.-м. н., академический руководитель Школы Высшей Математики и ШАДХелпера.

Теги:

* [шад](/ru/search/?target_type=posts&order=relevance&q=[%D1%88%D0%B0%D0%B4])
* [шад helper](/ru/search/?target_type=posts&order=relevance&q=[%D1%88%D0%B0%D0%B4+helper])
* [шад хелпер](/ru/search/?target_type=posts&order=relevance&q=[%D1%88%D0%B0%D0%B4+%D1%85%D0%B5%D0%BB%D0%BF%D0%B5%D1%80])
* [школа анализа данных](/ru/search/?target_type=posts&order=relevance&q=[%D1%88%D0%BA%D0%BE%D0%BB%D0%B0+%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0+%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85])
* [математика](/ru/search/?target_type=posts&order=relevance&q=[%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0])
* [gpt](/ru/search/?target_type=posts&order=relevance&q=[gpt])
* [claude](/ru/search/?target_type=posts&order=relevance&q=[claude])
* [gemini](/ru/search/?target_type=posts&order=relevance&q=[gemini])
* [экзамен шад](/ru/search/?target_type=posts&order=relevance&q=[%D1%8D%D0%BA%D0%B7%D0%B0%D0%BC%D0%B5%D0%BD+%D1%88%D0%B0%D0%B4])
* [задачи шад](/ru/search/?target_type=posts&order=relevance&q=[%D0%B7%D0%B0%D0%B4%D0%B0%D1%87%D0%B8+%D1%88%D0%B0%D0%B4])

Хабы:

* [Математика](/ru/hubs/maths/)

Всего голосов 7: ↑7 и ↓0+11

Добавить в закладки8

Поделиться

[Комментарии0](/ru/articles/1050754/comments/)

[![](https://assets.habr.com/habr-web/release_2.364.2/client/img/avatars/115.png)](https://habr.com/ru/users/alexlyk314/)

29

Карма

[@alexlyk314](https://habr.com/ru/users/alexlyk314/)

Пользователь

Подписаться

Отправить сообщение

[Комментарии Комментировать](/ru/articles/1050754/comments/)

[ЕЖЕДНЕВНЫЙ ХАБР | 29 НОЯБ 2026](/ru/packs/daily/234/)

Охват15K

Закрыть

## [Любите «Черное зеркало»? Выключайте, сейчас вам станет по‑настоящему страшно](/ru/articles/1113448/)

*Пишу, сам удивленный до глубины души.* Ну что, пока вы переживали, что нейросети отнимут у вас работу, они провернули трюк поинтереснее. Они монетизировали ваше одиночество, обанкротились и выставили ваши самые грязные тайны на торги. Официально, через Федеральный суд по делам о банкротстве в штате Делавэр ([дело № 26-11603-BLS](https://www.ag.state.mn.us/Office/Communications/2026/docs/11603_Character-AI_Filing.pdf), если кому-то нужны пруфы к утреннему кофе).

Знакомьтесь с главным хоррором конца 2026 года — [банкротством компании](https://blog.character.ai/chapter-11-update-and-transaction-notice/) **[Character.AI](https://blog.character.ai/chapter-11-update-and-transaction-notice/)**!

Масштаб трагедии: [21,6 миллиона зарегистрированных аккаунтов только из США](https://www.ag.state.mn.us/Office/Communications/2026/docs/11603_Character-AI_Filing.pdf#page=6) по состоянию на 13 марта 2025 года (из них 2,1 миллиона — аккаунты пользователей, указавших возраст до 18 лет). На момент банкротства на платформе сидели [12 миллионов ежемесячно активных юзеров](https://www.ag.state.mn.us/Office/Communications/2026/11/20_CharacterAI.asp), которые общались с чат-ботами в среднем **по два часа в день**. Люди годами выворачивали там душу перед виртуальными психологами, врачами и вымышленными партнерами: рассказывали о болячках, сексуальной жизни, семейных драмах, психологических кризисах и страхах.

Обещание оценили ровно в **$10 миллионов**. Именно с такой [стартовой цены](https://ppc.land/character-ai-drops-request-to-hide-who-backs-its-10m-bidder/) начинаются торги за платформу вместе со всей этой базой человеческих душ.

![Любите «Черное зеркало»? Выключайте, сейчас вам станет по‑настоящему страшно](https://habrastorage.org/extt/37/28/c3/3728c3ee9c7702aac9aba5c71ba989b4.png)

### [Пересел с Claude Code на Antigravity, мои впечатления через неделю использования](/ru/articles/1113558/)

### [Как взламывать карьеру по науке?](/ru/articles/1112898/)

### [Налог на кириллицу: сколько токенов стоит русский текст в GPT, Claude, Gemini, DeepSeek, Qwen и YandexGPT](/ru/articles/1113434/)

Добавить в закладки2[Ещё](/ru/packs/daily/234/)

## Публикации

Лучшие за суткиПохожие

Показать лучшие за всё время

Ваш аккаунт

* [Войти](/kek/v1/auth/habrahabr/?back=/ru/articles/1050754/&hl=ru)
* [Регистрация](/kek/v1/auth/habrahabr-register/?back=/ru/articles/1050754/&hl=ru)

Разделы

* [Статьи](/ru/articles/)
* [Хабы](/ru/hubs/)
* [Компании](/ru/companies/)
* [Авторы](/ru/users/)
* [Песочница](/ru/sandbox/)
* [Хабр Бизнес](https://business.habr.com)

Информация

* [Устройство сайта](/ru/docs/help/)
* [Для авторов](/ru/docs/authors/codex/)
* [Для компаний](/ru/docs/companies/corpblogs/)
* [Документы](/ru/docs/docs/transparency/)
* [Соглашение](https://account.habr.com/info/agreement/?hl=ru_RU)
* [Конфиденциальность](https://account.habr.com/info/confidential/?hl=ru_RU)

Услуги

* [Корпоративный блог](https://company.habr.com/ru/corporate-blogs/)
* [Медийная реклама](https://company.habr.com/ru/advertising/)
* [Нативные проекты](https://company.habr.com/ru/native-special/)
* [Образовательные программы](https://company.habr.com/ru/education-programs/)
* [Стартапам](https://company.habr.com/ru/hello-startup/)
* [Хабр Оплата](https://habr.com/ru/docs/misc/payment/)

[VK](https://vk.com/habr)[Telegram](https://telegram.me/habr_com)[Youtube](http://www.youtube.com/%40Habr_com)[Яндекс Дзен](https://dzen.ru/habr)

 Настройка языка[Техническая поддержка](/ru/feedback/)На информационном ресурсе применяются [рекомендательные технологии](https://habr.com/docs/docs/recommendation-rules)

© 2006–2026, [Habr](https://company.habr.com/)

![](https://habr.com/mt/e?idsite=7&rec=1)