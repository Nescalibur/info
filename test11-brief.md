# NESCALIBUR — Test 11 implementation note

**Base:** `test10.html`  
**Preview:** `test11.html`  
**Reference visual study:** `design-lab/three-zone-concepts-v15.html`

Test 11 is a separate implementation of the requested Study 15 visual treatment. The original `test10.html` remains unchanged.

## 1. Header

- Study 15 DIAGONAL artwork: desktop and mobile picture sources are selected responsively.
- Header brand uses `logo-sword.png`, cropped only through its display wrapper (the source image itself is unchanged).
- The large headline is slightly smaller at compact desktop widths.
- The hero summary explicitly breaks after “регистрацией”; “усилия и реакции на сигнал.” stays together on the second line.
- The hero copy is constrained inside its image field and kept below the navigation.
- Mobile hero uses a 3:4 stage so the vertically art-directed background cannot collapse when its image is absolutely positioned.
- Original navbar scroll-hide script remains byte-identical and is connected by retaining the `.navbar` class.

## 2. “Что это”

- Uses `For_header/nescalibur_hires_4K_logo.png` (Git blob SHA: `21763e5a89e14f8c7a3b46f50d0d6abe7b50c978`).
- Desktop uses Study 15 PLATE: rectangular translucent panel over the left negative space.
- Mobile paragraph is a normal-flow block immediately after the station photograph. No overlap, negative margin, or translucent photo window.
- The approved copy is preserved verbatim:

> NESCALIBUR — станция измерения скоростно-силовых характеристик. Она переводит ощущения в данные и выводит результат на экран. Один тест занимает 10–60 секунд в зависимости от режима измерения. Ощущения остаются частью тренировки. Измерение помогает сопоставить их с зарегистрированным результатом и вернуться к тем же условиям при повторном тесте.

## 3. “Принципы”

- Desktop footwear photo: `For_header/_C0064.MP4_snapshot_00.07.826.jpg` (A-004; Git blob SHA: `a02e54fae1534d43f72cd867a907ca926f4492b3`).
- Mobile Study 15 hand/cube frame: `For_header/_C0071.MP4_snapshot_00.04.680.jpg` (Git blob SHA: `2d66942d8f2219e298b60a0f005a027eef8b4dc7`), rotated 90° counter-clockwise.
- Original three Principles card contents are retained.
- Removed only the requested sentence: “Причину изменений оценивают вместе с самочувствием, объёмом тренировок и условиями теста.”

## 4. Section headings

The five numbered section headings (What, Modes, Principles, Integration, FAQ) use one shared hierarchy in desktop and mobile modes:
- Desktop index: 22.32px computed size; title: 36px.
- Mobile index: 19px; title: 28px.
- Index remains JetBrains Mono and slightly smaller than the Space Grotesk title.

## 5. Integration cards

- All three integration cards inherit the `.card` class.
- Fill: `rgba(6,9,12,.86)`; border: `1px solid rgba(255,255,255,.14)`; padding: 30px.
- Heading, body and metric label computed typography was matched to the Principles cards (family, size, weight, line-height, colour and spacing).
- Tournament / sports-event card has a restrained red metric-tag and red-tinted CTA to distinguish the event format without adding a new visual colour system.
- CTA buttons keep an 8px radius.
- Cards have no photographic background.

## Preservation / scope proof

Only the navbar + hero region, What region, Principles wrapper/card sentence, integration-card classes and one final Study 15 CSS layer are changed.

The strict QA normalizes just those approved zones and the three `.card` / three `.metric` class additions; every other byte of the remaining document compares equal to `test10.html`.

All three original executable script blocks are byte-identical. Forms are unchanged. `index.html`, `styles.css`, and `test10.html` are unchanged.

## Browser QA

Playwright / Chromium checks passed:
- Strict normalized remainder comparison and byte-identical scripts.
- Desktop 1440px and compact desktop 1024px header geometry.
- Mobile 390×844: 520px-tall portrait hero, copy below nav and inside the image stage, no horizontal overflow.
- Mobile What copy follows the photo in normal flow with zero overlap margin.
- Desktop Principles source is A-004 footwear; mobile Principles uses A-009 and a -90° transform with cards overlaying the photograph.
- Integration card fill, border and inner text metrics match Principles after its `content-visibility:auto` section is activated.
- Original mode selector, FAQ accordion and integration lead modal interactions work.
- No JavaScript page errors.

Physical-device testing remains outstanding.


## Revision 2 — точечные замечания от 29.12.2026

В следующей ревизии обновлён только согласованный перечень областей:

- Верхняя плашка возвращена к HTML-разметке Test 10 посимвольно; отличается только StoneLogo.jpg → logo-sword.png. Панель полностью непрозрачная, без прозрачного градиента и blur.
- Дополнительная чёрная подложка снята с секции «Что это», сцены фотографии и текстового блока. Используется общий фон сайта; на мобильном копия остаётся обычным текстом сразу под изображением.
- Между hero и «Что это» вместо прежнего разделителя установлена анимированная красная вертикаль на базе scroll-indicator из основного index.html. Остальные разделители сделаны в том же красном акценте. Рамки карточек и остальные нейтральные контуры не перекрашивались.
- Изображение «Принципы» возвращено к исходной экспозиции: CSS-фильтры яркости/контраста удалены как на ПК, так и на телефоне.
- FAQ HTML восстановлен побайтно из секции faq-v8 файла test9.html; перенесены также все её FAQ-scoped CSS-правила и сохранён прежний accordion/tab JS.
- Карточки «Клубный пилот» и «Постоянное оснащение» используют текст Test 9. Убраны только буквальные символы маркера списка из содержимого: в Test 11 они дублировали визуальные CSS-маркеры. Тексты пунктов не менялись.
- CTA события изменён на «ПРИГЛАСИТЬ НА ТУРНИР», его блик сделан медленным, мягким и редким, без мигания всей кнопки; скругление сохранено.
- Основная фотография станции подрезана на 2 исходных пикселя по каждой боковой кромке CSS-клипом. Исходный файл не изменён.

