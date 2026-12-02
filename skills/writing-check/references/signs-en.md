# Признаки из английского эссе Википедии

*Источник: [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), викитекст прочитан 2026-11-10: все разделы с признаками, длинные примеры пролистаны. Это эссе, а не правило. Текст страницы распространяется под CC BY-SA 4.0, здесь пересказ, английские маркеры приведены дословно. Эссе часто меняют, поэтому даты у признаков указаны по нему.*

## Оговорки

- Детекторы (GPTZero, Pangram) лучше случайного угадывания, но ошибаются заметно. Высокий процент «ИИ» по детектору — не основание для удаления.
- Люди распознают плохо. По исследованию 2025 года — на уровне случайного угадывания; по другому — 57 % для ИИ-текстов и 64 % для человеческих. Эксперты, которые сами много пользуются моделями, находили 90 % при 3,3 % ложных срабатываний.
- Люди начинают писать как модели, обратное неверно.
- Модели различаются: что типично для GPT-5, не обязательно типично для Gemini или Claude. По наблюдениям эссе ответы Claude и Gemini короче и меньше рассуждают о «более широком контексте».

## Содержание

- **Значимость, наследие, тенденции:** *stands/serves as*, *is a testament/reminder*, *a crucial/pivotal/vital/key role/moment*, *underscores/highlights its importance*, *reflects broader*, *symbolizing its enduring/lasting*, *setting the stage for*, *marking/shaping the*, *represents a shift*, *evolving landscape*, *focal point*, *indelible mark*, *deeply rooted*.
- **Известность и упоминания:** *independent coverage*, *local/regional/national media outlets*, *cited/featured/profiled in*, *written by a leading expert*, *active social media presence*.
- **Ссылка на базы как доказательство:** *databases/records/listings identify [subject] as…*, *is listed in*, *his/her professional profile lists*.
- **Поверхностный анализ хвостом на -ing:** *highlighting/underscoring/emphasizing…*, *ensuring…*, *reflecting/symbolizing…*, *contributing to…*, *fostering…*, *valuable insights*, *align/resonate with*. Модели с поиском приписывают такие оценки названным людям («Roger Ebert highlighted…»), хотя в источнике этого нет.
- **Расплывчатая связь:** *in connection with*, *associated with* вместо прямого «был директором», «преподавал».
- **Обтекаемые ссылки и обобщения:** *Industry reports*, *Observers have cited*, *Experts argue*, *Some critics argue*, *several sources* (когда источник один-два), *such as* перед полным списком.
- **«Проблемы и перспективы»:** *Despite its… faces several challenges*, *Despite these challenges*, *Challenges and Legacy*, *Future Outlook*.
- **Раздел «Awards and recognition»** и вообще заголовки вида «X and Y».

## Язык и грамматика

- **«Словарь ИИ»** — слова, частота которых в текстах моделей подтверждена исследованиями: *additionally* (в начале предложения), *align with*, *boasts* (в значении «имеет»), *bolstered*, *crucial*, *deep dive*, *delve*, *emphasizing*, *enduring*, *enhance*, *fostering*, *garner*, *highlight* (глагол), *interplay*, *intricate/intricacies*, *landscape* (абстрактно), *meticulous/meticulously*, *pivotal*, *robust*, *showcase*, *tapestry* (абстрактно), *testament*, *underscore* (глагол), *valuable*, *vibrant*. Признак — плотность, а не одно слово.
- **Избегание *is/are*:** *serves as / stands as / marks / functions as / represents*, *boasts / features / maintains / offers* вместо *has*, *refers to* в первой фразе. В 2023 году частота *is* и *are* в научных текстах упала больше чем на 10 %.
- **Отрицательные параллелизмы:** *Not only… but…*, *It is not just…, it's…*, *Not X, but Y*, *no…, no…, just…*, и обратный порядок *Y rather than X* (особенно в выводе 2026 года).
- **Заголовок списка как имя собственное** в первой фразе статьи.
- **Правило трёх**, особенно там, где человек не стал бы украшать текст (описание правки).

## Оформление

