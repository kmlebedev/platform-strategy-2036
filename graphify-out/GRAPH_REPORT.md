# Graph Report - graph_input  (2026-11-29)

## Corpus Check
- Corpus is ~9,847 words - fits in a single context window. You may not need a graph.

## Summary
- 94 nodes · 126 edges · 7 communities
- Extraction: 65% EXTRACTED · 35% INFERRED · 0% AMBIGUOUS · INFERRED: 44 edges (avg confidence: 0.71)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Стратегия и пробелы
- Агентная экономика и мир
- 289-ФЗ, штрафы и 243-ФЗ
- Корпоративные платформы
- Конкуренция и регуляторы
- Данные: актив и доступ
- Поручения и Нацстратегия ИИ

## God Nodes (most connected - your core abstractions)
1. `Стратегия цифровых платформ до 2036` - 25 edges
2. `Агентная экономика` - 13 edges
3. `289-ФЗ о платформенной экономике` - 11 edges
4. `GigaNetwork` - 7 edges
5. `Прозрачность ранжирования и конкуренция` - 6 edges
6. `Агентная коммерция в США` - 6 edges
7. `Сделки ИИ-агентов` - 6 edges
8. `Данные как актив` - 5 edges
9. `Единые идентификаторы и совместимость` - 5 edges
10. `Сборка агентов без кода` - 5 edges

## Surprising Connections (you probably didn't know these)
- `289-ФЗ о платформенной экономике` --semantically_similar_to--> `DSA (ЕС)`  [INFERRED] [semantically similar]
  platform-strategy-2036_article.md → platform-strategy-2036_world.md
- `GigaChat 4` --conceptually_related_to--> `Агентная экономика`  [INFERRED]
  platform-strategy-2036_rf_agents.md → 01_strategy_reconstruction.md
- `Данные как актив` --semantically_similar_to--> `Data Act (ЕС)`  [INFERRED] [semantically similar]
  01_strategy_reconstruction.md → platform-strategy-2036_world.md
- `Единые идентификаторы и совместимость` --semantically_similar_to--> `Интероперабельность`  [INFERRED] [semantically similar]
  01_strategy_reconstruction.md → platform-strategy-2036_world.md
- `289-ФЗ о платформенной экономике` --semantically_similar_to--> `DMCCA 2024 (Великобритания)`  [INFERRED] [semantically similar]
  platform-strategy-2036_article.md → platform-strategy-2036_world.md

## Hyperedges (group relationships)
- **Стек агентной экономики: идентификация, сделка, ответственность** — agent_economy, agent_verification, a2a_platform, agent_liability [INFERRED 0.85]
- **Три стратегии на одном сроке: ИИ, автономные системы, платформы** — pr_1758, putin_update_ai_strategy, strategy_2036, association_autonomous [EXTRACTED 1.00]

## Communities (7 total, 0 thin omitted)

### Community 0 - "Стратегия и пробелы"
Cohesion: 0.12
Nodes (14): Экспертное управление Президента, Ассоциация «Национальные автономные системы», Транзакции Коммонса, 16 экспертных групп: 13 отраслевых и 3 сквозные, Форум будущих технологий, февраль 2027, Обезличивание и защита данных, МРГ по экосистемам цифровой экономики, День платформенной экономики 11.11.2026 (+6 more)

### Community 1 - "Агентная экономика и мир"
Cohesion: 0.14
Nodes (18): Сделки ИИ-агентов, Агентная экономика, Ответственность за агента, Anthropic Vendo, Китай: платформы, алгоритмы, данные, Агентная торговля в Синьцзяне, Сделка агентов через Ethereum, Газпром нефть (+10 more)

### Community 2 - "289-ФЗ, штрафы и 243-ФЗ"
Cohesion: 0.14
Nodes (16): AI Act (ЕС), Digital Omnibus 2026/1744, Ст. 14.69 КоАП: защита партнёров, Ст. 14.70 КоАП: ограниченные товары, 243-ФЗ об ИИ, 289-ФЗ о платформенной экономике, 295-ФЗ: штрафы для платформ, Партнёр платформы (+8 more)

### Community 3 - "Корпоративные платформы"
Cohesion: 0.15
Nodes (14): A2A-платформа, Алиса AI Про, Cloud.ru Evolution AI Agents, GigaChat 4, GigaCowork, GigaNetwork, Когнитрон, Минцифры (+6 more)

### Community 4 - "Конкуренция и регуляторы"
Cohesion: 0.18
Nodes (13): Верификация агента и цифровая подпись, Прозрачность ранжирования и конкуренция, DMA (ЕС), DSA (ЕС), ФАС, Гейткипер, Интероперабельность, MSCA (Япония) (+5 more)

### Community 5 - "Данные: актив и доступ"
Cohesion: 0.32
Nodes (7): Предел фирмы (Коуз), Данные как актив, Переносимость данных, Цифровой феодализм, Цифровые профили и согласия, Data Act (ЕС), Платный доступ к государственным данным

### Community 6 - "Поручения и Нацстратегия ИИ"
Cohesion: 0.53
Nodes (6): Комиссия по ИИ при Президенте, Поручения AI Journey 2025, Выступление на AI Journey 26.11.2026, Национальный план внедрения ИИ, Обновить Нацстратегию ИИ до 2036, План ЦОД: Росатом и Россети

## Knowledge Gaps
- **32 isolated node(s):** `Проект внесён в Правительство 23.11.2026`, `Срок 15.12.2026 по Пр-1758 п. 1б`, `Обезличивание и защита данных`, `16 сфер платформизации`, `Предел фирмы (Коуз)` (+27 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 37 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Стратегия цифровых платформ до 2036` connect `Стратегия и пробелы` to `Агентная экономика и мир`, `289-ФЗ, штрафы и 243-ФЗ`, `Корпоративные платформы`, `Конкуренция и регуляторы`, `Данные: актив и доступ`?**
  _High betweenness centrality (0.550) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `Агентная экономика` (e.g. with `Агентная торговля в Синьцзяне` and `GigaNetwork`) actually correct?**
  _`Агентная экономика` has 7 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Проект внесён в Правительство 23.11.2026`, `Срок 15.12.2026 по Пр-1758 п. 1б`, `Обезличивание и защита данных` to the rest of the system?**
  _32 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Стратегия и пробелы` be split into smaller, more focused modules?**
  _Cohesion score 0.11695906432748537 - nodes in this community are weakly interconnected._
- **Why does `Агентная экономика` connect `Агентная экономика и мир` to `Стратегия и пробелы`, `Корпоративные платформы`?**
  _High betweenness centrality (0.230) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `289-ФЗ о платформенной экономике` (e.g. with `DSA (ЕС)` and `243-ФЗ об ИИ`) actually correct?**
  _`289-ФЗ о платформенной экономике` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `Агентная экономика и мир` be split into smaller, more focused modules?**
  _Cohesion score 0.1437908496732026 - nodes in this community are weakly interconnected._