### Revision 2 verification

- Navbar markup = Test 10, за исключением имени нового логотипа; computed background rgb(11, 11, 13), backdrop blur none.
- FAQ section HTML = Test 9 byte-for-byte; tabs and accordion tested.
- Club Pilot and Permanent Equipment copy = Test 9 text; six literal bullet glyphs removed only to prevent duplicate markers with the current CSS list marker.
- All three original script blocks remain byte-identical to Test 10.
- Strict scope comparison passed: all bytes outside the approved regions match Test 10.
- Chromium: desktop and 390×844 mobile; no page errors or horizontal overflow. What image/copy backgrounds are transparent; mobile text is in normal flow directly below the photo; Principles image filters are none; tournament shimmer is present; CTA radius is 8px.
- The final QA screenshots are attached to GitHub Actions run 52556955248. Automated browser emulation is not a substitute for testing on the physical phone and monitor.


## Revision 3 — выпуск 29.12.2026

В Revision 3 внесены только изменения из списка замечаний:

- Навигационная панель возвращена к визуальной логике основного index: полупрозрачная чёрная поверхность с blur 12px и исходной высотой 70px. На ПК используется sticky-позиционирование в потоке документа, поэтому навигация физически занимает место над hero и не закрывает верх изображения/куба. Состав ссылок адаптирован к разделам тестовой страницы; desktop-порядок соответствует index — «База знаний» перед «Сотрудничеством».
- Кнопка «СОТРУДНИЧЕСТВО» возвращена. На мобильном шторка использует кроп исходного sword-logo, сокращающий лишние чёрные поля; «СОТРУДНИЧЕСТВО» закреплено непосредственно слева от «Базы знаний». Остальные ссылки прокручиваются независимо и не сдвигают эти две кнопки.
- Вертикальная линия перед «Что это» имеет те же размеры и симметричный красный градиент, что и остальные разделители: 1×80px, прозрачные концы, цвет в центре. Анимация scroll сохранена.
- Формулировка изменена на «Проверить себя и отследить динамику».
- Четыре карточки режимов получили одинаковую высоту (82px на desktop, 88px на mobile). Для заголовка, тега, поясняющего текста и нижней строки телеметрической панели зарезервирована фиксированная геометрия; длинный текст не увеличивает секцию и остаётся внутри отведённой области.
- Скорость цикла блика кнопки приглашения на турнир увеличена вдвое: 12.8s вместо 6.4s.
- Заглушка формы заменена на полноценный интерфейс Signal Desk: двухколоночная desktop-композиция, компактный mobile-вариант, обязательные поля с inline-валидацией, маска российского номера +7 (999) 999-99-99, необязательное поле клуба/города, выбор направления, индикатор заполнения и сводка запроса.
- Все интеграционные CTA предварительно выбирают соответствующую категорию: клубный пилот, турнир или постоянное оснащение. Общая кнопка сотрудничества открывает форму без заранее выбранной категории.
- Отправка использует тот же Google Apps Script URL и контракт `action=site_lead`, `name`, `phone`, `club`, `goal`, что и основной index. Ошибка сети оставляет введённые данные в форме; подтверждение отображается только после положительного ответа сервиса.
- Добавлены состояние подтверждения, повторное открытие формы со сбросом статуса, закрытие по Escape/клику вне окна, блокировка прокрутки фона и возврат фокуса к исходной кнопке.

### Revision 3 browser QA

Результат GitHub Actions run 52566872386 — success.

- Desktop Chromium 1440×960: nav sticky, высота 70px, низ navbar = верх hero = 70px, фон rgba(11,11,13,0.8), blur 12px.
- Desktop: все четыре кнопки режима имеют высоту 82px; высота секции «Режимы» остаётся 785px на каждом переключении.
- Mobile 390×844: четыре кнопки имеют высоту 88px; высота секции остаётся 1447px во всех режимах.
- Mobile navigation: кнопки «Сотрудничество» и «База знаний» полностью видны одновременно на ширинах 390px и 320px; горизонтального переполнения документа нет.
- Форма проверена на desktop и mobile; проверены ошибки обязательных полей, маска телефона, подстановка трёх направлений, параметры запроса, success state и сброс статусной панели при повторном открытии.
- Для QA запрос к Google Apps Script был перехвачен и получил mock-ответ success. Реальная заявка не отправлялась, чтобы не создавать фиктивное обращение в рабочей базе.
- Ошибок JavaScript в браузере не обнаружено.

Проверка выполнена в Chromium-эмуляции; физическое тестирование на реальном телефоне и мониторе остаётся отдельным шагом.