Оформление заметок пользователя задаёт его стандарт (решено 2026-11-10).
- Заголовки с заглавной буквы у каждого слова (title case) вместо sentence case.
- Жирный шрифт в обычном тексте, иногда звёздочками Markdown.
- Вертикальные списки с жирным заголовком в начале строки.
- Неверные уровни заголовков: заголовок первого уровня с названием статьи или несколько заголовков первого уровня.
- Эмодзи в начале заголовков и пунктов.
- Типографские кавычки (“” и ’) вместо прямых.
- Длинные тире, обычно с пробелами вокруг (в английской типографике пробелов не ставят). Исследование июля 2026 года: из современных моделей только Claude ставит их чаще профессиональных авторов. С сентября 2026 года новые модели часто совсем не ставят тире, текст из одних запятых и точек — тоже признак.

## Фразы для собеседника

- **Совместная работа:** *a Wikipedia-style article*, *I hope this helps*, *Of course!*, *Certainly!*, *You're absolutely right!*, *Would you like…*, *is there anything else*, *let me know*, *here is a…*, *verify… before publishing*.
- **Оговорки о доступности источников:**
  - 2023–24: *it's important to note/remember*, советы читателю о безопасности и разных юрисдикциях;
  - 2024–25: *While specific details are limited/scarce*, *not widely documented*, *in the provided search results*, *based on available information*; домыслы вида «ведёт закрытый образ жизни»;
  - с середины 2026: *[claim] should be treated as… rather than…*, *does not by itself establish…*, *should not be confused with*. До июля 2026 года такие оговорки почти не встречались.
- **Заглушки:** незаполненные шаблоны фраз, даты `2025-xx-xx` в полях цитат, `INSERT_SOURCE_URL_##`, `INSERT_WEBSITE_URL_HERE`.

## Разметка и источники

- Markdown вместо викитекста. Самый однозначный признак — текст в блоке кода с тремя обратными кавычками, часто с подписью `wikitext`.
- Внутренние структуры чат-бота в тексте: `contentReference[oaicite:1]` у ChatGPT. Однозначный признак.
- Несуществующие категории и шаблоны.
- Ссылки, ISBN, DOI, книги без страниц, UTM-метки — в `sources.md`.

## Описания правок и сообщения коммитов

Описания правок, сгенерированные моделью, выдают слова *ensured that… adheres to*, *refined*, *enhanced*, *enriched*, *streamlined*, *improved*, *in compliance with*, *revised*, *clarity*, *flow*; *preserved/retained*, *avoided*, *aimed to*; *added sourced/verified information*, *improved attribution*. Для сообщений коммитов это значит: писать, что изменилось, а не что текст «улучшен».

## Признаки человеческого текста

По наблюдениям эссе человек чаще модели пишет:
- простые *there is a*, *it has a*;
- простые слова: *wrote* вместо *authored*, *moved* вместо *relocated*, *used* вместо *utilized*, *tried* вместо *attempted*, *died* вместо *passed away*;
- превосходные и определённые утверждения: *one of the best*, *is the only*, *was the first*;
- оговорки и усилители: *very*, *perhaps*, *tends to*;
- многословные связки: *as a result of*, *in order to*, *the fact that*.

## Признаки, которые не работают

- Безупречная грамматика: многие люди пишут грамотно.
- Смесь разговорного и официального стиля: так пишут технари, подростки, несколько авторов одной статьи.
- «Скучный» или «роботизированный» текст сам по себе.
- «Умные», академичные слова вообще. Признак касается только конкретных слов из списка.
- Связки (*Additionally*, *Consequently*) по отдельности.
- Отсутствие источников: так выглядят сотни тысяч статей, написанных до появления моделей.
- Странный викитекст: чаще ошибка визуального редактора или расширения браузера.
- Правильный викитекст.

## Устаревшие признаки

Встречались у старых моделей, у новых реже: рекламный тон (2023–2025), упоминания даты обучения (2022–2023), итоговые абзацы, отказы «as an AI language model», обрыв текста на полуслове, старые даты в `access-date`, синонимическая карусель. Тире — «2022 – сентябрь 2026».
