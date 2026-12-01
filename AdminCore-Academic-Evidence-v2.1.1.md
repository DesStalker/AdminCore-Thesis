# Технічна доказова база AdminCore v2.1.1

**Тема кваліфікаційної роботи** — «Модульна комп’ютерна система автоматизації адміністративно-технічних процесів». **Зріз** — 1 грудня 2026 року. **Контрольний коміт** — `b186785e22e9d9641c38ceb9ec1daaecf297466d`. [Дерево коду](https://github.com/DesStalker/AdminCore/tree/b186785e22e9d9641c38ceb9ec1daaecf297466d) · [Стабільний випуск](https://github.com/DesStalker/AdminCore/releases/tag/v2.1.1)

**Що підтверджує робота.** На одному сервері можна встановити незалежні пакети бізнес-модулів, надати їхні можливості браузеру та нативному клієнту і виконати спільну операцію з власниками даних у різних БД. Контрольний приклад — перехід від конкретного принтера до форми заявки, підтвердження користувачем, обробка заявки іншим працівником та доставка дозволеного сповіщення. Перевірка принципу розширюваності має окремий дослід із незалежним тестовим пакетом. Захищене постачання Windows-клієнта перевірене вже на остаточному сервері. 

**Що можна взяти до рукопису.** Для розділу про проєктування — межі компонентів, контракт і фізичні зв’язки таблиць. Для розділу про реалізацію — алгоритми та іменовані фрагменти з незмінними посиланнями. Для розділу про експеримент — умови, критерії, результат і обмеження відповідного історичного прогону. Показники лічильників принтера у симуляторі — тестовий вхід. Кількість одержувачів, код відповіді й збіг контрольних сум — спостережувані функціональні результати.

### Три опорні результати

| Версія та дослід | Спостереження | Що воно дозволяє стверджувати |
|---|---|---|
| RC.4, [E10](#e10) | Робочий Notifications та окремий тестовий пакет зареєстрували різні глобальні елементи в тих самих зібраних оболонках. | Контракт підтримує встановлення незалежного розширення із задекларованою точкою розміщення. |
| RC.4.1, [E12](#e12) | Для однієї події непризначеної заявки отримано 133 дозволені адресати: 130 спеціально доданих тестових записів і три наявні придатні облікові записи стенда. | Підтверджено повноту вибору перевіреної аудиторії. Дослід не вимірював затримку або одночасне навантаження. |
| v2.1.0, [E03](#e03) · v2.1.1, [E17](#e17) | У стенді з чотирма модульними ролями зафіксовано 4 успішні підключення до власних БД і 24 відхилені до інших БД. У фінальному випуску дві авторизовані ролі отримали ідентичний Windows Setup, після завершення сеансів запити з попередніми токенами одержали HTTP 401. | Обмеження перевірені на двох різних рівнях: доступ процесу до PostgreSQL і доступ клієнта до захищеного HTTP-ресурсу. |

### Навігація

[Походження доказів](#inventory) · [Архітектура і алгоритми ядра](#architecture) · [Модель даних і ER](#data-model) · [Програмні компоненти та прикладні алгоритми](#implementation) · [Вихідний код для додатків](#listings) · [Експерименти](#experiments) · [Матриця доказів](#matrix) · [Скриншоти](#screens) · [Матеріали для рисунків](#figures) · [Зовнішні джерела](#bibliography) · [Вимоги КНУТД](#knutd)

<a id="inventory"></a>

## Походження доказів і версії

**Правило інтерпретації.** Вихідний код показує, які операції програмно реалізовано. Сценарій тесту показує, як операцію перевіряють. Журнал чи протокол приймання свідчить про конкретний результат на конкретному стенді. Знімок фіксує видимий стан екрана. Для підтвердження запису в БД, відмови в доступі чи повторної доставки потрібен відповідний API- або SQL-результат. Нижче ці матеріали пов’язані в реєстрі.

**Основа матеріалів.** Архів випуску `AdminCore-Technical-2.1.1.zip` містить 202 файлові записи, зокрема редагований DOCX, Markdown-опис, технічні інструкції та копії доказів. SHA-256 прочитаного архіву — `a6b6e60cb8a1789b5985823b957c3386e29ccee7c983cf2b118178eec2349c75`. Для цього документа перевірено також фактичне дерево Git: `src/` — 76 файлів, `modules/` — 87, `tests/` — 93, `qa/` — 18, `deployment/` — 40, `docs/` — 219. Це кількості версійованих файлів, а не кількість тестових сценаріїв. Опис даних побудовано за DDL і міграціями. Для експериментів використано збережені журнали, протоколи й знімки екрана. Персональні записи з робочих таблиць не експортувалися. [Технічний пакет](https://github.com/DesStalker/AdminCore/releases/download/v2.1.1/AdminCore-Technical-2.1.1.zip) · [docs/prototype-2.1.md](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/prototype-2.1.md) · [docs/tools/technical-package.py](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/tools/technical-package.py)

**Робота з посиланнями.** Посилання на реалізацію ведуть до GitHub за точним комітом. Для відкриття приватного репозиторію та його релізів потрібен наданий власником доступ до AdminCore. Шляхи у квадратних дужках ведуть на версійовані файли. Для автономного читання використайте технічний пакет випуску. Нижче наведено перевірені шляхи всередині ZIP. Первинні файли, на які давні протоколи посилаються через каталог стенда `artifacts/`, залишаються **лише на відповідному стенді**. У перевіреному ZIP каталогу `materials/artifacts/` немає. Для підтвердження результатів у цьому реєстрі використано посилання на архівовані сценарії, протоколи та відбитки. Фінальну поведінку визначають код та маніфести відповідної версії. Наприклад, у заголовку історичного README Task Manager залишилось 1.3.2, тоді як випущений модуль має версію 1.4.1. [modules/Tasks/manifest.json](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/manifest.json) · [tests/final-release.py](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/tests/final-release.py)

**Доступ до доказів за межами робочого ПК.** Після завантаження [технічного пакета v2.1.1](https://github.com/DesStalker/AdminCore/releases/download/v2.1.1/AdminCore-Technical-2.1.1.zip) відкрийте відповідний файл у його складі. Для старішого етапу або сирого журналу, якого в ZIP немає, користуйтеся закріпленим посиланням у рядку експерименту.

| Матеріал | Точний шлях у ZIP |
|---|---|
| Редагований технічний опис | `AdminCore-2.1.1.docx` |
| Технічний опис у Markdown | `materials/docs/prototype-2.1.md` |
| Перевірка чистого контейнерного розгортання 2.1.0 | `materials/docs/evidence/final/docker.txt` |
| Інсталяція Windows 2.1.0, журнал і робоча область | `materials/docs/evidence/final/installer/install.json`<br>`materials/docs/evidence/final/installer/setup-workspace.png` |
| Системне сповіщення у гостьовій Windows, RC.4.1 | `materials/docs/evidence/rc4.1/native/unread-toast.png` |
| Захищене поширення 2.1.1, Chromium та контейнер | `materials/docs/evidence/v2.1.1/web/results.json`<br>`materials/docs/evidence/v2.1.1/docker.txt` |
| Захищене поширення 2.1.1, фактичні скриншоти | `materials/docs/evidence/v2.1.1/web/login.png`<br>`materials/docs/evidence/v2.1.1/web/workspace-download.png` |
| Протокол збереження даних при оновленні до 2.1.1 | `materials/docs/evidence/v2.1.1/oci.txt` |


| Зріз | Для чого його використовувати |
|---|---|
| [Етап 1, v1.0.0-stage1](https://github.com/DesStalker/AdminCore/commit/042596711909c0f41d6be1497c92d7dc69357ba3) | Життєздатність початкового контракту та незалежного Notes, два клієнти, власна БД. [docs/stage-1.md](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/stage-1.md) |
| [Етапи 2–4, v2.0.0](https://github.com/DesStalker/AdminCore/commit/53cdb0b5db46692d38768ebeade39153767dfb44) | Поява Tasks, Printers, Collector і взаємодії через Kernel. [docs/stages-2-4.md](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/stages-2-4.md) |
| [RC.1](https://github.com/DesStalker/AdminCore/commit/dee0fd57d600980ea17af3210cbb0287ca2462aa) і [RC.2](https://github.com/DesStalker/AdminCore/commit/1e8cb85ec334eb75660639aeaa865806b4f05dbb) | Приймання клієнтів, симуляції, груп доступу і багатоджерельних згадувань. [docs/stage-5.md](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/stage-5.md) · [docs/rc2.md](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/rc2.md) |
| [RC.3](https://github.com/DesStalker/AdminCore/commit/de077dc2fecf5b06ab94a2955a18fcb673ead086) — [RC.3.4](https://github.com/DesStalker/AdminCore/commit/5718508779c233c6c27bdccad56753d779e89165) | Встановлювані постачальники посилань, редактори згадувань і прав, ізольовані нативні перевірки. [docs/rc3.md](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/rc3.md) · [docs/rc3-inline.md](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/rc3-inline.md) · [docs/rc3-4.md](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/rc3-4.md) |
| [RC.4](https://github.com/DesStalker/AdminCore/commit/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045) і [RC.4.1](https://github.com/DesStalker/AdminCore/commit/c37a09f96105572f88355df955e4a60c64eb6061) | Shell Extensions, окремий Notifications, Outbox, автоматичне призначення, початкові дозволи та подія нової непризначеної заявки. [docs/rc4.md](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/rc4.md) · [docs/rc4-1.md](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/rc4-1.md) |
| [v2.1.0](https://github.com/DesStalker/AdminCore/commit/de49b937767abcce6f6acd57324e100e386f9722) | Чиста інсталяція Docker, резервування та відновлення, Windows Setup. Публічне на той час завантаження характеризує попередню політику. [docs/evidence/final/docker.txt](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/final/docker.txt) |
| [v2.1.1](https://github.com/DesStalker/AdminCore/commit/b186785e22e9d9641c38ceb9ec1daaecf297466d) | Видача Desktop після входу, перевірка спільного кешу, Range і відкликання сеансу. Зміна серверного коду — [c2b4ee3](https://github.com/DesStalker/AdminCore/commit/c2b4ee3cf390a028422c8389b3e215153a8a5b40), зібрана DLL має `2.1.1+ca1df3c94e87e3750ddf19410365bc5ed4f997e5`. Контрольний коміт випуску містить також документацію і докази. [docs/evidence/v2.1.1/oci.txt](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/oci.txt) |

<a id="architecture"></a>

## Архітектура та контракти фінальної реалізації

### Структурна схема і розміщення компонентів

AdminCore має два самостійні клієнти, один сервер застосунку й один екземпляр PostgreSQL з кількома базами. Web Host віддає файли оболонки, а маршрути API — компоненти доступних модулів. Web і Desktop надсилають однакові бізнес-команди. Локальний збирач принтерів є третім клієнтом API зі своїм обліковим записом. На сервері завантажені модулі працюють як довірені .NET-компоненти одного процесу. Їхні БД мають окремих власників. Межа облікових даних PostgreSQL не є межею безпеки виконання довільного коду в процесі. [Точка композиції сервера](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/Program.cs#L24) · [Контракт серверного модуля](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Contracts/Modules.cs#L6) · [Конфігурація Compose](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/docker/compose.yaml)

```mermaid
flowchart LR
  W["Web Client<br/>браузер"] -->|HTTPS| P["Caddy або зовнішній reverse proxy"]
  D["Desktop Client<br/>Windows, Avalonia"] -->|HTTPS| P
  C["Локальний Collector<br/>IPP/IPPS або симуляція"] -->|HTTPS| P
  P --> S["AdminCore.Server<br/>Web Host, User API, Admin API"]
  S --> A["Accounts<br/>сеанси та права"]
  S --> K["ModuleKernel<br/>каталог, Broker, життєвий цикл"]
  S --> E["ModuleEventWorker"]
  E --> K
  A --> DB0[("Core DB")]
  K --> DB0
  K --> F["Каталог установлених компонентів"]
  K --> B1["Tasks.Backend"]
  K --> B2["Printers.Backend"]
  K --> B3["Notifications.Backend"]
  K --> B4["Notes.Backend"]
  B1 --> DB1[("БД Tasks")]
  B2 --> DB2[("БД Printers")]
  B3 --> DB3[("БД Notifications")]
  B4 --> DB4[("БД Notes")]
```

Стрілка від Kernel до бізнес-компонента означає вибір і виклик обробника в пам’яті. Дані для цього виклику належать БД відповідного модуля. Caddy завершує TLS; у Docker існує також конфігурація з API на loopback для вже наявного reverse proxy. У режимі IPP/IPPS збирач опитує пристрій або протокольний стенд у локальній мережі. У режимі симуляції він генерує спостереження всередині свого процесу. Повторювати вмонтований у модуль UI чи схему його предметних даних в обох оболонках не потрібно. [Нативний проксі](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/Caddyfile) · [Режим зовнішнього проксі](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/docker/compose.proxy.yaml) · [Робочий цикл збирача](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/collector/Program.cs)

### Діаграма залежностей і внутрішня будова Kernel

```mermaid
flowchart TD
  S["AdminCore.Server"] -->|ProjectReference| K["AdminCore.Kernel"]
  K -->|ProjectReference| T["AdminCore.Contracts"]
  B["Backend окремого пакета"] -->|ProjectReference| T
  K -.->|LoadBackend, реєстрація делегатів| B
  DS["AdminCore.Desktop"] --> DT["AdminCore.Desktop.Contracts"]
  DM["Нативна DLL пакета"] --> DT
  DS -.->|DesktopComponent.OpenAsync| DM
  WS["AdminCore.Web"] -.->|import та customElements| WM["JS із пакета"]
  WM -.->|client.invoke, navigate, signal| WS
```

Суцільні стрілки на схемі залежностей показують посилання .NET-проєктів, пунктирні — зв’язування під час виконання або виклики клієнтського інтерфейсу. Залежності від конкретного бізнес-модуля є у відповідного тесту та пакувальника. У серверної і клієнтських оболонок таких посилань на бізнес-збірки немає. [Серверний проєкт](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/AdminCore.Server.csproj) · [Проєкт Kernel](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/AdminCore.Kernel.csproj) · [Проєкт Desktop](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Desktop/AdminCore.Desktop.csproj) · [Приклад залежностей Tasks Backend](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/Tasks.Backend.csproj) · [Контракт Web](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Web/contracts/module-api.d.ts)

| Компонент | Стан і відповідальність | Місце реалізації |
|---|---|---|
| Реєстр інсталяцій | `ac_installations` зберігає стан між запусками. `Installed` відтворює запис; `Runtime` додатково містить контекст завантаження, словники делегатів дій/можливостей та інтерфейси подій. `SetRuntime` замінює посилання на словник копією з оновленим записом. | [ModuleKernel.InitializeAsync, List, SetRuntime](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L11) |
| Керування доступом до реєстру | Довгоживучий сеанс PostgreSQL утримує advisory lock, що виключає друге ядро для тієї самої Core DB. Усередині процесу `SemaphoreSlim(1,1)` серіалізує операції життєвого циклу, верхньорівневі модульні виклики, читання файлів модуля і крок доставки події. Читання списку використовує опублікований словник. | [ModuleKernel.InitializeAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L41) · [DispatchAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L342) · [DispatchEventsAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.Events.cs#L38) |
| Імпорт і реєстрація | Читання ZIP, валідація маніфесту, канонічні імена на диску, завантаження Backend та звірка його фактичних реєстрацій. | [Package.ReadAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Package.cs#L13) · [Manifest.Parse](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Model.cs#L48) · [ModuleKernel.LoadBackend](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L198) |
| Provisioner | Створює та видаляє тільки ідентифіковані ресурси інсталяції; готує клон БД для міграції; формує підключення прикладної ролі. | [Provisioner.CreateAsync і RemoveOwnedAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Provisioner.cs#L23) · [MigrateCloneAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Provisioner.Upgrade.cs#L35) |
| Broker | Вибирає публічний обробник, переносить контекст користувача й дозволів у вкладений виклик, опитує постачальників посилань та забезпечує повторну перевірку джерела події. | [ModuleKernel.Broker і CallAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L350) · [SearchReferences](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.References.cs#L27) |
| Серверні політики поза Kernel | `Accounts` керує ідентичністю, правами й сеансами. Хост передає Kernel делегати пошуку працівників, відбору одержувачів та початкових дозволів. `ModuleEventWorker` запускає обробку черг. Це залежності, надані хостом через контракт. | [Ініціалізація хоста](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/Program.cs#L24) · [ModuleEventWorker.ExecuteAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/ModuleEventWorker.cs#L7) |

### Склад .acmod та сумісність

`.acmod` — ZIP з кореневим `manifest.json`. Для Tasks 1.4.1 маніфест задає `backend/Tasks.Backend.dll` і тип `Tasks.Backend.TasksModule`, `web/tasks.js` і тег `ac-tasks`, `desktop/Tasks.Desktop.dll` і тип `Tasks.Desktop.TasksView`, `database/init.sql` та карту `upgrades` з SQL-файлами для конкретних вихідних версій. Установлений каталог, названий за UUID, містить `backend.dll`, `web.js`, `desktop.dll`, `database.sql`, `manifest.json` та оголошені `upgrade-<версія>.sql`. Додатковий довільний вміст архіву не публікується імпортером. [Робочий маніфест Tasks](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/manifest.json) · [Package.WriteAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Package.cs#L83)

| Частина контракту | Перевірка та призначення |
|---|---|
| Ідентичність пакета | `id` довжиною до 40, нижній регістр, без крапки; `name` до 100 символів; `version` має три числові компоненти. `webTag` відповідає формату імені Custom Element із дефісом. Код забороняє конфлікт ідентифікаторів інсталяцій і тегів різних модулів. |
| Точки входу і права | `permission` задає базовий дозвіл у просторі імен модуля. `capabilities` перелічує публічні можливості. У v2 `actionPermissions`, `capabilityPermissions` зіставляють кожну операцію з конкретним правом. Обидві карти обов’язкові; під час завантаження набір ключів звіряють з делегатами. У v1 діє базове право. |
| Додатковий опис | `referenceProviders` декларує тип об’єкта, функції пошуку/перевірки, назву категорії та іконку. `features` і `permissionLabels` описують керовані функції та параметри доступу. `initialPermissions` у v2 може містити лише власне базове право модуля. |
| Розширення і події | `showInMenu` початково істинне; `shellExtensions` задає до 16 контрольованих елементів. `eventTypes` задає до 64 локальних видів подій, `receivesEvents` позначає приймач. Ядро звіряє оголошення з `IModuleEventSource` та `IModuleEventSink` у Backend. |
| Валідація файлів | До 100 записів, до 16 МіБ на вхідний архів і сукупний оголошений розпакований обсяг. Маніфест до 64 КіБ, SQL-файл до 1 МіБ. Перевіряються шляхи й розширення, дублікати без урахування регістру, фактична межа під час читання. За PE-метаданими перевіряється існування оголошеного типу Desktop; SHA-256 Desktop DLL записується в Core DB. |
| Довіра | Адміністративний маршрут приймає контрольовано імпортований пакет. Перевірки ZIP, типів і хешу забезпечують коректність структури та цілісність. Криптографічної схеми підписування бізнес-пакетів у цьому контракті немає. |

[Manifest.Parse та обмеження полів](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Model.cs#L48) · [Package.ReadAsync та DesktopHash](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Package.cs#L13) · [ModuleKernel.LoadBackend](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L198)

Версію продукту, версію модуля й контракт клієнта треба наводити окремо. Сервер/Web мають версію 2.1.1, Windows Setup і portable — 2.1.0. Для захищеного REST клієнт надсилає `X-AdminCore-Api` зі значенням 1 або 2; фінальні оболонки використовують 2. Каталог для API 1 відфільтровує модулі API 2. При зверненні клієнта до компонента, дії чи можливості v2 точна `X-AdminCore-Module-Version` порівнюється зі встановленою версією під блокуванням; пропуск або розбіжність дає 409. Несумісний протокол на захищеному маршруті дає 426 для чинного сеансу. Для внутрішнього Broker точне значення версії можна передати явно. [Program.Catalog і ModuleVersion](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/Program.cs#L132) · [ModuleKernel.Require](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L277) · [MatchVersion](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.Lifecycle.cs#L12)

Поле `desktopContract` — мінімальна версія інтерфейсу нативної оболонки. Чинний Desktop надсилає `X-AdminCore-Desktop-Contract: 5`. На запит DLL із нижчою доступною версією сервер повертає 426. У `docs/module-contract.md` наведено й попередні етапи еволюції контракту; актуальний заголовок встановлює `ServerSession`. [ServerSession](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Desktop/ServerSession.cs#L67) · [Program, видача компонента](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/Program.cs#L157) · [ReadAssetAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L301)

| Установлюваний робочий пакет | API / мінімальний Desktop-контракт | Відмінна можливість |
|---|---|---|
| [Notes 1.2.1](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notes/manifest.json) | 1 / 2 | `notes.use` і `notes.count`, клієнт попереднього контракту |
| [Task Manager 1.4.1](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/manifest.json) | 2 / 4 | Дозволи дій, чернетки, структуровані згадування, `tasks.prefill` |
| [Printer Monitoring 2.4.0](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/manifest.json) | 2 / 3 | Постачальник посилань і керована видимість дії для заявки |
| [Notifications 1.0.1](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notifications/manifest.json) | 2 / 5 | Shell Extensions, приймання подій, початковий відкличний доступ |

### Алгоритм життєвого циклу модуля

**Встановлення.** Вхід — автентифікований запит адміністратора, потік ZIP та цільова Core DB із provisioner. Після перевірки контейнера та маніфесту сервер захоплює семафор, перевіряє сеанс власника Kernel і відсутність конфлікту `id` або `webTag`. Генерує `install_key` і випадковий пароль. Перший постійний запис у `ac_installations` містить `preparing=true`. Ядро записує компоненти у власний каталог і пробує створити Backend та його таблиці делегатів. Provisioner транзакційно створює та маркує роль, перевіряє відсутність доступу до вже наявних БД. Далі окремою командою створює БД з вимкненими підключеннями, застосовує ACL і виконує початковий SQL транзакційно під роллю модуля. Остання транзакція Core DB застосовує політику початкового дозволу та скидає `preparing`. Після commit з’являється запис `Runtime`, доступний для виклику. [ModuleKernel.ImportAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L101) · [PublishRegistrationAsync і CompensateAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L160) · [Provisioner.CreateAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Provisioner.cs#L23)

```mermaid
sequenceDiagram
    participant A as Адміністратор
    participant K as Kernel
    participant C as Core DB
    participant F as Каталог компонентів
    participant P as Provisioner і PostgreSQL
    A->>K: POST import, байти .acmod
    K->>K: Валідація, перевірка власника та колізій
    K->>C: INSERT запису preparing=true
    K->>F: Запис файлів у каталог UUID
    K->>K: Створення типу Backend, звірка делегатів
    K->>P: Роль, закрита БД, ACL, SQL під роллю модуля
    alt Успіх
        K->>C: Початкові дозволи, preparing=false, COMMIT
        K->>K: Опублікувати Runtime
        K-->>A: ModuleInfo
    else Помилка підготовки
        K->>C: Знову прочитати preparing на новому з'єднанні
        opt preparing досі true
            K->>P: Прибрати власні БД і роль за маркером
            K->>F: Прибрати каталог спроби
            K->>C: Видалити запис підготовки
        end
        K-->>A: Код помилки
    end
```

**Відновлення імпорту.** Повторна перевірка `preparing` відрізняє неопубліковану спробу від ситуації «COMMIT відбувся, відповідь не отримана». Перед знищенням БД перевіряються маркер власної ролі та фактичний власник БД. Якщо очищення тимчасово неможливе, запис лишається для наступного запуску. `InitializeAsync` спочатку відновлює оновлення, потім опрацьовує `preparing`, завантажує доступні активні записи. Для інсталяції з пошкодженими файлами, невірним хешем Desktop чи недоступною БД її `enabled` може бути істинним, а `available` — хибним; інші модулі можуть працювати. [ModuleKernel.InitializeAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L41) · [LoadReadyAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L230) · [Provisioner.RemoveOwnedAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Provisioner.cs#L59)

**Оновлення.** Вхід — встановлений модуль, очікувана поточна версія, пакет із вищою тричастинною версією, тим самим `id` та прямим записом `upgrades[поточнаВерсія]`. Зниження рівня API заборонене. Алгоритм публікує нові компоненти спільно з рішенням про фізичний клон БД. Ключ і роль інсталяції зберігаються. [ModuleKernel.UpgradeAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.Lifecycle.cs#L32) · [Provisioner.MigrateCloneAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Provisioner.Upgrade.cs#L35)

```text
1. Взяти семафор, перевірити версії, стан відновлення і доступність назви Web Component.
2. Записати ac_upgrades(install_key, stage_key, previous_folder, manifest, desktop_sha256).
3. Записати нові файли в каталог stage_key, перевірити завантаження Backend.
4. Припинити нові підключення до робочої БД, очистити пул і завершити підключення її ролі.
   CREATE DATABASE acstage… TEMPLATE acdb…; встановити ACL.
5. У транзакції клона виконати SQL, призначений для точного переходу з поточної версії.
6. В одній транзакції системного каталогу перейменувати acdb… → acprev… і acstage… → acdb…;
   дозволити підключення до нового acdb….
7. SettleUpgradeAsync: якщо asset_key вже новий АБО існує власне acprev…, завершити
   публікацію нового маніфесту/каталогу і прибрати попередні ресурси.
   Інакше прибрати підготовлений клон і його файли, відкрити попередню БД.
8. Очистити ac_upgrades. Зберегти попередній прапорець enabled.
```

Помилка SQL до перейменування залишає попередню версію і дані, а збій процесу після атомарного перейменування допускає завершення нового стану при наступному старті. Тимчасово недоступне сховище може відкласти узгодження, спричинити 503 та позначення інсталяції у `unresolved`. Початковий запис журналу й транзакція перейменування дають дві незалежно спостережувані ознаки для відновлення. Модель не потребує розподіленої транзакції між Core DB та БД модуля. [ModuleKernel.RecoverUpgradesAsync і SettleUpgradeAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.Lifecycle.cs#L101) · [Provisioner.FinishCloneAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Provisioner.Upgrade.cs#L80)

**Вимкнення/ввімкнення.** Вхід — `id` та цільове булеве `enabled`. Після перевірок ядро або створює запис Runtime без обробників, або викликає `LoadReadyAsync`, перевіряючи наявність Web, SHA-256 Desktop DLL, підключення до БД та тип Backend. Після зміни прапорця в БД оновлюється каталог і подається запит на вивантаження старого контексту. Дані та файли інсталяції зберігаються. Ідентичний уже виконаний стан допускає повторний виклик. [ModuleKernel.SetEnabledAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L245)

**Видалення.** Вхід — `id`, поточна версія та заголовок `X-Confirm-Module`, рівний точному `id`. Після перевірки Kernel записує `preparing=true, enabled=false`, вилучає запис із активного каталогу, відпускає контекст та запускає перевірене очищення ресурсів інсталяції. Повертається 204 після успіху. Невідповідність підтвердження дає 400, застаріла версія — 409, записана операція з недоступним очищенням — 503 з повтором під час старту. [Маршрути життєвого циклу](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/Program.cs#L202) · [ModuleKernel.DeleteAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.Lifecycle.cs#L149)

### Динамічне завантаження і керування доступом

На сервері `LoadBackend` створює `AssemblyLoadContext(isCollectible: true)`, завантажує збірку з потоку, знаходить тип з маніфесту й створює `IAdminCoreModule`. На клієнті `DesktopComponent.OpenAsync` обчислює простір кешу як SHA-256 URI сервера, перевіряє метадані та байти DLL за SHA-256, за потреби завантажує компонент, пише тимчасовий файл і переміщує на остаточне місце. Пам’яттєвий кеш має ключ `(origin, digest)`. Компонент створюється через `IDesktopModule.CreateView(IModuleClient)` і повертає нативний `Avalonia.Controls.Control`. Нативні збірки кешуються до завершення процесу; виклик `Unload` серверного контексту також не засвідчує негайне звільнення всіх об’єктів. [ModuleKernel.LoadBackend](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L198) · [DesktopComponent.OpenAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Desktop/DesktopComponent.cs#L20) · [IDesktopModule.CreateView](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Desktop.Contracts/IDesktopModule.cs#L7)

Web-оболонка отримує `/api/modules/{id}/assets/web` із правами та версією, створює тимчасовий Blob URL, завантажує код через `import`, відкликає URL й перевіряє зареєстрований `customElements` тег. При монтуванні новий елемент отримує інтерфейс `client` із діями, навігацією та сигналом відміни. Кеш реєстрації пов’язує тег із `id/version`. Якщо код із цим тегом іншої версії вже зареєстрований у документі, оболонка пропонує перезавантажити сторінку. Обидві оболонки опитують heartbeat з інтервалом 15 с. На сервері перевірка чинного права виконується вже в момент запиту. [AdminCoreShell.registerComponent і createPanel](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Web/client/app.ts#L597) · [AdminCoreShell.heartbeat](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Web/client/app.ts#L196) · [WorkspaceView](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Desktop/WorkspaceView.cs) · [ServerSession.HeartbeatAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Desktop/ServerSession.cs#L118)

**Алгоритм фактичних дозволів.** Вхід — Bearer-токен, маршрут, версія API, чинні записи користувача, груп і системного обмеження. Пароль перевіряє `PasswordHasher`. Після успішного входу сервер видає 32 випадкові байти у шістнадцятковому представленні; у БД зберігаються лише SHA-256 токена та строк дії 8 годин. Вихід алгоритму авторизації — актуальний контекст `Account`/`ModuleActor` для запиту або конкретний статус помилки. [Accounts.LoginAsync, ResolveAsync та LogoutAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/Accounts.cs#L107) · [Accounts.Effective](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/AccountManagement.cs#L10) · [Middleware доступу](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/Program.cs#L89)

```text
u ← активний обліковий запис із сеансу за SHA256(token), expires_at > now()
якщо u відсутній → 401
якщо маршрут адміністративний і u.is_admin = false → 403
якщо доступ звичайних користувачів обмежений і u звичайний і маршрут не logout → 503
якщо X-AdminCore-Api не належить {1,2} → 426
E(u) ← DISTINCT(прямі permissions[u] ∪ права всіх груп u)
Allows(u,p) ← u.is_admin АБО p ∈ E(u)
для модуля перевірити Allows(u,base); для операції v2 також Allows(u,action_or_capability_permission)
бізнес-обробник перевіряє доступ до конкретного об’єкта за своїми правилами
```

Зняття прямого права зберігає фактичний доступ, якщо право лишилося у групі або обліковий запис є адміністративним. Реєстр груп і права перечитуються для чинного токена. Зміна пароля та деактивація видаляють сеанси користувача. Власне `logout` видаляє один хеш токена. Окремий механізм `feature_visibility` керує видимістю вже дозволеної функції у клієнті. [Accounts.InitializeAsync, core_grants](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/Accounts.cs#L65) · [Accounts.EditAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/AccountManagement.cs#L86) · [Web createPanel](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Web/client/app.ts#L633)

**Алгоритм початкового дозволу.** Вхід — оголошене API v2 власне базове право модуля, користувачі та попередні `core_initial_decisions`. Під блокуванням таблиці облікових записів транзакція реєстрації розглядає кожне поєднання користувача та дозволу. На свіжій інсталяції для активних звичайних користувачів уже наявний прямий/груповий дозвіл позначається `preserved`, за його відсутності створюється `granted` і право додається до прямих. Під час оновлення для відсутнього права з невідомою історією створюється `review`. Наявний запис рішення пропускається (`ON CONFLICT DO NOTHING`). Новий звичайний користувач отримує початкові права зареєстрованих пакетів без стану `preparing`; та сама перевірка виконується при активації або переході адміністратора до звичайного статусу. Вимкнений, але встановлений модуль може мати збережене початкове право; сервер блокує його виклики за станом модуля. Навмисне зняття прямого права записує `preserved`. Явне рішення адміністратора обробляє лише `review`. Для Notifications стандартним правом є `notifications.view`. [Accounts.ApplyDefaultsAsync, RememberDirectEditsAsync, DecideInitialAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/InitialPermissions.cs#L16) · [Створення облікового запису](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/Accounts.cs#L75) · [Public registration та інсталяційна політика](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L160)

### Міжмодульний виклик та посилання на об’єкти

**Алгоритм Broker.** Вхід — `moduleId`, ім’я зареєстрованої можливості, JSON, початковий `ModuleActor`, за потреби точна версія. На зовнішньому вході `DispatchAsync` захоплює семафор. Вкладений Broker передає того самого суб’єкта й делегат перевірки дозволів, збільшує глибину та викликає `CallAsync` без повторного захоплення семафора. Алгоритм знаходить інсталяцію, перевіряє базове право, стан доступності, версію, наявність можливості й у v2 право на операцію. Цільовий обробник отримує `ModuleCall` із підключенням **до власної БД**, поточним суб’єктом та Broker. Повертається JSON або контрольована помилка. Понад 12 рівнів глибини — 409, невідомий модуль/обробник — 404, брак прав — 403, вимкнений модуль, доступний за правами, — 503. Помилки предметних даних, заборони, відсутності та конфлікту мають відображення на 400/403/404/409. Інший збій обробника повертає 503. [ModuleKernel.Require](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L277) · [DispatchAsync, Broker, CallAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L342) · [IModuleBroker](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Contracts/Modules.cs#L54)

**Алгоритм пошуку.** Постачальник оголошує тип та дві окремі можливості — пошук і отримання за ключем. Реєстр проходить доступні модулі в порядку `id`, залишає постачальників за умови одночасного доступу до базового права і обох можливостей. На вхід загального пошуку надходить рядок до 120 символів без керівних символів; дія Tasks застосовує ще й власну межу 100 символів. Послідовний виклик кожного постачальника одержує `limit=20` і сигнал кооперативної відміни через 2 с. Ядро нормалізує `entityId`, `displayName`, `subtitle`, додає тип, модуль та іконку з метаданих і усуває дублікати ідентифікатора всередині відповідної групи результатів. Результати чергуються по одному з кожної групи, до 50 загалом. Загальний пошук може повернути часткову відповідь за відмови постачальника. Вибрана відсутня категорія дає 404, збій запиту вибраної доступної категорії — 503. Час у 2 с стосується одного виклику та залежить від обробки cancellation, а не є виміром затримки пошуку. [ModuleKernel.Providers, SearchReferences, Normalize](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.References.cs#L13) · [TasksModule.ReferenceMenu](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.cs#L136)

```mermaid
sequenceDiagram
    participant UI as Web або Desktop
    participant TM as Tasks Backend
    participant K as Broker
    participant PM as Printers Backend
    participant DB as БД принтерів
    UI->>TM: reference-menu через API
    TM->>K: список типів та пошук
    K->>PM: дозволена search capability
    PM->>DB: пошук у власних записах
    PM-->>K: ID і назва
    K-->>TM: нормалізоване посилання з іконкою
    TM-->>UI: елемент для форми
    UI->>TM: підтвердження створення, опис, ключі, позиції
    TM->>K: ResolveReferenceAsync для кожного унікального ключа
    K->>PM: lookup із тим самим суб’єктом
    PM-->>K: поточна назва й ідентифікатор
    K-->>TM: авторитетний знімок метаданих
    TM->>TM: перевірити входження у текст, записати у БД Tasks
```

При підтвердженні форми Tasks допускає до 12 структурованих посилань; для формату `mentions` перевіряє до 100 входжень, що не перекриваються, та точну відповідність `@назва` і позиції в описі. Для попереднього формату можливий знімок без масиву позицій. Broker перевіряє, що lookup повернув саме запитаний `entityId`. У зворотному напрямі дія принтера `report-problem` викликає `tasks.prefill` для повернення контексту форми. Створення бізнес-запису є окремою підтвердженою командою Tasks. [ModuleKernel.ResolveReference](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.References.cs#L66) · [TasksModule.ResolveReferences, ValidateMentions і Prefill](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.cs#L177) · [PrinterModule.ReportProblem](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/backend/PrinterModule.cs#L262)

### Реєстрація розширень оболонок

Вхід — перевірений каталог користувача та його поточний профіль. Ідентифікатор розширення належить простору `moduleId.local-id`. Оболонки підтримують пари `toolbar/popover`, `workspace/panel` та `profile/settings`. Їх приймає маніфест API 2 з `desktopContract≥5`. На сервері `Catalog` фільтрує модулі за готовністю, версією API, базовим правом і кожне розширення за його правом. `showInMenu=false` дає модулю глобальний елемент без власної кнопки звичайної модульної навігації. [Manifest.Parse](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Model.cs#L72) · [Program.Catalog](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/Program.cs#L132)

```text
за входу чи heartbeat:
    next ← допустимі для користувача записи каталогу за extensionId
    для кожного змонтованого старого запису:
        якщо зник, змінив версію або опис → закрити його панель; скасувати Lifetime; вилучити
    для нового toolbar → змонтувати trigger незалежно від сторінки бізнес-модуля
    для workspace або profile → створити content у відповідному місці при відкритті
    передати компоненту {extensionId, surface} та клієнтський інтерфейс
за виходу → закрити панелі, скасувати активні контексти
```

У Web строком життя кожного монтування керує `AbortController`. Окремо існують кнопка-ініціатор і вміст спливної панелі; відкриття/закриття панелі не вимагає перезапуску ініціатора. У Desktop власник `Mount` тримає `CancellationTokenSource`; при узгодженні враховує також SHA-256 DLL, закриває старий Flyout і змінює сторінку, якщо та втратила доступ. Доступ до Windows-сповіщення через `IModuleClient` перевіряється за ознакою глобального ініціатора. Компоненти пакета мають дотримуватися сигналів відміни. Робочий пакет Notifications та контрольний пакет ShellFixture оголошують різні розширення через той самий механізм. [ShellExtensions.sync та drop](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Web/client/shell-extensions.ts#L25) · [WorkspaceView.ReconcileExtensions](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Desktop/WorkspaceExtensions.cs#L27) · [ModuleClient.ShowSystemNotification](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Desktop/ServerSession.cs#L160) · [ShellFixture](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/tests/fixture/ShellFixture/manifest.json)

### Транзакційні події, доставка та усунення дублікатів

Вхід — підтверджувана зміна предметного об’єкта та вид події, оголошений його модулем. Tasks записує заявку/історію і `ac_event_outbox` в одній локальній транзакції. Для переліку іменованих учасників прибирає автора й дублікати, пропускає порожню розсилку. Printers додає подію при **переході** адміністративного стану, в тій самій транзакції, що й зміну та її історію. Пакетні маніфести розрізняють спосіб відбору одержувачів (`personal` з явним переліком або `recipientSelection=eligible`, `broadcast`) та важливість (`normal`, `critical`). Зміна телеметрії не є такою експлуатаційною подією. [TasksModule.QueueEvent](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.Events.cs#L24) · [TasksModule.Create, Update, Comment](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.cs#L231) · [PrinterModule.SetState](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/backend/PrinterModule.cs#L181)

```mermaid
sequenceDiagram
    participant U as Автор операції
    participant S as Backend та БД джерела
    participant K as ModuleEventWorker і Kernel
    participant A as Accounts
    participant N as Notifications та її БД
    U->>S: бізнес-команда через API
    S->>S: бізнес-запис, історія і Outbox в одній транзакції
    S-->>U: успіх після commit
    K->>S: прочитати готову подію з Outbox
    K->>A: активні допустимі користувачі
    K->>S: CanReadEventAsync для об’єкта й одержувача
    K->>N: DeliverAsync для дозволених одержувачів
    N->>N: INSERT для увімкнених категорій, ON CONFLICT DO NOTHING
    alt Приймач підтвердив
        K->>S: видалити подію з Outbox
    else Немає приймача або сталася тимчасова помилка
        K->>S: призначити наступну спробу або вичерпати ліміт
    end
```

**Добір і доставка.** Серверний фоновий обробник використовує таймер 2 с, за обхід робить до 8 спроб вибрати готові рядки від кожного завантаженого джерела. Для рядка зі строком `next_attempt≤now()` бере найраніший за `next_attempt,id`. Ідентичність джерела та UUID інсталяції надходять з довіреного Runtime, не з аргументів HTTP. Kernel перевіряє тип, коректність ідентифікатора об’єкта й автора, формат аудиторії та вік. Ліміт 128 стосується саме явного масиву `recipients`; `broadcast` і `eligible` мають `recipients=NULL` і перебирають актуальний каталог. Для кожного приймача відсіюються автор, відсутність базового права приймача та користувачі поза іменованою аудиторією. `CanReadEvent` перевіряє точний екземпляр джерела, базове право джерела і право типу події; далі працює предметна перевірка `IModuleEventSource.CanReadEventAsync`. У Tasks це існування заявки та авторство або право `tasks.manage`, у Printers — доступ та існування принтера. Заблоковані звичайні облікові записи відсіює вже `Accounts.EventActorsAsync`. [ModuleEventWorker.ExecuteAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/ModuleEventWorker.cs#L7) · [ModuleKernel.DeliverNext та CanReadEvent](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.Events.cs#L27) · [Accounts.EventActorsAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/AccountManagement.cs#L66) · [TasksModule.CanReadEventAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.Events.cs#L9) · [PrinterModule.CanReadEventAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/backend/PrinterModule.cs#L172)

**Наслідки збою.** Коли приймачі доступні, обробка одного рядка використовує спільний кооперативний тайм-аут 4 с. Кожний виклик `Inbox.DeliverAsync` виконує один SQL `INSERT … SELECT` для списку дозволених користувачів із перевіркою персональної категорії. Унікальність `(recipient, installation, event_id)` і `ON CONFLICT DO NOTHING` забезпечують один запис для одержувача навіть при повторній обробці, якщо вставка в БД Notifications устигла зафіксуватися, а підтвердження у БД джерела загубилося. Після успішного проходу всіх приймачів рядок Outbox видаляється, зокрема коли на цей момент немає дозволених отримувачів. Відсутність приймача або тимчасова відмова затримує наступну спробу на `min(300, 2 << min(attempts,8))` секунд. За початкового `attempts=0` обробка допускає до 16 циклів, на останньому невдача при `attempts≥15` завершує обробку. Некоректні події та події старші за 24 години також вилучаються. Таким чином отримуємо стійкість до повторного запису, але обмежений строк та кількість повторів допускають недоставку. Одержувачі без доступу на момент успішної доставки згодом не отримують автоматичного відтворення історії. [Алгоритм підтвердження та повтору](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.Events.cs#L61) · [Inbox.DeliverAsync](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notifications/backend/Inbox.cs#L29) · [Схема Notifications](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notifications/database/init.sql)

**Читання й навігація.** `Inbox.Visible` запитує рядки лише свого отримувача й повторно викликає Broker для актуального доступу до об’єкта навіть при підрахунку непрочитаних. `Read`, `ReadAll` та `Open` спираються на перевірений набір. `Open` позначає запис прочитаним і повертає контекст об’єкта. `Poll` повертає позицію `seq` та дозволені елементи за режимом системних сповіщень. При першому опитуванні початковою позицією слугує поточна межа нових записів. Наступні опитування обробляють до 50 новіших видимих записів за раз. Стан читання в БД модуля спільний для різних клієнтських сеансів; факт його синхронізації можна перевірити за окремим протоколом RC.4.1. [Inbox.Visible, ReadAll, Open, Poll](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notifications/backend/Inbox.cs#L60) · [Фактичний міжклієнтський протокол RC.4.1](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/rc4.1/cross-client/cross-client.json)

<a id="data-model"></a>

## Модель даних і межі відповідальності

У конфігурації з чотирма робочими модулями є п’ять прикладних БД в одному кластері PostgreSQL. `admincore` містить облікові записи і реєстр. Кожна інсталяція модуля має БД `acdb_<install_key без дефісів>` та роль `acrole_<та сама послідовність 32 hex-символів>`. Ідентифікатори `tasks`, `printers`, `notifications`, `notes` є ключами каталогу. Службові БД PostgreSQL `postgres`, `template0`, `template1` до цих п’яти не входять. Для чистого встановлення SQL визначає **19 прикладних таблиць та одне звичайне представлення**: 8 таблиць ядра, 4 заявок, 3 принтерів, 3 сповіщень і 1 нотаток. Цей словник відтворено з DDL випуску та правил складання пакетів. Значення з робочих записів для його побудови не зчитувалися. [Імена ресурсів, `Provisioner.Db` і `Role`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Provisioner.cs#L5) · [Реєстр інсталяцій](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L54)

У таблицях нижче `?` означає дозвіл SQL `NULL`, решта полів обов’язкові. `=` вказує SQL-значення за замовчуванням, `identity` означає `GENERATED ALWAYS AS IDENTITY`. `timestamptz` — часова мітка з часовою зоною. PostgreSQL створює унікальний B-tree для кожного оголошеного первинного ключа (PK) та обмеження `UNIQUE`. Окремо вказані явні індекси. Зовнішній ключ (FK) сам по собі не створює індексу на дочірньому полі. Для FK без явно заданої дії видалення діє `NO ACTION`. [PostgreSQL 16, розділ 5.4 Constraints](https://www.postgresql.org/docs/16/ddl-constraints.html)

### Ядро — реєстр, облікові записи й дозволи

| Таблиця і призначення | Поля та типи | Ключі, індекси, обмеження |
|---|---|---|
| `core_accounts` — вхід, профіль, права | `username text`, `password_hash text`, `is_admin boolean`, `permissions text[] = '{}'`, `display_name text = ''`, `workplace text = ''`, `contact text = ''`, `notes text = ''`, `active boolean = true`, `revision bigint = 1`, `feature_visibility jsonb = '{}'` | PK `username`. У масиві зберігаються **прямі** дозволи. Логін нормалізується кодом до нижнього регістру. `revision` дає змогу виявити конфлікт редагування. Мапа видимості керує відображенням можливостей. |
| `core_sessions` — сеанси API | `token_hash bytea`, `username text`, `expires_at timestamptz` | PK `token_hash`, FK `username → core_accounts.username ON DELETE CASCADE`. Явний `core_sessions_expiry(expires_at)`. При вході формується 32-байтовий випадковий токен, у БД записується SHA-256 його шістнадцяткового тексту й строк дії 8 годин. |
| `core_settings` — параметри платформи | `name text`, `value jsonb` | PK `name`. Початкові ключі `platform.name` (JSON-рядок) та `access.restricted` (JSON-логічне значення) додаються через `ON CONFLICT DO NOTHING`. |
| `core_access_groups` — групові права | `id uuid`, `name text`, `color text`, `permissions text[]`, `revision bigint = 1` | PK `id`. Окремий унікальний індекс `core_access_group_name(lower(name))` забезпечує унікальність назви незалежно від регістру. |
| `core_group_members` — членство | `username text`, `group_id uuid` | PK `(username,group_id)`, два FK до `core_accounts.username` та `core_access_groups.id`, обидва `ON DELETE CASCADE`. `core_members_by_group(group_id)` підтримує пошук учасників з боку групи. |
| `core_initial_decisions` — облік першого надання дозволу | `username text`, `permission text`, `decision text` | PK `(username,permission)`, FK `username → core_accounts.username ON DELETE CASCADE`. `CHECK` допускає `granted`, `review`, `preserved`. Унікальність пари зберігає попереднє рішення при повторному імпорті пакета. |
| `ac_installations` — ідентичність інсталяції, відомості для завантаження та відновлення | `module_id text`, `install_key uuid`, `manifest text`, `db_password text`, `desktop_sha256 text`, `enabled boolean`, `preparing boolean`, `imported_at timestamptz = now()`, `asset_key uuid?`, `initial_permissions text[] = '{}'` | PK `module_id`, `UNIQUE(install_key)`. `manifest` зберігає текст JSON. `install_key` переживає оновлення, `asset_key` вказує на каталог конкретної версії файлів. До першого оновлення використовується `asset_key ?? install_key`. Прапорець `preparing` позначає також відкладене очищення. |
| `ac_upgrades` — незавершена операція оновлення | `install_key uuid`, `stage_key uuid`, `previous_folder uuid`, `manifest text`, `desktop_sha256 text` | PK та FK `install_key → ac_installations.install_key`, `UNIQUE(stage_key)`. На одну інсталяцію можливий один поточний запис. Після узгодження копії БД, реєстру та каталогу файлів рядок видаляється. |

Представлення `core_grants(username,permission)` об’єднує через `UNION ALL` розгорнуті масиви прямих і групових дозволів. Дублікати між джерелами можливі. Під час обчислення набору ефективних дозволів запит бере різні значення, а `Account.Allows` окремо враховує адміністративний статус. `core_initial_decisions` зберігає історію рішення про початкове надання. Запис `preserved` може означати свідомо збережений поточний стан, зокрема відкликання. Семантику поточного доступу визначають актуальні прямі та групові права, а не саме значення цього поля. [DDL, `Accounts.InitializeAsync`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/Accounts.cs#L32) · [Групи, `Accounts`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/AccessGroups.cs) · [Запити профілю та прав](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/AccountManagement.cs) · [`ApplyDefaultsAsync`, `RememberDirectEditsAsync`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/InitialPermissions.cs#L31) · [DDL реєстру, `ModuleKernel.InitializeAsync`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L40)

`password_hash` містить результат штатного хешування пароля користувача, `token_hash` — відбиток токена, а `db_password` — секрет підключення інсталяції в доступному серверові текстовому вигляді. Саме тому Core DB, повний SQL-дамп та фізичні копії потребують захищеного зберігання. Секрет не входить до клієнтського `ModuleInfo`. [`Accounts.LoginAsync` і `ResolveAsync`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/Accounts.cs#L105) · [`Installed.Info`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L13) · [Резервування](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/restore.md)

### Task Manager 1.4.1

| Таблиця і призначення | Поля та типи | Ключі, індекси, обмеження |
|---|---|---|
| `tickets` — стан заявки, автор і посилання | `id bigint identity`, `description text`, `priority text`, `status text = 'new'`, `author_login text`, `author_name text?`, `author_profile jsonb`, `object_refs jsonb = '[]'`, `assignee text?`, `revision bigint = 1`, `created_at timestamptz = now()`, `updated_at timestamptz = now()` | PK `id`. `CHECK` для довжини опису 1–8000, пріоритету `low/normal/high`, стану `new/in_progress/completed`, JSON-масиву `object_refs`. Індекси `tickets_author_id(author_login,id DESC)`, `tickets_status_priority_id(status,priority,id DESC)` та частковий GIN `tickets_active_references(object_refs jsonb_path_ops)` для `status IN ('new','in_progress')`. |
| `ticket_history` — події обробки заявки | `id bigint identity`, `ticket_id bigint`, `kind text`, `actor_login text`, `actor_name text?`, `before_value text?`, `after_value text?`, `at timestamptz = now()` | PK `id`, FK `ticket_id → tickets.id`. `ticket_history_ticket_id(ticket_id,id)`. Остаточний `CHECK(kind)` включає `created`, `status`, `assignee`, `auto_assignee`, `comment`, `priority`. Зміст коментаря зберігає запис історії. |
| `assignment_policy` — налаштування призначення | `singleton boolean = true`, `mode text = 'manual'`, `assignee text?`, `revision bigint = 1` | PK `singleton` та `CHECK(singleton)` дозволяють не більш як один рядок. Ініціалізація вставляє цей рядок. `CHECK` дозволяє лише пару `manual` + `NULL` або `fixed` + значення `assignee`, відмінне від `NULL`. Допустимість конкретного логіна перевіряє код. |
| `ac_event_outbox` — події Tasks, що очікують розгляду | `id uuid = gen_random_uuid()`, `kind text`, `object_id text`, `actor text`, `recipients text[]?`, `occurred_at timestamptz = now()`, `attempts integer = 0`, `next_attempt timestamptz = now()` | PK `id` та `ac_event_outbox_due(next_attempt,occurred_at)`. `object_id` містить текстовий ідентифікатор заявки. `recipients = NULL` дозволяє обрати аудиторію за зареєстрованими правилами події. |

`TasksModule.Create` в одній транзакції записує заявку, знімок профілю автора, історію і відповідну подію. Зв’язок `ticket_history.ticket_id` жорстко забезпечує БД. Для `assignee` і `author_login` зберігаються логіни, а профіль копіюється в момент подання. Фінальний `CHECK` типів історії походить із `rc4.sql`, який збирач додає до `init.sql`. [Структура заявок](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/database/init.sql) · [Політика, Outbox, остаточний CHECK](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/database/rc4.sql) · [`TasksModule.Create`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.cs#L232) · [`TasksModule.AutomaticAssignee`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.Events.cs#L40) · [Складання SQL пакета](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/Tasks.Package.proj)

### Printer Monitoring 2.4.0

| Таблиця і призначення | Поля та типи | Ключі, індекси, обмеження |
|---|---|---|
| `printers` — зареєстрований пристрій, експлуатаційний стан та останнє спостереження | `id text`, `name text`, `location text = ''`, `source text`, `administrative_state text = 'in_service'`, `reason text = ''`, `expected_return_at timestamptz?`, `observed_at timestamptz?`, `received_at timestamptz?`, `outcome text?`, `last_success_at timestamptz?`, `last_success jsonb?` | PK `id`. `CHECK` джерела `ipp/simulator`, експлуатаційного стану `in_service/planned_downtime/unplanned_downtime/in_repair`, результату опитування `observed/unreachable/poll_error`. SQL `NULL` у `outcome` можливий до першого спостереження. |
| `state_history` — історія адміністративних рішень | `event_id bigint identity`, `printer_id text`, `state text`, `reason text`, `expected_return_at timestamptz?`, `actor text`, `changed_at timestamptz = now()` | PK `event_id`, FK `printer_id → printers.id`, `state_history_printer(printer_id,event_id DESC)`. Допустимі стани перевіряє команда `SetState`, окремий `CHECK(state)` у цій таблиці не оголошено. |
| `ac_event_outbox` — черга подій зміни експлуатаційного стану | Поля, типи й значення за замовчуванням збігаються з `ac_event_outbox` Task Manager вище | PK `id`, `ac_event_outbox_due(next_attempt,occurred_at)` у власній БД Printers. `object_id` зберігає `printers.id` у текстовому вигляді. |

`observed_at` означає час спостереження на стороні Collector, `received_at` фіксує серверне `now()` прийнятого звіту. `Ingest` оновлює `last_success_at` та `last_success` лише для `observed`. JSON останнього успішного спостереження може містити `printerState`, `reasons`, `deviceName`, `model`, `location`, `pagesCompleted`, `impressionsCompleted` та `supplies`. Сервер обчислює свіжість при читанні. Результат останньої невдалої спроби і час попередніх вимірювань залишаються розрізнюваними. База зберігає останнє спостереження й останній успіх. Історію кожного циклу телеметрії схема не передбачає. [SQL пристроїв і історії](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/database/init.sql) · [SQL черги](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/database/rc4.sql) · [`PrinterModule.PublicFields` і проєкція показників](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/backend/PrinterModule.cs#L67) · [`PrinterModule.Ingest`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/backend/PrinterModule.cs#L218)

### Notifications 1.0.1 та Notes 1.2.1

| База і таблиця | Поля та типи | Ключі, індекси, обмеження |
|---|---|---|
| Notifications · `inbox_settings` — режим сповіщень Windows | `username text`, `windows_mode text = 'personal-critical'` | PK `username`. `CHECK` дозволяє `all`, `personal-critical`, `personal`, `critical`, `off`. За відсутності рядка сервер застосовує `personal-critical`. |
| Notifications · `inbox_categories` — вибір типів подій конкретного джерела | `username text`, `source text`, `kind text`, `enabled boolean` | Складений PK `(username,source,kind)`. Вимкнений тип відфільтровується під час вставлення повідомлення. |
| Notifications · `inbox_messages` — персональна історія | `id uuid = gen_random_uuid()`, `recipient text`, `seq bigint`, `source text`, `installation uuid`, `event_id uuid`, `kind text`, `object_id text`, `actor text`, `title text`, `personal boolean`, `importance text`, `occurred_at timestamptz`, `read_at timestamptz?` | PK `id`. `UNIQUE(recipient,installation,event_id)` — одне повідомлення адресату для події інсталяції. `UNIQUE(recipient,seq)` — порядок у персональній стрічці. `read_at IS NULL` відповідає непрочитаному повідомленню. Окремі ідентифікатори повідомлення `id` та вихідної події `event_id` мають різне призначення. |
| Notes · `notes` — текстові записи | `id bigint identity`, `body text`, `created_at timestamptz = current_timestamp` | PK `id`, `CHECK(length(body) BETWEEN 1 AND 4000)`. Схема не містить поля автора або FK до облікового запису. |

Зв’язок між трьома таблицями Notifications за логіном є логічним. Допустиме повідомлення користувачеві, який жодного разу не зберігав персональні налаштування. Послідовний номер `seq` присвоюється для конкретного адресата як `max(seq)+1` у SQL вставлення. Повторна доставка має явний `ON CONFLICT(recipient,installation,event_id) DO NOTHING`, при перегляді додатково перевіряються права на вихідний об’єкт. [SQL Notifications](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notifications/database/init.sql) · [`Inbox.DeliverAsync` і `Visible`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notifications/backend/Inbox.cs#L29) · [`Inbox.WindowsMode`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notifications/backend/Preferences.cs) · [SQL Notes](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notes/database/init.sql) · [`NotesModule`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notes/backend/NotesModule.cs)

### ER-модель і логічні посилання

На схемі наведено всі оголошені FK п’яти прикладних БД. Кожна з трьох окремих груп ребер знаходиться в межах однієї БД. Таблиці без оголошених FK показані окремими вузлами з первинним ключем. На схемі префікси `tasks_` і `printers_` перед `ac_event_outbox` розрізняють однойменні таблиці двох БД. Представлення `core_grants` варто позначити як похідне від `core_accounts`, `core_group_members` і `core_access_groups`.

```mermaid
erDiagram
    core_settings {
        text name PK
    }
    assignment_policy {
        boolean singleton PK
    }
    tasks_ac_event_outbox {
        uuid id PK
    }
    printers_ac_event_outbox {
        uuid id PK
    }
    inbox_messages {
        uuid id PK
    }
    inbox_settings {
        text username PK
    }
    inbox_categories {
        text username PK
        text source PK
        text kind PK
    }
    notes {
        bigint id PK
    }
    core_accounts ||--o{ core_sessions : "username"
    core_accounts ||--o{ core_group_members : "username"
    core_access_groups ||--o{ core_group_members : "group_id"
    core_accounts ||--o{ core_initial_decisions : "username"
    ac_installations ||--o| ac_upgrades : "install_key"
    tickets ||--o{ ticket_history : "ticket_id"
    printers ||--o{ state_history : "printer_id"
```

Для міжбазової діаграми варто використати окремий тип лінії для прикладних зв’язків.

1. `tickets.object_refs[*]` містить трійку `(moduleId,entityType,entityId)` та знімок даних представлення. Для принтера значення відповідають `printers`, `printer` та `printers.id`. `ResolveReferences` викликає Broker, а `ValidateMentions` зіставляє діапазони згадувань із текстом заявки. У знімку зберігаються назва, підзаголовок, назва типу, іконка й за наявності позиції `start/length`. Це дозволяє відобразити історичну назву при вимкненому постачальнику, не надаючи нового доступу до пристрою. [`TicketReference`, `MentionSpan`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/Types.cs) · [`TasksModule.ResolveReferences` і `ValidateMentions`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.cs#L175) · [`ModuleKernel.ResolveReference`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.References.cs#L66)
2. `tickets.author_login`, `tickets.assignee`, `ticket_history.actor_login`, `state_history.actor` та персональні логіни Notifications співвідносяться з `core_accounts.username` за контекстом Kernel. `tickets.author_profile` фіксує поля автора на час створення заявки. Зміна профілю в Core DB не переписує попередній знімок заявки. [`TasksModule.Create`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.cs#L232) · [Контракт актора і пошуку користувачів](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Contracts/Modules.cs)
3. Подія має ключ `ac_event_outbox.id` у БД модуля-джерела. Ідентичність у Notifications задає `(recipient, installation, event_id)`, де `installation` відповідає `ac_installations.install_key` джерела, а `source` — його `module_id`. `object_id` інтерпретує лише зареєстрований постачальник. Перед видачею навіть лічильника `Inbox.Visible` викликає `Broker.CanReadEventAsync`. Перевстановлений модуль із новим `install_key` не отримує права підтверджувати повідомлення давньої інсталяції. [`ModuleKernel.CanReadEvent` і диспетчер](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.Events.cs) · [`Inbox.Visible` та `Open`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notifications/backend/Inbox.cs#L58)

### Міграції та відновлення узгодженого стану

Ядро оновлює свої визначення під час запуску через `CREATE TABLE IF NOT EXISTS`, `ALTER TABLE … ADD COLUMN IF NOT EXISTS`, `CREATE OR REPLACE VIEW` та початкові `INSERT … ON CONFLICT DO NOTHING`. Зокрема, так вводяться поля профілю, `feature_visibility`, `asset_key` й `initial_permissions`. Для доменних БД обирається конкретний файл із таблиці `upgrades` **цільового** маніфесту за точним номером поточної версії. Сервер вимагає збігу ідентифікатора, збільшення версії пакета та відсутності регресії `apiVersion`. Ланцюг проміжних SQL-файлів під час виконання не виводиться автоматично. [`Accounts.InitializeAsync`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/Accounts.cs#L32) · [`ModuleKernel.InitializeAsync`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L40) · [`ModuleKernel.UpgradeAsync`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.Lifecycle.cs#L30)

| Цільовий пакет | Версії, з яких оголошено пряме оновлення | Фактичний SQL усередині пакета |
|---|---|---|
| Notes 1.2.1 | `1.0.0`, `1.1.0`, `1.2.0` | `database/from-1.0.0.sql` виконує `SELECT 1`. Структура нотаток зберігається. [Маніфест](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notes/manifest.json) · [SQL](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notes/database/from-1.0.0.sql) |
| Tasks 1.4.1 | `1.0.0`, `1.0.1`, `1.1.0` | Зібраний `database/references.sql` поєднує початкові `references.sql` + `upgrade.sql` + `rc4.sql`. Додає `object_refs`, переносить із попереднього JSON-поля `printer` знімок назви, локації та ID, актуалізує індекси й історію, додає Outbox та політику призначення. Скрипт не видаляє старого поля `printer`. На оновленій давній інсталяції воно може лишитися фізично присутнім. |
| Tasks 1.4.1 | `1.2.0` | Зібраний `database/upgrade.sql` поєднує зміну `CHECK(kind)` і частковий GIN з `rc4.sql`. |
| Tasks 1.4.1 | `1.3.0`, `1.3.1`, `1.3.2` | `database/rc4.sql` створює Outbox і `assignment_policy`, додає тип `auto_assignee` до історії. |
| Tasks 1.4.1 | `1.4.0` | `database/from-1.4.0.sql` виконує `SELECT id,kind,object_id,actor,recipients … LIMIT 0`. Перевіряється сумісність стовпців наявної черги. Для `created_unassigned` зміна схеми не знадобилася. [Маніфест](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/manifest.json) · [Правила формування SQL](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/Tasks.Package.proj) · [Перенесення посилань](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/database/references.sql) · [Перевірка 1.4.0](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/database/from-1.4.0.sql) |
| Printers 2.4.0 | `2.0.0`, `2.0.1`, `2.1.0`, `2.1.1`, `2.2.0`, `2.2.1`, `2.3.0`, `2.3.1` | Для кожної версії — `database/rc4.sql`, що додає Outbox. Файл чистої інсталяції складається з `init.sql` та `rc4.sql`. [Маніфест](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/manifest.json) · [Правила збирання](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/Printers.Package.proj) |
| Notifications 1.0.1 | `1.0.0` | `database/from-1.0.0.sql` виконує `SELECT 1`. Персональні повідомлення, налаштування й час прочитання зберігаються. [Маніфест](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notifications/manifest.json) · [SQL](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notifications/database/from-1.0.0.sql) |

Перед міграцією загальний реєстр фіксує `ac_upgrades`. Provisioner тимчасово забороняє нові з’єднання з початковою БД, звільняє сеанси модульної ролі та створює `acstage_<stage_key>` як копію початкової БД. SQL виконується під роллю модуля в транзакції копії. Два перейменування в одній транзакції каталогу PostgreSQL лишають стару БД під назвою `acprev_<stage_key>`, а копії повертають постійну назву. При відновленні Kernel вважає перемикання здійсненим за вже опублікованим `asset_key` або існуванням перевіреної `acprev_…`. Тоді він доводить публікацію нової версії до кінця. Якщо обох ознак немає, очищає підготовлену копію та знову відкриває стару БД. Це встановлює чітку межу між відмовою до перемикання та відновленням після нього. [`Provisioner.MigrateCloneAsync` і `FinishCloneAsync`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Provisioner.Upgrade.cs#L36) · [`ModuleKernel.SettleUpgradeAsync`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.Lifecycle.cs#L119)

### Ізоляція та доступ PostgreSQL

| Учасник | Політика доступу | Джерело реалізації |
|---|---|---|
| Роль `admincore` | Власник Core DB у чистій інсталяції. При створенні ролі задано `NOSUPERUSER NOCREATEDB NOCREATEROLE`, явні `CONNECT,TEMPORARY` до `admincore` і `USAGE,CREATE` для її схеми `public`. Права `PUBLIC` на БД `admincore`, `postgres` і `template1` відкликано. | [`deployment/db/setup.sql`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/db/setup.sql) |
| `admincore_provisioner` | Окрема роль `LOGIN NOSUPERUSER CREATEDB CREATEROLE NOREPLICATION NOBYPASSRLS`. Має `CONNECT` до службової `postgres`. При створенні ролі модуля provisioner отримує членство в ній з `INHERIT TRUE, SET TRUE`, тому може управляти її БД. | [Початкові ролі](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/db/setup.sql) · [`Provisioner.CreateAsync`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Provisioner.cs#L23) |
| `acrole_<key>` | Звичайна роль входу з `NOSUPERUSER NOCREATEROLE NOCREATEDB NOREPLICATION NOBYPASSRLS`. Kernel генерує випадкові 32 байти для пароля, роль отримує мітку власника. До фіксації створення ролі перевіряється `has_database_privilege(…, 'CONNECT')` для кожної вже доступної для з’єднання БД. Наявність хоча б однієї такої БД з правом входу перериває імпорт. | [`ModuleKernel.ImportAsync`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L102) · [`Provisioner.CreateAsync`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Provisioner.cs#L23) |
| БД `acdb_<key>` | Створюється з `template0`, із власником `acrole_<key>` та початковим `ALLOW_CONNECTIONS false`. В одній наступній транзакції відкликаються всі права `PUBLIC` на БД і дозволяються з’єднання. Модульна роль відкликає всі права `PUBLIC` на схему `public`, отримує `USAGE,CREATE` і виконує SQL. Перед видаленням звіряються коментар ролі та фактичний власник БД. | [`Provisioner.CreateAsync` та `RemoveOwnedAsync`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Provisioner.cs#L23) |
| Нативна інсталяція | ОС-користувач `admincore` працює з Core DB через Unix socket/peer, а через правило `pg_ident` та `pg_hba` може входити до службової БД як provisioner. Для модульної ролі `ModuleConnection` змінює Unix-шлях на loopback і передає власні облікові дані інсталяції. | [`server.env`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/server.env) · [`prepare.sh`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/prepare.sh) · [`ModuleConnection`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Provisioner.cs#L11) |
| Docker Compose | Сервіс API отримує окремі секрети ядра й provisioner. З’єднання з `db` йдуть приватною мережею зі SCRAM та `SSL Mode=Disable` для внутрішнього сегмента. Суперкористувач `postgres` доступний локально в контейнері БД через peer. TCP для нього заборонено. PostgreSQL не має опублікованого порту хоста. HTTPS застосовується на шляху від клієнта до reverse proxy. | [`init-db.sh`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/docker/init-db.sh) · [`server-entry.sh`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/docker/server-entry.sh) · [`compose.yaml`](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/docker/compose.yaml) |

В ізольованій інсталяції **v2.1.0** роль кожного з чотирьох модулів фактично ввійшла до своєї БД. Для кожної з ролей відхилено шість інших підключень — до трьох сусідніх модульних БД, Core DB, `postgres` і `template1`. Разом це 4 дозволених та 24 відхилених з’єднання у перевіреній конфігурації. Це експеримент на рівні прав PostgreSQL. Довірені .NET-плагіни все одно працюють у процесі сервера. У версії **v2.1.1** зміна політики видачі інсталятора зберегла дані контрольованих 14 груп записів. Для цієї останньої зміни документовано порівняння відбитків до й після, а не повтор усіх матриць перевірки ролей. [Тест ролей і збереження](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/tests/docker-state.sh) · [Фактичний протокол v2.1.0](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/final/docker.txt) · [Контроль робочих даних v2.1.1](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/oci.txt)

<a id="implementation"></a>

## Програмна реалізація, середовища та постачання

### Технологічний зріз

| Компонент | Фактична версія й роль | Де перевірити |
|---|---|---|
| Сервер | C#, `net10.0`, ASP.NET Core Minimal APIs і Kestrel. Версія продукту 2.1.1, файлова 2.1.10.0. SDK у `global.json` задано від 10.0.100 із `latestFeature`; локальний маніфест відновлення залежностей `project.assets.json` зафіксував SDK 10.0.301 (джерело лише на стенді, до Git і релізного ZIP не включене). Linux-дистрибутив використовує встановлений runtime, Docker містить ASP.NET Core 10.0.15. | [src/AdminCore.Server/AdminCore.Server.csproj](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/AdminCore.Server.csproj) · [global.json](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/global.json) · [deployment/docker/Dockerfile](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/docker/Dockerfile) |
| БД і доступ до даних | PostgreSQL 16 на робочому сервері за журналом 2.1.1. Версія 16.15 зафіксована на OCI при Етапі 1, 16.16 — у контейнерному комплекті. Npgsql 10.0.4, параметризований SQL у C#, локальні транзакції та SQL-файли пакета. | [src/AdminCore.Kernel/AdminCore.Kernel.csproj](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/AdminCore.Kernel.csproj) · [docs/stage-1.md](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/stage-1.md) · [docs/evidence/v2.1.1/oci.txt](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/oci.txt) · [deployment/docker/compose.yaml](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/docker/compose.yaml) |
| Web | Оболонка 2.1.1. TypeScript 5.9.3 у режимі `strict`, ціль і модулі ES2022; Web Components, DOM, Fetch API, локально поставлений Inter. Сервер віддає вже зібраний JS/CSS. | [src/AdminCore.Web/package.json](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Web/package.json) · [src/AdminCore.Web/tsconfig.json](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Web/tsconfig.json) · [src/AdminCore.Web/client/app.ts](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Web/client/app.ts) |
| Desktop | Версія продукту 2.1.0, файлова 2.1.9.0, автономне видання win-x64. Avalonia 11.3.23, Fluent, Inter. Windows-ціль `net10.0-windows10.0.19041.0`, Microsoft.Toolkit.Uwp.Notifications 7.1.3 для системних карток. Номер Windows SDK у TFM відрізняється за призначенням від версії реально перевіреної гостьової ОС. | [src/AdminCore.Desktop/AdminCore.Desktop.csproj](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Desktop/AdminCore.Desktop.csproj) · [src/AdminCore.Desktop/SystemNotifications.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Desktop/SystemNotifications.cs) · [qa/windows/README.md](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/qa/windows/README.md) |
| Прикладні пакети | Notes 1.2.1, Tasks 1.4.1, Printers 2.4.0, Notifications 1.0.1. Власні маніфести, серверні й нативні DLL, Web entry point та SQL. ReferenceFixture та ShellFixture входять до набору перевірки контрактів. | [modules/Notes/manifest.json](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notes/manifest.json) · [modules/Tasks/manifest.json](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/manifest.json) · [modules/Printers/manifest.json](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/manifest.json) · [modules/Notifications/manifest.json](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notifications/manifest.json) · [tests/fixture/README.md](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/tests/fixture/README.md) |
| Збір телеметрії | Консольний Printer Collector та графічний Printer Simulator 2.1.0. Обидва використовують код моделі симуляції/HTTPS-клієнта. Графічний застосунок посилається на проєкт Collector і використовує Avalonia 11.3.23. | [modules/Printers/collector/PrinterCollector.csproj](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/collector/PrinterCollector.csproj) · [modules/Printers/simulator/PrinterSimulator.csproj](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/simulator/PrinterSimulator.csproj) |
| Розгортання й приймання | Docker Engine 29.1.3, Compose 2.40.3, Caddy 2.11.9; чистий Docker-стенд 2.1.0 — Ubuntu 26.04.1 у WSL2. Нативна OCI-інсталяція починала роботу на Ubuntu 24.04. Windows Setup зібрано Inno Setup 6.7.3; перевірка клієнта — Windows 11 Enterprise Evaluation у Hyper-V. Вебперевірка 2.1.1 на ізольованому нативному стенді в Ubuntu WSL з окремим тестовим кластером PostgreSQL — Chromium Headless 149.0.7827.55. | [docs/evidence/final/docker.txt](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/final/docker.txt) · [docs/evidence/v2.1.1/docker.txt](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/docker.txt) · [deployment/windows/README.md](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/windows/README.md) · [qa/windows/README.md](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/qa/windows/README.md) · [docs/evidence/v2.1.1/web/results.json](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/web/results.json) |

### HTTP API і клієнти

| Операція | Приклад реального маршруту | Що контролює сервер |
|---|---|---|
| Стан і сумісність | `GET /healthz`, `GET /api/version` | Проба здоров’я відкриває Core DB; версія оголошує підтримані контракти. |
| Сеанс і навігація | `POST /api/auth/login`, `GET /api/heartbeat`, `GET /api/modules`, `POST /api/auth/logout` | Перевірка пароля, видача непрозорого токена, активність, обмеження та каталог для конкретного користувача. Каталог і версія впливають на доступність компонентів у клієнтах. |
| Компонент і бізнес-операція | `GET /api/modules/{id}/assets/{kind}`, `POST /api/modules/{id}/actions/{action}` | Завантаження дозволеного компонента, підтримка контракту, право на операцію; сервер модуля перевіряє її предметні умови. |
| Міжмодульна можливість | `POST /api/broker/{id}/{capability}` або внутрішній `call.Broker` | Kernel знаходить реєстрацію й переносить ідентичність суб’єкта в перевірку. |
| Адміністрування | `/api/admin/groups`, `/api/admin/access`, `/api/admin/modules/import`, `/api/admin/modules/{id}/package` | Перевірка адміністративного статусу; імпорт й оновлення приймають пакет через керовані операції Kernel. |
| Видача Desktop | `GET`/ `HEAD /api/distribution/desktop` і `/downloads/desktop` | Обидва маршрути мають `Access(false)`. Кожен запит потребує чинного авторизованого сеансу та сумісної версії API; діють системні обмеження для звичайного користувача. |

Для клієнтської взаємодії використано HTTP/JSON із ресурсними маршрутами та іменованими командами POST. У Web спільний метод `AdminCoreShell.request` додає версію API й Bearer-заголовок, обробляє завершення сеансу. У Desktop серверну сесію обслуговує `ServerSession`. Форму заявки, екран принтера або центр сповіщень кожен інтерфейс відтворює власними компонентами. Умови запису заявки та обчислення статусу принтера виконуються у серверному модулі. [src/AdminCore.Server/Program.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/Program.cs) · [src/AdminCore.Web/client/app.ts#L142](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Web/client/app.ts#L142) · [src/AdminCore.Desktop/ServerSession.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Desktop/ServerSession.cs)

### Task Manager і вибір відповідального

**Вхід і результати.** Користувач з правом створення надсилає опис та один із пріоритетів `low`, `normal`, `high`; за потреби — структуровані об’єкти та позначення їхніх позицій. Автор береться із `ModuleActor`, створення отримує серверний час у БД. Знімок профілю автора та знімки об’єктів дають змогу відтворити контекст звернення. Черга підтримує фільтри за станом, пріоритетом, авторством і призначенням. Без `tasks.manage` видимість заявки обмежена її автором. Профіль автора для опрацювання й решта об’єктних перевірок реалізовані на Backend. [modules/Tasks/backend/TasksModule.cs#L60](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.cs#L60) · [modules/Tasks/manifest.json](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/manifest.json)

**Алгоритм призначення.** Налаштування у БД Tasks містить режим `manual` або `fixed` та ідентифікатор відповідального. Адміністративна дія модуля вимагає `tasks.manage`, оновлення враховує `revision`. Режим працює тільки для нових заявок. При збереженні політики фіксований виконавець має бути у дозволеному каталозі персоналу. При створенні заявки право перевіряється повторно. [modules/Tasks/backend/TasksModule.Events.cs#L41](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.Events.cs#L41) · [modules/Tasks/backend/TasksModule.cs#L232](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.cs#L232)

```text
create(actor, description, priority, references, mentions):
    перевірити опис, пріоритет і знімки об’єктів через Broker
    якщо надіслано mentions — звірити межі, порядок і точний текст кожного @імені
    почати транзакцію у БД Tasks
    з рядка політики з mode='fixed' прочитати assignee FOR SHARE
    якщо задано виконавця — перевірити його серед EligibleStaffAsync("tasks.manage")
    якщо виконавця немає / права відсутні / каталог заборонено
       або в перевірці каталогу виник дозволений тимчасовий збій Npgsql — assignee = NULL
    INSERT tickets; отримати id; додати «created» в історію
    якщо assignee визначено:
        додати «auto_assignee» в історію
        якщо assignee відрізняється від автора — поставити «assigned» для виконавця в Outbox
    інакше:
        поставити «created_unassigned» для дозволених працівників у Outbox
    COMMIT; повернути id
```

Ядро надає модулю службовий пошук **придатного виконавця**: людина, що надсилає заявку, може не мати права керувати іншими заявками. Зміна політики не перерозподіляє раніше створені записи. Під час опрацювання іншою особою `Lock` блокує рядок і звіряє ревізію, тому застаріла форма отримує конфлікт. Пріоритет додається в історію, типи сповіщень охоплюють призначення, зняття, перепризначення, початок, завершення, повторне відкриття, коментар і нову непризначену заявку. Автор власної дії виключається зі списку одержувачів. Інші збої бізнес-транзакції передаються виклику; підтвердження клієнту відбувається після коміту. [modules/Tasks/backend/TasksModule.cs#L273](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.cs#L273) · [modules/Tasks/backend/TasksModule.Events.cs#L25](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.Events.cs#L25) · [src/AdminCore.Kernel/ModuleKernel.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs)

**Згадування і повернення у форму.** Клієнт передає ключ із трьох частин `moduleId/entityType/entityId`. Tasks через Broker повторно отримує дозволені дані та перевіряє до 12 вхідних посилань. Для сучасного inline-формату сервер приймає до 100 діапазонів у тексті опису завдовжки до 8000 одиниць UTF-16. Для кожного ключа має бути хоча б один діапазон; діапазони не перекриваються, а довжина й підрядок мають збігатися з актуальним `@` + назва. Для старішого формату без `mentions` позиції можуть бути відсутні. `tasks.prefill` повертає контекст форми. Лише окрема дія `create` зберігає заявку. У `PrinterModule.ReportProblem` перехід дозволено для експлуатаційного стану `in_service`; технічна помилка може бути приводом відкрити цю форму. Якщо вже зареєстровано простій, Backend повідомляє про конфлікт і пропонує описати іншу проблему через Task Manager. [modules/Tasks/backend/TasksModule.cs#L175](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.cs#L175) · [modules/Tasks/backend/TasksModule.cs#L226](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.cs#L226) · [modules/Printers/backend/PrinterModule.cs#L262](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/backend/PrinterModule.cs#L262)

### Printer Collector, Simulator і обробка спостережень

**Реальний тракт збору.** Collector отримує явний перелік пристроїв із конфігурації. Для режиму `collect` потрібен URI `ipp` або `ipps`. Клієнт збирає запит IPP/1.1 `Get-Printer-Attributes` (операція 0x000B), формує випадковий request-id, виконує HTTP(S) POST з типом `application/ipp`. Декодер звіряє request-id, групу та типи атрибутів, довжини полів, статус відповіді та маркер кінця. З дозволеного набору він витягає назву, модель, місце, стан і причини, доступні лічильники сторінок/відбитків та дані витратних матеріалів. Для невідомого чи відсутнього значення не підставляється розрахований показник. Список цілей, межі пакета й тайм-аут стосуються реалізованого профілю використання IPP. [modules/Printers/collector/IppReader.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/collector/IppReader.cs) · [modules/Printers/collector/Program.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/collector/Program.cs) · [modules/Printers/collector/Simulator.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/collector/Simulator.cs)

**Різниця між помилками.** Помилка DNS/з’єднання або власний тайм-аут опитування дає `unreachable`. Некоректний IPP, помилка перевірки повідомлення або помилкова HTTP-відповідь дає `poll_error`. Успішно декодований пакет дає `observed`. Після виключення під час передавання CLI обліковує помилку поточного циклу й продовжує перебір. Скасування оператором припиняє цикл. Клієнт платформи використовує HTTPS (HTTP дозволено для loopback), API v2, Bearer і актуальну версію модуля. У режимі телеметрії він очікує окремий неадміністративний обліковий запис із точним набором `printers.view` і `printers.ingest`. Через 401, 426 або 409 робиться одна спроба повторного входу і повторення команди. [modules/Printers/collector/IppReader.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/collector/IppReader.cs) · [modules/Printers/collector/PlatformClient.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/collector/PlatformClient.cs) · [modules/Printers/collector/Program.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/collector/Program.cs)

**Серверне приймання.** Вхід має містити зареєстрований ідентифікатор, правильний для нього тип джерела, час спостереження та результат. Час більш ніж на хвилину в майбутньому, від’ємні лічильники, неприпустимий стан або надмірна кількість причин/матеріалів відхиляються. Для причин і матеріалів встановлено ліміт по 64 елементи. Визначальним є час спостереження, тому запізнілий пакет не повертає каталог у старий стан. [modules/Printers/backend/PrinterModule.cs#L223](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/backend/PrinterModule.cs#L223)

```text
ingest(packet):
    перевірити структуру й значення; відкрити транзакцію БД Printers
    заблокувати рядок принтера FOR UPDATE; звірити зареєстроване джерело
    UPDATE ... WHERE observed_at IS NULL OR packet.observedAt > observed_at
        зберегти час спостереження, вказаний Collector, серверний received_at і результат опитування
        якщо outcome == observed: оновити last_success і last_success_at
    COMMIT; повернути accepted = (змінено рівно один рядок)
```

`accepted=false` означає, що цей пакет не замінив новіший або тотожний за часом. Невдала спроба опитування залишає останній успішний набір вимірів, його вік та результат останньої спроби доступними окремо. Модель зберігає останнє спостереження й останній успішний знімок. Історія експлуатаційного стану ведеться окремо від технічних вимірів.

**Класифікація для обох клієнтів.** SQL визначає `freshness`: `never`, якщо спостереження ще немає; `stale`, якщо `observed_at < now() − 5 хв`; інакше `fresh`. На самій межі п’яти хвилин спостереження ще свіже. `reachability` є `reachable` для свіжого успіху, `unreachable` — для свіжої відмови зв’язку, в інших випадках — `unknown`. Backend повертає семантичну категорію, текст та символ. Порядок рішень має значення. [modules/Printers/backend/PrinterModule.cs#L66](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/backend/PrinterModule.cs#L66) · [modules/Printers/backend/Availability.cs#L8](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/backend/Availability.cs#L8)

```text
classify(printer):
    плановий/позаплановий простій або ремонт → відповідний адміністративний стан
    never / stale → очікується перший звіт / стан невідомий
    свіже unreachable → не відповідає; інший неуспішний результат → помилка опитування
    істотна причина (заминання, немає паперу, немає тонера, відкрито кришку тощо) → несправність
    stopped → технічна зупинка
    toner-low → попередження; для idle/processing друк доступний
    інша причина, крім інформаційної з суфіксом -report → попередження
    processing → друкує; idle → готовий; решта → невідомо
```

Адміністратор окремою дією `set-state` записує причину, очікуване відновлення і рядок історії. Подія Outbox додається при зміні категорії експлуатаційного стану. Телеметрія його не встановлює. У маніфесті тільки позапланова недоступність має важливість `critical`. [modules/Printers/backend/PrinterModule.cs#L182](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/backend/PrinterModule.cs#L182) · [modules/Printers/manifest.json](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/manifest.json)

**Симулятор як джерело даних.** `SimulatedDevice.Sample` формує позначені `source=simulator` спостереження. Можна обрати готовність, друк, заминання, відсутність паперу, низький тонер, втрату зв’язку, мовчання й відновлення. При друці лічильник збільшується на одиницю в межах типу; рівень тонера задається у моделі. При `offline` надходить негативне спостереження, при `silent` пакет відсутній і старіє попередня позначка часу. Графічний інтерфейс та консольний режим використовують той самий шлях `Upload → ingest`. Експлуатаційний стан змінює окремий керівний виклик. Ці дані дозволяють детерміновано відтворити сценарій на демонстрації. [modules/Printers/collector/Simulator.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/collector/Simulator.cs) · [modules/Printers/simulator/SimulatorWindow.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/simulator/SimulatorWindow.cs) · [modules/Printers/collector/PlatformClient.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/collector/PlatformClient.cs) · [modules/Printers/COLLECTOR-FIELD-GUIDE.md](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/COLLECTOR-FIELD-GUIDE.md)

### Notes і Notifications

**Notes.** Найменший робочий пакет має спільний Backend `NotesModule`, індивідуальні Web і Desktop інтерфейси та дозвіл `notes.use`. Дія `create` прибирає крайні пробіли, відхиляє NUL та довжину поза 1–4000 і повертає рядок, щойно доданий до власної БД. `list` виводить до 100 останніх записів за ID; публічна можливість `notes.count` обчислює загальну кількість. Це контрольний приклад контракту пакета та збереження API v1 поряд із модулями API v2. [modules/Notes/backend/NotesModule.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notes/backend/NotesModule.cs) · [modules/Notes/web/notes.ts](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notes/web/notes.ts) · [modules/Notes/desktop/NotesView.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notes/desktop/NotesView.cs)

**Notifications.** Джерело події визначає об’єкт і предметний допуск, отримувач володіє своїм inbox та налаштуваннями. `Inbox.Visible` починає з рядків поточного користувача і повторно перевіряє доступ до джерела та об’єкта навіть для лічильника. `Read`, `ReadAll` і `Open` працюють із дозволеним набором. `Open` позначає прочитане та повертає контекст навігації. Обидва клієнти читають один серверний `read_at`. Параметри категорій і режим Windows `all / personal-critical / personal / critical / off` зберігаються у БД Notifications. Режим за замовчуванням — `personal-critical`. Адресність і важливість — різні поля. [modules/Notifications/backend/Inbox.cs#L60](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notifications/backend/Inbox.cs#L60) · [modules/Notifications/backend/Preferences.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notifications/backend/Preferences.cs) · [modules/Notifications/manifest.json](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notifications/manifest.json)

**Робота у Windows.** `UnreadBadge.Poll` живе разом із розширенням, опитує сервер з курсором та інтервалом очікування до 5 секунд; перша відповідь задає початкову позицію. Наступні відповіді можуть передавати нові непрочитані події, які задовольняють режим. Нативна оболонка викликає WinRT через Toolkit. Тег і група формуються з 16 шістнадцяткових символів SHA-256 ідентифікаторів. Текст системної картки пропонує відкрити захищений центр для подробиць. Окремої служби доставки у повністю закритий клієнт немає. Синхронізацію двох клієнтів доводить звірка однієї серверної події, а відображення в системному центрі — гостьовий журнал і знімок. [modules/Notifications/desktop/NotificationsView.cs#L94](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notifications/desktop/NotificationsView.cs#L94) · [src/AdminCore.Desktop/SystemNotifications.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Desktop/SystemNotifications.cs) · [docs/evidence/rc4.1/cross-client/cross-client.json](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/rc4.1/cross-client/cross-client.json)

### Два способи розгортання, Windows Setup і видача файла

| Питання | Нативний Linux на OCI | Docker Compose на новому Linux x64 |
|---|---|---|
| Розміщення | Caddy приймає HTTPS і пересилає запит у Kestrel; systemd запускає сервер від ОС-користувача `admincore`. Каталог `current` посилається на окрему збірку в `releases`; модулі в `shared`. | Образ `admincore/server:2.1.1` із Web, служба `db`, опційний профіль `https` із Caddy. Для зовнішнього проксі — прив’язка API лише до loopback хоста. Кожен .acmod встановлюється в той самий сервер. |
| Права й готовність | Core/provisioner підключаються до локального Unix-сокета з peer; у звичайного модуля окрема роль. Після перемикання версії скрипт перевіряє `/healthz`; при помилці запускає попередню збірку. | БД у внутрішній мережі, зовнішнього порту PostgreSQL немає. Між API та БД застосовано SCRAM, внутрішній рядок підключення має `SSL Mode=Disable`. API під `USER app`, із read-only root FS, без Linux capabilities; зовнішній трафік захищає TLS на проксі. Healthcheck БД передує запуску API, перевірка API — старту Caddy; `unless-stopped` відновлює сервіси після перезапуску рушія. |
| Збереження й відновлення | Приватний дамп виділеного кластера разом із ролями, `shared` і посиланням на збірку. Позасерверна копія шифрується age. | Постійні томи `pgdata`, `shared`, `caddy_data`, `caddy_config`; інсталятор змонтовано тільки для читання. `acctl prepare` створює секрети, `acctl admin` приймає пароль інтерактивно. Архів відновлюють разом із даними, секретами та конфігурацією у свіжому проєкті. |
| Межа відкату | Повернення вказівника на попередню програму достатнє лише за сумісності схеми й даних. Перед тимчасовим поверненням на 2.1.0 обидва маршрути видачі Desktop слід закрити на проксі, бо там діяла інша політика. | Після несумісної міграції потрібно відновити також відповідні дані й модулі; просте повернення старого тегу не скасовує SQL-міграцію. |

Джерела процедури й перевірок: [deployment/admincore.service](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/admincore.service) · [deployment/activate.sh](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/activate.sh) · [deployment/backup.sh](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/backup.sh) · [docs/restore.md](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/restore.md) · [deployment/docker/acctl](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/docker/acctl) · [deployment/docker/compose.yaml](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/docker/compose.yaml) · [deployment/docker/compose.proxy.yaml](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/docker/compose.proxy.yaml) · [deployment/docker/server-entry.sh](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/docker/server-entry.sh) · [docs/evidence/final/docker.txt](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/final/docker.txt)

**Відтворюваність Docker-комплекту.** Серверний образ постачається у складі архіву для `docker load`. Версія/архітектура і SHA-256 комплекту зафіксовані у журналі 2.1.1. Для першого встановлення образи PostgreSQL і Caddy отримують за зафіксованими digest. Образ із сервером будується із готового publish, цільовому вузлу потрібні Docker Engine і Compose. Нижче — digest саме відповідного базового образу або запису реєстру в конфігурації; локальний image ID та SHA архіву мають інше призначення. [deployment/docker/Dockerfile](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/docker/Dockerfile) · [deployment/docker/build-image.sh](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/docker/build-image.sh) · [deployment/docker/build-kit.sh](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/docker/build-kit.sh) · [docs/evidence/v2.1.1/docker.txt](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/docker.txt)

| Базовий образ | SHA-256, закріплений у Dockerfile або Compose |
|---|---|
| `mcr.microsoft.com/dotnet/aspnet:10.0.15-noble` | `aac50ceef10391e78a899e3d2ccd00bbafa2dcb56ccf4586cbccf00edb84fc21` |
| `postgres:16.16-bookworm` | `cd0e9518bda5f2ea667ff84d22795d089720c883f288e215d97ce57437e8ef37` |
| `caddy:2.11.9-alpine` | `003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0` |

**Установлення у Windows.** `AdminCore-Desktop-2.1.0-win-x64-Setup.exe` містить автономний застосунок. `PrivilegesRequired=lowest` підтримує встановлення поточним користувачем, `AppId=AdminCore.Desktop` об’єднує послідовні інсталяції. Створюються запис видалення й ярлик «Пуск», ярлик робочого стола є опцією. Простий профіль введення адреси не замінює вже збережені налаштування; оператор може обрати інший сервер. Альтернатива — portable ZIP. Видавець прототипу не підписував Setup сертифікатом Authenticode. SHA служить для перевірки відповідності байтів випущеному файлу. [deployment/windows/AdminCore.iss](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/windows/AdminCore.iss) · [deployment/windows/Build-Setup.ps1](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/windows/Build-Setup.ps1) · [docs/evidence/final/installer/install.json](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/final/installer/install.json)

**Розділення версій та контроль цілісності.** Сервер і Web 2.1.1 показують у картці «Мій простір» саме версію інсталятора 2.1.0. Backend на старті перевіряє дозволене ім’я, розмір, атрибути файла та SHA-256 із sidecar. У пам’яті залишається перевірений знімок байтів. При помилці метадані повертають `available=false`, а дозволений запит файла — 404. Для неавторизованого клієнта обидва маршрути повертають 401 ще до видачі метаданих. Web передає Bearer та `X-AdminCore-Api` у заголовках, перевіряє отримані розмір і SHA-256 та зберігає Blob. На екрані входу немає посилання й запиту метаданих. На перевірених відповідях `Cache-Control: private, no-store`; HEAD, Range й умовні запити також підлягають перевірці. Контрольний файл — **46 626 162 байти**, SHA-256 `bc3ff917bda1275ee0a9d9e5faeb5f7354ed7e1a130c435657cb23d38ae2551c`. [src/AdminCore.Server/DesktopDistribution.cs](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/DesktopDistribution.cs) · [src/AdminCore.Web/client/distribution.ts](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Web/client/distribution.ts) · [docs/evidence/v2.1.1/web/results.json](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/web/results.json)

<a id="listings"></a>

## Фрагменти реалізації для додатків

У таблиці наведено адреси рядків у контрольному коміті v2.1.1. Для безпосереднього цитування під таблицею подано чотири короткі витяги. Межі кожного витягу задано посиланням; всередині цих меж рядки не пропущені.

| Клас, метод або секція | Що показує | Файл і рядки фінального коміту |
|---|---|---|
| AdminCore.Server · Program (поміж маршрутами), middleware `Access` | Bearer, код 401, адміністративний 403, системне обмеження та перевірка `X-AdminCore-Api`. | [src/AdminCore.Server/Program.cs · 89–105](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/Program.cs#L89-L105) |
| AdminCore.Server.Accounts.LoginAsync | Перевірка пароля, генерація токена, збереження його хешу в транзакції на 8 год. | [src/AdminCore.Server/Accounts.cs · 127–138](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/Accounts.cs#L127-L138) |
| MSBuild · `Target Name="Pack"` | Склад робочого .acmod, формування сумарних SQL-скриптів і ZIP. Для опису фактичної схеми враховують файли, дописані пакувальником. | [modules/Tasks/Tasks.Package.proj · 14–26](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/Tasks.Package.proj#L14-L26) |
| AdminCore.Kernel.Package.ReadAsync | Інтерпретація чотирьох точок входу, SQL-міграцій і перевірка типу Desktop. | [src/AdminCore.Kernel/Package.cs · 40–60](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/Package.cs#L40-L60) |
| AdminCore.Kernel.ModuleKernel.SettleUpgradeAsync | Визначення завершеного перейменування БД та відповідного набору файлів при відновленні. | [src/AdminCore.Kernel/ModuleKernel.Lifecycle.cs · 119–143](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.Lifecycle.cs#L119-L143) |
| AdminCore.Kernel.ModuleKernel.CallAsync | Дозвіл дії або можливості, контекст і підключення цільової інсталяції. | [src/AdminCore.Kernel/ModuleKernel.cs · 373–385](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L373-L385) |
| AdminCore.Server.Accounts.ApplyDefaultsAsync | Початкове рішення для пари користувач/дозвіл і одноразове надання права. | [src/AdminCore.Server/InitialPermissions.cs · 32–53](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/InitialPermissions.cs#L32-L53) |
| AdminCoreShell.registerComponent | Отримання JS за версією, імпорт Blob, реєстрація типу браузерного компонента. | [src/AdminCore.Web/client/app.ts · 597–625](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Web/client/app.ts#L597-L625) |
| AdminCore.Desktop.DesktopComponent.OpenAsync | Кеш нативної DLL за походженням і SHA-256, завантаження типу та створення Avalonia Control. | [src/AdminCore.Desktop/DesktopComponent.cs · 29–65](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Desktop/DesktopComponent.cs#L29-L65) |
| ShellExtensions.sync | Відбір розширень і припинення роботи колишніх екземплярів при зміні каталогу. | [src/AdminCore.Web/client/shell-extensions.ts · 25–48](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Web/client/shell-extensions.ts#L25-L48) |
| Tasks.Backend.TasksModule.Create | Результат створення заявки, історія, відповідна бізнес-подія та єдиний commit. | [modules/Tasks/backend/TasksModule.cs · 253–267](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.cs#L253-L267) |
| Tasks.Backend.TasksModule.AutomaticAssignee | Налаштування fixed, актуальний список дозволених виконавців і повернення null за передбачених відмов. | [modules/Tasks/backend/TasksModule.Events.cs · 41–54](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.Events.cs#L41-L54) |
| Printers.Backend.PrinterModule.Ingest | Блокування запису, перевірка джерела, приймання тільки новішого спостереження. | [modules/Printers/backend/PrinterModule.cs · 242–260](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/backend/PrinterModule.cs#L242-L260) |
| Printers.Backend.Availability.Classify | Пріоритет адміністративного стану, давності та результату опитування. | [modules/Printers/backend/Availability.cs · 9–21](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/backend/Availability.cs#L9-L21) |
| AdminCore.PrinterCollector.IppReader.PollAsync | Операція IPP у HTTP(S), перевірка MIME, відповідності request ID через Parse і різні результати відмов. | [modules/Printers/collector/IppReader.cs · 128–147](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/collector/IppReader.cs#L128-L147) |
| AdminCore.PrinterCollector.SimulatedDevice.Sample | Окремі сценарії припинення передавання, відсутності зв’язку, друку й повідомлень про витратні матеріали. | [modules/Printers/collector/Simulator.cs · 61–81](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/collector/Simulator.cs#L61-L81) |
| AdminCore.PrinterCollector.PlatformClient.Act | Версійована передача спостережень і керування від імені користувача Collector. | [modules/Printers/collector/PlatformClient.cs · 56–67](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/collector/PlatformClient.cs#L56-L67) |
| Notes.Backend.NotesModule.CreateAsync | Мінімальний завершений приклад валідованого запису у власну БД. | [modules/Notes/backend/NotesModule.cs · 34–51](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notes/backend/NotesModule.cs#L34-L51) |
| AdminCore.Kernel.ModuleKernel.DeliverNext | Відбір одержувачів для завантаженого джерела й виклик зареєстрованого приймача. | [src/AdminCore.Kernel/ModuleKernel.Events.cs · 89–112](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.Events.cs#L89-L112) |
| Notifications.Backend.Inbox.DeliverAsync | Категорії користувача та усунення повторного запису за ключем доставки. | [modules/Notifications/backend/Inbox.cs · 36–46](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notifications/backend/Inbox.cs#L36-L46) |
| Notifications.Desktop.UnreadBadge.Poll | Отримання подій із серверної стрічки та передавання дозволеного повідомлення операційній системі. | [modules/Notifications/desktop/NotificationsView.cs · 94–117](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Notifications/desktop/NotificationsView.cs#L94-L117) |
| AdminCore.Desktop.SystemNotifications.Show | Формування Windows Toast, значення Tag/Group і виклик нативного засобу показу. | [src/AdminCore.Desktop/SystemNotifications.cs · 23–35](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Desktop/SystemNotifications.cs#L23-L35) |
| Інструкції Dockerfile `FROM … ENTRYPOINT` | Точний runtime-образ, непривілейований користувач, каталоги модулів і Setup. | [deployment/docker/Dockerfile · 1–16](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/docker/Dockerfile#L1-L16) |
| Docker Compose · сервіс `api` | Версія сервера, залежність від готовності БД, монтування даних та перевірка стану. | [deployment/docker/compose.yaml · 25–48](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/docker/compose.yaml#L25-L48) |
| Inno Setup · секція `[Setup]` | Сталий AppId і версія, per-user каталог, права інсталяції та ім’я артефакту. | [deployment/windows/AdminCore.iss · 11–32](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/windows/AdminCore.iss#L11-L32) |
| Inno Setup · секція `[Icons]` | Ярлик у меню «Пуск» та необов’язковий ярлик на робочому столі. | [deployment/windows/AdminCore.iss · 63–65](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/windows/AdminCore.iss#L63-L65) |
| AdminCore.Server.DesktopDistribution.Map | Перевірка SHA-256 на старті й захищені GET/HEAD для метаданих і файла. | [src/AdminCore.Server/DesktopDistribution.cs · 21–46](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/DesktopDistribution.cs#L21-L46) |
| desktopDownload · внутрішня функція `load` | Завантаження підтвердженим сеансом, перевірка SHA-256 та розміру перед збереженням файлу. | [src/AdminCore.Web/client/distribution.ts · 36–51](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Web/client/distribution.ts#L36-L51) |

**Вибір дозволеної операції в Kernel.** ModuleKernel.CallAsync зупиняє надмірну вкладеність, вибирає словник і перевіряє право на конкретний обробник. [Оригінал, рядки 373–379](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.cs#L373-L379)

```csharp
if (depth > 12) throw new KernelException(409, "Capability invocation depth exceeded.");
var r = Require(id, hasPermission, expectedVersion, broker: depth > 0 && actor is not null);
var table = capability ? r.Capabilities! : r.Actions!;
if (!table.TryGetValue(name, out var handler)) throw new KernelException(404, "Module operation is not registered.");
var m = r.Installation.Manifest;
if (m.ApiVersion == 2 && !hasPermission((capability ? m.CapabilityPermissions! : m.ActionPermissions!)[name]))
    throw new KernelException(403, "Operation permission required.");
```

**Точка прийняття рішення під час відновлення.** ModuleKernel.SettleUpgradeAsync розрізняє вже опубліковану ревізію та заміну БД, після якої каталог ще треба довести до узгодженого стану. [Оригінал, рядки 123–127](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Kernel/ModuleKernel.Lifecycle.cs#L123-L127)

```csharp
await using var status = new NpgsqlCommand("SELECT asset_key IS NOT DISTINCT FROM $2 FROM ac_installations WHERE install_key=$1", db);
status.Parameters.AddWithValue(u.Key);
status.Parameters.AddWithValue(u.Stage);
var published = Equals(true, await status.ExecuteScalarAsync(ct));
var committed = published || await provisioner.HasPreviousAsync(u.Key, u.Stage, ct);
```

**Фіксація заявки та події в одному commit.** TasksModule.Create вибирає рівно одну з двох гілок події; запис історії й Outbox належать тій самій транзакції tx. [Оригінал, рядки 255–267](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.cs#L255-L267)

```csharp
long id = (long)(await create.ExecuteScalarAsync(ct))!;
await Log(db, tx, id, actor, "created", null, null, ct);
if (assignee != null)
{
    await Log(db, tx, id, actor, "auto_assignee", null, assignee, ct);
    await QueueEvent(db, tx, id, actor, "assigned", [assignee], ct);
}
else
{
    await QueueEvent(db, tx, id, actor, "created_unassigned", null, ct);
}
await tx.CommitAsync(ct);
return Json(new { id });
```

**Вибір актуального спостереження принтера.** Операція SQL у PrinterModule.Ingest відкидає рівні та старіші мітки часу; при помилці опитування зберігаються останні успішні вимірювання. [Оригінал, рядки 249–252](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Printers/backend/PrinterModule.cs#L249-L252)

```sql
UPDATE printers SET observed_at=$2, received_at=now(), outcome=$3,
  last_success_at=CASE WHEN $3='observed' THEN $2 ELSE last_success_at END,
  last_success=CASE WHEN $3='observed' THEN $4::jsonb ELSE last_success END
WHERE id=$1 AND (observed_at IS NULL OR $2 > observed_at)
```

<a id="experiments"></a>

## Експериментальне дослідження

Одиниця спостереження — конкретна бізнес-операція, HTTP-відповідь, зафіксований стан БД, інтерфейс клієнта або контрольна сума файла. Нижче наведено ретроспективний аналіз збережених результатів. Позначення RC.1–RC.4.1 відповідають кандидатам лінії v2.1.0. Натиснення посилання відкриває файл на зафіксованому коміті в приватному репозиторії. Протокол приймання, машинний журнал, код перевірки й зображення мають різну доказову силу. Зокрема, код тесту визначає, що саме перевірялося, а виконання підтверджує його журнал або датований протокол. Номери заявок належать конкретному стенду.

<a id="e01"></a>

### E01. Незалежне встановлення та походження компонентів

- **Мета.** Встановити власника бізнес-логіки й підтвердити підключення пакета до зібраних оболонок.
- **Версія.** v1.0.0-stage1, Notes 1.0.0.
- **Стенд.** Локальна інсталяція та нативна OCI з PostgreSQL, Chromium і Windows x64 Avalonia.
- **Метод.** Почати з порожнього каталогу, імпортувати Notes через Web, порівняти JS і завантажену у порожній кеш DLL із вмістом пакета. Записати рядок у Web, відкрити та доповнити з Desktop, прочитати в окремому браузерному сеансі.
- **Критерій.** Обидва клієнти бачать той самий модуль та записи, контрольні суми компонентів збігаються.
- **Результат.** Web створив запис №1, Desktop прочитав його та створив №2. Інший сеанс Web прочитав №2. Після вимкнення дія, брокер та отримання JS повернули 503. Після ввімкнення брокер повернув кількість 2, після перезапуску дані та реєстрація збереглися.
- **Межа.** Перша версія контракту та один власний модуль. Загальніші висновки про розширюваність спираються також на E05 та E10.
- **Докази.** [Протокол Етапу 1](https://github.com/DesStalker/AdminCore/blob/042596711909c0f41d6be1497c92d7dc69357ba3/docs/stage-1.md#L44-L58) · [Web-сценарій](https://github.com/DesStalker/AdminCore/blob/042596711909c0f41d6be1497c92d7dc69357ba3/tests/web-smoke.py) · [Нативний сценарій](https://github.com/DesStalker/AdminCore/blob/042596711909c0f41d6be1497c92d7dc69357ba3/tests/desktop-smoke.ps1).

<a id="e02"></a>

### E02. Компенсація, перемикання версії та захищене видалення

- **Мета.** Перевірити узгодженість коду модуля, даних, журналу й доступів після помилки або завершення процесу.
- **Версія.** Етапи 2–4 і регресія RC.4, зокрема тестовий Notes 1.0.0.
- **Стенд.** Окремий локальний PostgreSQL, тестові пакети та дочірній процес Kernel.
- **Метод.** Внести збій у SQL-міграцію, примусово перервати імпорт і оновлення до/після перемикання БД, відкрити ядро знову. Спробувати непідтверджене, застаріле та підтверджене видалення.
- **Критерій.** Доступна узгоджена версія з відповідними даними. Ресурси іншого модуля залишаються доступними.
- **Результат.** Журнал RC.4 містить 33 успішні перевірки. Після невдалої міграції прибрано БД, роль, запис журналу й каталог спроби. Стара версія пережила невдале оновлення. Обидва контрольовані переривання перемикання відновлено. Непідтверджене видалення дало 400, застаріле — 409, підтверджене прибрало лише цільову інсталяцію.
- **Межа.** Випробувано перелічені точки відмови одного процесу.
- **Докази.** [Програма KernelSmoke](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/tests/KernelSmoke/Program.cs) · [Журнал тверджень](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/docs/evidence/rc4/kernel.txt) · [Версії й умови приймання](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/docs/rc4.md).

<a id="e03"></a>

### E03. Ізоляція незалежних PostgreSQL DB і ролей

- **Мета.** Перевірити привілей фактичним входом до БД.
- **Версія.** RC.4, розширена матриця у v2.1.0.
- **Стенд.** PostgreSQL на стенді KernelSmoke і чистий Compose із PostgreSQL 16.16 та чотирма модулями.
- **Метод.** Установити модулі, виконати спроби з’єднань під відповідними модульними ролями зі своїми та сторонніми БД. Після відновлення повторити перевірку.
- **Критерій.** Кожна з чотирьох ролей має увійти у власну БД й отримати відмову в шести сторонніх.
- **Результат.** У RC.4 Notes і Probe отримали SQLSTATE 42501 для БД один одного, admincore, postgres і template1. У Compose чотири власні входи через SCRAM успішні, 24 сторонні відхилено (три інші модульні БД та три службові на роль). Ядро й provisioner без ознаки superuser. Після відновлення результат повторився.
- **Межа.** Перевірено ізоляцію підключень ролей. Завантажені довірені DLL працюють у спільному процесі.
- **Докази.** [SQLSTATE у KernelSmoke](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/docs/evidence/rc4/kernel.txt) · [Перевірка стану та ACL](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/tests/docker-state.sh) · [Перевірки відновлених ролей](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/docs/evidence/final/docker.txt#L13-L24).

<a id="e04"></a>

### E04. Заявка з принтера та синхронізація бізнес-об’єкта

- **Мета.** Простежити обмін між незалежними модулями та клієнтами.
- **Версія.** v2.0.0-stages2-4, Tasks 1.0.1 і Printers 2.0.1.
- **Стенд.** Чиста локальна інсталяція PostgreSQL 18 і нативна OCI; реальні Chromium та Windows Desktop.
- **Метод.** Локально спочатку імпортувати тільки Tasks і створити заявку, потім установити Printers та зіставити ID у відповідях пошуку, уточнення та попереднього заповнення. На OCI створити заявку з картки демонстраційного принтера, у Desktop призначити відповідального, додати коментар та завершити заявку.
- **Критерій.** До підтвердження форми заявка не потрібна для навігації, після створення обидва клієнти читають той самий об’єкт та його історію. Заявки без принтера залишаються доступні.
- **Результат.** Заявка без принтера мала одну початкову подію. Установлені обидва пакети повернули той самий ID пристрою через `printers.search`, `printers.lookup` та `tasks.prefill`. На OCI окремі сеанси відкрили завершену заявку №1 з призначенням, коментарем і п’ятьма подіями. Для вимкненої можливості отримано 503.
- **Межа.** Записи різних локальних та OCI інсталяцій належать різним просторам ідентифікаторів. Перевірено конкретний функціональний маршрут.
- **Докази.** [Протокол обох інсталяцій](https://github.com/DesStalker/AdminCore/blob/53cdb0b5db46692d38768ebeade39153767dfb44/docs/stages-2-4.md) · [API заявки](https://github.com/DesStalker/AdminCore/blob/53cdb0b5db46692d38768ebeade39153767dfb44/tests/tasks-api.ps1) · [Завершена заявка у Web](https://github.com/DesStalker/AdminCore/blob/53cdb0b5db46692d38768ebeade39153767dfb44/docs/evidence/stages-2-4/tasks-web-oci-completed.png) · [Той самий номер у Desktop](https://github.com/DesStalker/AdminCore/blob/53cdb0b5db46692d38768ebeade39153767dfb44/docs/evidence/stages-2-4/oci-tasks-desktop.png).

<a id="e05"></a>

### E05. Незалежний постачальник пошуку та структуровані згадування

- **Мета.** Перевірити універсальність пошуку і довговічність посилання.
- **Версія.** RC.2, Tasks 1.2.0 + ReferenceFixture 1.0.0; окреме продовження RC.3.1–RC.3.2.
- **Стенд.** Ізольовані сервери з Tasks і Printers, окремий пакет приміщень, Web і нативний клієнт.
- **Метод.** Імпортувати довідник, обрати лабораторію пошуком `@204`, створити заявку, вимкнути та видалити довідник. Порівняти SHA пакета й клієнтські компоненти Tasks до та після. У пізнішій версії перевірити повторні згадування одного об’єкта й аналогічний звичайний текст.
- **Критерій.** Новий тип об’єкта доступний у пошуку, історичний знімок залишається в заявці, змішаний текст відтворюється з правильною кількістю посилань.
- **Результат.** У RC.2 після видалення довідника читався ключ `lab-204` і назва, результат пошуку зникав при вимкненні. SHA Tasks до та після однакова, компоненти збіглися побайтово. Затримка довідника залишала у видачі принтери. У RC.3.1 Web створив локальну заявку №5 з двома посиланнями та трьома входженнями; у №7 Desktop записав два згадування й текстову копію назви, Web показав два токени також після перезапуску. У RC.3.2 сервер відхилив 11 неузгоджених запитів.
- **Межа.** Довідник приміщень є тестовим пакетом.
- **Докази.** [Протокол з відбитком Tasks](https://github.com/DesStalker/AdminCore/blob/1e8cb85ec334eb75660639aeaa865806b4f05dbb/docs/rc2.md) · [Сценарій незалежного довідника](https://github.com/DesStalker/AdminCore/blob/1e8cb85ec334eb75660639aeaa865806b4f05dbb/tests/fixture/references-acceptance.py) · [Порівняння входжень](https://github.com/DesStalker/AdminCore/blob/ba15f7d67f7cafae23b30e40fc808bf31883ae97/docs/rc3-inline.md#L12-L21) · [Негативні перевірки цілісності](https://github.com/DesStalker/AdminCore/blob/104758307cc770c523913ab78689756efafbc26e/docs/rc3-2.md#L66-L76).

<a id="e06"></a>

### E06. Серверна авторизація, групи, видимість та heartbeat

- **Мета.** Перевірити прямі захищені операції й оновлення персонального інтерфейсу при зміні доступу.
- **Версія.** Етап 1, v2.0.0, RC.2–RC.3.4.
- **Стенд.** PostgreSQL, відкриті сеанси Chromium і Windows; для RC.3.4 гостьова Windows QA із синтетичним користувачем і групою.
- **Метод.** Викликати API без сеансу, під користувачем без права та адміністратором; вилучити право при відкритому модулі, деактивувати обліковий запис. Змінити видимість дії незалежно від права; відкликати пряме право за наявності групового.
- **Критерій.** Сервер відхиляє заборонений запит незалежно від видимості кнопки. Клієнти відображають актуальний дозвіл після heartbeat.
- **Результат.** Етап 1 дав 401 для анонімних запису й імпорту, 403 для прямої недозволеної дії, брокера та DLL і 426 для несумісного клієнта. В обох відкритих клієнтах після відкликання зник модуль, після деактивації з’явилася форма входу. У RC.3 прихована дія виконувалася за чинного права; видима дія без права отримала 403. У RC.3.4 зняття прямого права зберегло ефективний доступ із групи. Реальний конфлікт ревізій зберіг чернетку та заблокував перехід.
- **Межа.** Переконливі для досліджених операцій, облікових станів і UI. Інтервал heartbeat відрізняється за призначенням від серверної перевірки кожного запиту.
- **Докази.** [Статуси API](https://github.com/DesStalker/AdminCore/blob/042596711909c0f41d6be1497c92d7dc69357ba3/docs/stage-1.md#L48-L55) · [Протокол heartbeat](https://github.com/DesStalker/AdminCore/blob/53cdb0b5db46692d38768ebeade39153767dfb44/docs/evidence/stages-2-4/heartbeat.md) · [Видимість і права](https://github.com/DesStalker/AdminCore/blob/de077dc2fecf5b06ab94a2955a18fcb673ead086/docs/rc3.md#L33-L40) · [Журнал гостьового сеансу](https://github.com/DesStalker/AdminCore/blob/5718508779c233c6c27bdccad56753d779e89165/docs/evidence/rc3.4/windows-qa.txt) · [Журнал Web](https://github.com/DesStalker/AdminCore/blob/5718508779c233c6c27bdccad56753d779e89165/docs/evidence/rc3.4/web-qa.txt).

<a id="e07"></a>

### E07. Початкові дозволи та одноразове рішення адміністратора

- **Мета.** Дослідити, чи зберігає платформа попереднє адміністраторське рішення при автоматичному наданні початкового права.
- **Версія.** RC.4.1, перехід із RC.4.
- **Стенд.** Чиста та оновлена ізольовані інсталяції з реальною БД; Notifications і другий незалежний тестовий пакет.
- **Метод.** Установити модуль при наявних користувачах та конкурентному створенні користувача. Відкликати право. Повторити ввімкнення, перезапуск, міграцію й установлення. Окремо обробити відсутній прямий доступ в інсталяції RC.4.
- **Критерій.** Право надається належним новим/наявним користувачам, відкликання зберігається, невдале встановлення не створює грант, сторонні права та членство збережені.
- **Результат.** У протоколі 13 успішних перевірок. Порожня приватна історія нового користувача, відкликання після повторної міграції, незалежна декларація іншого пакета та відмова звичайному користувачеві в адміністративному рішенні підтверджені. Для успадкованої інсталяції старе відкликання збереглося.
- **Межа.** Відсутність прямого права в історичній RC.4 інсталяції сама собою не показує намір адміністратора.
- **Докази.** [Сценарії чистої інсталяції й переходу](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/tests/rc41-initial-permissions.py) · [Журнал початкових прав](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/initial-permissions.txt) · [Звіт про робочу міграцію](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/rc4-1.md).

<a id="e08"></a>

### E08. Контрольоване читання IPP та похибки обміну

- **Мета.** Перевірити формування IPP-запиту, розбір коректної відповіді та розрізнення помилок.
- **Версія.** Етапи 2–4, повторення IPP-режиму в RC.1.
- **Стенд.** Процес справжнього CLI Printer Collector; Python HTTP-імітації IPP Printer і приймача Platform на loopback та закритий порт.
- **Метод.** Викликати `collect … --once` з трьома явно заданими URI. Імітатор принтера звіряє IPP-операцію Get-Printer-Attributes (`0x000B`), наявність запитаних атрибутів та відсутність облікових даних серверного API у запиті до принтера. Отримати стан зупинки, 412 сторінок, заминання й низький тонер; передати невідомий лічильник відбитків та від’ємний рівень витратного матеріалу; повернути пошкоджену відповідь для другого URI.
- **Критерій.** Застосунок коректно передає відомі атрибути, пропускає невідомі та розрізняє результати трьох опитувань.
- **Результат.** Протоколи версій фіксують проходження випробування. Умови тесту охоплюють `observed` зі станом `stopped` та `pagesCompleted=412`, відсутність `impressionsCompleted` і рівня, `poll_error` при некоректному IPP та `unreachable` при відмові з’єднання.
- **Межа.** Значення 412 задає імітатор. На обох кінцях цього тесту працюють контрольовані HTTP-служби. IPPS/TLS із фізичним принтером, справжня прошивка та персистентність у PostgreSQL потребують окремих дослідів.
- **Докази.** [Звіт першого проходження](https://github.com/DesStalker/AdminCore/blob/53cdb0b5db46692d38768ebeade39153767dfb44/docs/stages-2-4.md) · [Повторення в RC.1](https://github.com/DesStalker/AdminCore/blob/dee0fd57d600980ea17af3210cbb0287ca2462aa/docs/stage-5.md#L50-L61) · [Стендові кадри, умови та перевірені поля](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/tests/printers-ipp-fixture.py#L45-L131).

<a id="e09"></a>

### E09. Симульована телеметрія, свіжість і ручний стан експлуатації

- **Мета.** Перевірити відображення повного шляху «симулятор → API → модуль → обидва клієнти».
- **Версія.** RC.1, Printers 2.1.1, Windows Simulator 2.1.0.
- **Стенд.** Чотири зареєстровані віртуальні пристрої; локальні перевірки відповідей і чинний для того випуску OCI, HTTPS, Chromium та Avalonia.
- **Метод.** Під службовим обліковим записом передати звіти, змінити сценарій кольорового МФП, перевірити сервер окремим читанням. Перевести архівний пристрій із заминання у робочий стан. Порівняти мовчання Collector, явне невдале опитування і ручний простій.
- **Критерій.** Клієнти показують дані переданого пристрою, час/свіжість та адміністративний стан окремо, пізніший звіт зберігає перевагу над запізнілим.
- **Результат.** Для сценарію «Немає паперу» Windows задав 24 567 сторінок і 31% тонера, авторизований запит підтвердив значення. Після відновлення архівного принтера Web показав «Готовий до друку». В іншому прикладі відсутня відповідь і плановий простій відображалися одночасно. Локальний протокол підтверджує відхилення застарілого повідомлення й збереження попередніх показників.
- **Межа.** Показники умовні, зате передавання, перевірка доступу, запис та читання належать реальній інсталяції. Мовчання Collector не встановлює фізичну недоступність пристрою.
- **Докази.** [Протокол і серія знімків](https://github.com/DesStalker/AdminCore/blob/dee0fd57d600980ea17af3210cbb0287ca2462aa/docs/evidence/stage5/printers/README.md) · [Сценарії GUI й контроль через API](https://github.com/DesStalker/AdminCore/blob/dee0fd57d600980ea17af3210cbb0287ca2462aa/tests/printers-stage5-simulator.ps1) · [Перевірки стану та віку даних](https://github.com/DesStalker/AdminCore/blob/dee0fd57d600980ea17af3210cbb0287ca2462aa/tests/printers-smoke.ps1).

<a id="e10"></a>

### E10. Динамічні Shell Extensions без перекомпіляції

- **Мета.** Перевірити універсальність контракту оболонок незалежним другим пакетом.
- **Версія.** RC.4, Notifications 1.0.0 і ShellFixture 1.0.0.
- **Стенд.** Сервер із Tasks і Printers, Chromium Headless, інтерактивна Windows у Hyper-V AdminCore QA, контрольні файли серверної та клієнтських збірок.
- **Метод.** Порівняти SHA-256 до та після імпортів. Відкрити робочу область Tasks без розширення, встановити Notifications і незалежний пакет із власною кнопкою стану, змінювати права/активність, перевіряти видимість, припинення фонових запитів і вихід із сеансу.
- **Критерій.** Два різні розширення можуть бути додані до тих самих зібраних оболонок та вилучені з відкритого сеансу, файли залишаються побайтово однаковими.
- **Результат.** Дванадцять спостережень Web, записи запитів компонентів і контрольні суми файлів до/після. Дзвіночок працював над заявкою, після вимкнення або відкликання права спостерігалося припинення опитування; ShellFixture з’явився у тій самій сторінці. Один авторизований нативний процес отримав обидва глобальні елементи; журнал гостьового прогону має код 0.
- **Межа.** Перевірено контрольовані точки розширення й завершення фонової роботи. Вивантаження нативної DLL із пам’яті, довільна підміна вже зареєстрованого Web Component чи ізоляція недовіреного коду цим експериментом не вимірювалися.
- **Докази.** [Порядок операцій Web](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/tests/rc4-shell-web.py) · [Спостереження, запити й SHA](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/docs/evidence/rc4/web/web-results.json) · [Нативний журнал](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/docs/evidence/rc4/native/result.json) · [SHA Kernel/Desktop і версії](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/docs/rc4.md).

<a id="e11"></a>

### E11. Атомарність джерела, тимчасова відмова приймача й повтор доставки

- **Мета.** Перевірити зв’язок бізнес-операції, Outbox і приватного Inbox.
- **Версія.** RC.4 та RC.4.1.
- **Стенд.** Подієві набори з реальними роздільними PostgreSQL DB; у RC.4.1 чотири одноразові кластери PostgreSQL 18, сервери Windows та Ubuntu/WSL.
- **Метод.** Тимчасове тестове обмеження в БД забороняє вставку `created_unassigned`. Окремо вимкнути приймач, створити заявку, повернути приймач. У тесті регресії контрольований тригер придушує видалення вихідного запису щонайменше двічі; у цільовому сценарії повторно подано той самий UUID.
- **Критерій.** При помилці запису джерела кількість заявок і рядків історії зберігається. При тимчасовій недоступності приймача джерело працює; повтори залишають один запис на адресата.
- **Результат.** Сервер повернув 503 при контрольованій відмові вставки, заявка й історія відкотилися. При вимкненому Notifications збереглися заявка та один рядок Outbox; після ввімкнення відбулася доставка. Після повторного подання збігся ідентифікатор уже доставленого повідомлення, кількість записів на одержувача залишилася один. Після зняття тригера черга спорожніла.
- **Межа.** Контрольовані відмови підтверджують ідемпотентний ефект для перевірених подій. Доставка залежить від політики обмежених повторів і чинного доступу одержувача.
- **Докази.** [Відмова вставки й повтор UUID](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/tests/rc41-events-api.py#L101-L145) · [Тригер втрати підтвердження](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/tests/rc4-events-api.py#L187-L211) · [Платформи і результати прогонів](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/events.txt).

<a id="e12"></a>

### E12. Автопризначення, адресати й 133 персональні одержувачі

- **Мета.** Перевірити правила призначення та повноту вибору за дозволами для `created_unassigned`.
- **Версія.** RC.4.1, Tasks 1.4.1 і Notifications 1.0.1.
- **Стенд.** Ті самі ізольовані сервери з PostgreSQL 18; створені для перевірки адміністратор, працівники з прямими й груповими правами, автор, сторонній користувач і неактивні записи.
- **Метод.** У ручному режимі створити невизначену за виконавцем заявку. Перемкнути на фіксованого виконавця, почергово зняти його право та деактивувати. В іншому проході додати 130 службових тестових записів із трьома потрібними дозволами до наявних трьох адресатів і створити **одну** заявку. Порівняти множину одержувачів, категорії та власників вхідних записів.
- **Критерій.** Успішне призначення створює лише подію `assigned`; відмова залишає заявку без виконавця та створює одну подію підтримки. Повний набір придатних адресатів отримує власні повідомлення, автор і сторонній користувач виключені.
- **Результат.** Обидві гілки відмови пройшли. При ручному режимі адресати з прямим і успадкованим доступом отримали персональну подію звичайної важливості. Відмова від категорії придушувала наступну доставку. Контроль у БД приймача зафіксував 133 різних адресатів для однієї події. Набір категорій охопив 8 типів Tasks і 4 типи Printers; однаковий експлуатаційний стан і черговий звіт телеметрії не спричинили розсилання.
- **Межа.** 133 — перевірка категорійної адресації понад межу іменованого списку. Тут не було 133 одночасно активних клієнтів і не вимірювалися TPS, час доставки чи максимальна ємність.
- **Докази.** [Гілки призначення і створення 130 записів](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/tests/rc41-events-api.py#L148-L180) · [Повний журнал](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/events.txt) · [Відбитки фінального пакета Notifications](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/web/package.json).

**Обсяг повторення для E11–E12.** 22 цільові та 28 регресійних перевірок виконано на кожній із двох ОС. Кінцеву збірку Notifications із пізнішою зміною нативного компонента (SHA-256 `6172ca5bf0a8e0fadec43189b1bfab50a1e34ffb8f24c187a5d7cc8d609b6605`) окремо перевірено обома наборами та 13 перевірками початкових прав на Windows. Не слід множити кількість перевірок на кількість подій або називати кожний повтор новим незалежним дослідом. [Протокол із версіями двох пакетів](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/events.txt)

<a id="e13"></a>

### E13. Системне сповіщення Windows і прочитання в окремому сеансі Web

- **Мета.** Простежити шлях конкретної бізнес-події від заявки до системного центру Windows, а зміну стану прочитання — назад до браузера.
- **Версія.** RC.4.1, фінальний пакет Notifications 1.0.1.
- **Стенд.** Інтерактивний сеанс гостьової Windows 11 збірки 26300 в Hyper-V AdminCore QA, згорнутий нативний Desktop, ізольована інсталяція, окремий Chromium Headless під тим самим тестовим обліковим записом.
- **Метод.** Створити заявку без відповідального, зіставити її номер, UUID повідомлення та тег запису в історії WinRT. Позначити повідомлення прочитаним клавіатурою в Desktop. Відкрити повну історію та непрочитані у Web без запису з браузера.
- **Критерій.** Повідомлення стосується створеної заявки, доступне в системному центрі, сервер підтвердив прочитання, Web бачить змінений стан того самого UUID.
- **Результат.** Для тестової заявки подію `created_unassigned` зіставлено за UUID з тегом WinRT того самого сповіщення. Точні значення містяться в журналі ізольованого прогону. Після прочитання у Windows браузер знайшов запис у загальній історії, а у непрочитаних його виключено. Масив змін прочитання самим браузером порожній. Шість успішних перевірок гостя, код виходу 0, VM вимкнена. Додаткові сім Web-сценаріїв підтвердили, зокрема, що помилка запису залишає рядок у списку, а при 390 px доступні 27 непрочитаних; Avalonia Headless перевірив повтор після помилки.
- **Межа.** У Windows діяв режим «Не турбувати». Підтверджено запис і картку у системному центрі під час роботи згорнутого клієнта. Показ короткочасного банера залежить від системних налаштувань.
- **Докази.** [Нативний протокол](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/native/result.json) · [Картка у Windows](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/native/unread-toast.png) · [Зіставлення UUID та Web-стану](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/cross-client/cross-client.json) · [Web-сценарії](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/web/result.json) · [Перевірка елемента керування без GUI](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/native/headless.txt).

<a id="e14"></a>

### E14. Відновлення нативної інсталяції та перевірка даних

- **Мета.** Відрізнити наявність резервного файла від фактичного відновлення даних і прав.
- **Версія.** v2.0.0, RC.4 → RC.4.1, контроль резерву 2.1.0 → 2.1.1.
- **Стенд.** Окремий кластер PostgreSQL 18 у WSL для копії PostgreSQL 16 з OCI; окремий PostgreSQL 16 для контрольного повернення RC.4.
- **Метод.** Відновити SQL і каталог модулів у чистому середовищі, перевірити вхід, прочитати бізнес-дані, викликати пошук через Broker і перевірити обмеження PostgreSQL. Для передміграційної копії RC.4 запустити відповідний попередній сервер із відновленого набору і порівняти відбитки.
- **Критерій.** Код, реєстр, модулі, власники БД і вміст конкретних контрольних об’єктів узгоджені.
- **Результат.** У відновленні v2.0.0 збереглися дві початкові нотатки, завершена заявка №1 і п’ять подій її історії та останній звіт симулятора. Три ролі увійшли у свої БД, 15 сторонніх спроб відхилено. У відновленні перед переходом з RC.4 збіглися 14 контрольних відбитків. Для v2.1.1 окремо підтверджено розшифрування копії поза OCI, наявність SQL, маніфестів та ідентифікації сервера 2.1.0.
- **Межа.** Для 2.1.1 наявний доказ перевірки резервної копії; повний запуск відновлених БД засвідчили названі попередні стенди й окремий E15. Вимірювань RPO або RTO немає.
- **Докази.** [Протокол відновлення v2.0.0](https://github.com/DesStalker/AdminCore/blob/53cdb0b5db46692d38768ebeade39153767dfb44/docs/stages-2-4.md) · [Відновлення попереднього RC](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/rc4-1.md) · [Використані процедури](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/restore.md) · [Операції з копією v2.1.0](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/oci.txt).

<a id="e15"></a>

### E15. Чиста контейнерна інсталяція, заміна контейнерів і відновлення

- **Мета.** Перевірити відтворюваність готового комплекту, сталість даних і запуск служб.
- **Версія.** v2.1.0; окремий чистий комплект v2.1.1 досліджено щодо нової політики у E17.
- **Стенд.** Linux x64 Ubuntu 26.04.1 LTS у WSL2, Docker Engine 29.1.3, Compose 2.40.3, ASP.NET Core 10.0.15, PostgreSQL 16.16, Caddy 2.11.9; окремі проєкти й томи.
- **Метод.** Перевірити SHA комплекту, виконати `docker load`, запустити порожню систему, створити адміністратора, імпортувати чотири пакети й записати нотатку. Замінити контейнери з наявними томами. Після штатної зупинки БД створити зашифровану фізичну копію, відновити її в іншому проєкті з новими томами. Окремо перевірити зовнішній проксі та перезапустити Docker Engine.
- **Критерій.** Служби здорові, відновлені права й контрольні записи тотожні, після перезапуску Docker служби відновлюються без повторного `compose up`.
- **Результат.** Збіглися 15 внутрішніх сум комплекту, усі три служби пройшли healthcheck. Після заміни й після відновлення збережено текст нотатки №1, чотири пакети, авторизацію та матрицю доступу з E03. В усіх трьох знімках збігся 15-рядковий контроль даних, установок і привілеїв. TLS перевірено з локальним CA, зовнішній HTTPS-проксі до loopback працював. Після перезапуску Engine активні служби повернулися із збереженими даними.
- **Межа.** Перезапускали службу Docker у виділеному WSL; Windows та саме середовище WSL не перезавантажували. Цей дослід не означає міграцію робочого OCI з systemd у Docker.
- **Докази.** [Журнал, версії, SHA і послідовність команд](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/docs/evidence/final/docker.txt) · [Відбиток відновленого стану](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/tests/docker-state.sh) · [Керування комплектом і резервування](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/deployment/docker/acctl).

<a id="e16"></a>

### E16. Установлення, оновлення та видалення Windows Setup

- **Мета.** Перевірити прийнятий двійковий файл Windows та збереження вибору користувача.
- **Версія.** Setup та Desktop 2.1.0; у серверному випуску 2.1.1 повторно видано той самий файл.
- **Стенд.** Два прогони Hyper-V AdminCore QA, Windows 11 build 26300, гостьовий сеанс зі звичайним токеном.
- **Метод.** Установити self-contained Setup для поточного користувача; перевірити реєстрацію, вибір ярлика, запуск із меню «Пуск». Оновити контрольний інсталятор 2.0.99 зі справжнім попереднім portable-клієнтом RC.4.1. Видалити через зареєстрований деінсталятор. В окремому прогоні виконати вхід установленим EXE до контейнерного сервера.
- **Критерій.** Програма встановлюється без підвищення прав, зберігає профіль при оновленні, отримує доступний модуль і штатно видаляє програмні записи.
- **Результат.** Обидва прогони завершилися кодом 0 з вимкненою VM. Перевірено вибір/відмову від ярлика робочого столу, байтову тотожність збережених налаштувань і встановлених бінарних файлів контрольним. Нативний клієнт увійшов і побачив Task Manager. Після видалення програма, реєстрація та ярлики зникли, профіль збережений.
- **Межа.** 2.0.99 був тестовою обгорткою, бо RC.4.1 поширювався як portable. Вхід із цієї VM до Compose ішов через локальний HTTP та обмежений Hyper-V relay. TLS перевірявся в окремому експерименті E15.
- **Докази.** [Гостьова перевірка](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/qa/windows/guest/Test-Installer.ps1) · [Установлення/оновлення/видалення](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/docs/evidence/final/installer/install.json) · [Вхід у Compose](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/docs/evidence/final/installer/compose-login.json) · [Робоча область Windows](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/docs/evidence/final/installer/setup-workspace.png).

<a id="e17"></a>

### E17. Видача інсталятора лише після авторизації

- **Мета.** Перевірити доступ до метаданих і двійкового файла, цілісність та поведінку після втрати сеансу.
- **Версія.** Сервер/Web v2.1.1, Windows Setup 2.1.0, 46 626 162 байти. У v2.1.0 публічне завантаження було передбачено тодішньою політикою.
- **Стенд.** Нативний Linux у WSL із тимчасовою БД й Chromium Headless 149.0.7827.55; чистий Compose через Caddy; окремо нативна OCI через публічно довірений HTTPS.
- **Метод.** Здійснити GET, HEAD, запит Range та умовні запити до `/downloads/desktop` і `/api/distribution/desktop` до входу, із сеансом, після виходу, адміністративного скидання пароля, деактивації чи закінчення сеансу. Перевірити несумісний API, обмеження звичайного доступу, заголовки кешу, альтернативні файлові шляхи й відмову при спотворенні контрольної суми. У Web натиснути кнопку після входу і порівняти завантажені байти.
- **Критерій.** Доступ до отримання можливий лише для активного дозволеного сеансу; звичайному користувачеві не потрібен модульний дозвіл. До входу немає посилання й мережевого запиту метаданих. Браузер перевіряє розмір та SHA, URL не містить токена.
- **Результат.** На обох лабораторних стендах активні demo й operator отримали повний файл, SHA-256 `bc3ff917bda1275ee0a9d9e5faeb5f7354ed7e1a130c435657cb23d38ae2551c`. Неавторизовані та відкликані сеанси отримали 401, несумісний API — 426, обмежений звичайний користувач — 503, адміністратор зберіг доступ. Авторизований Range дав 206, збіг ETag у Compose — 304, відповіді містили `private, no-store`. Для шести досліджених шляхів нативної інсталяції та семи в Compose отримано 404. Тест підміни відповіді у браузері підтвердив відмову до збереження. На OCI реально завантажено обидва повні файли під різними ролями, SHA збігається; після виходу повтори з попередніми токенами дали 401.
- **Межа.** В ізольованій БД Compose прострочення створювали перенесенням часу спливу чинного сеансу в минуле. Адміністративне відкликання і системне обмеження перевіряли на ізольованих інсталяціях. Підтверджені статуси стосуються названих запитів.
- **Докази.** [Клієнтські й серверні умови](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/tests/final-desktop-download.py#L51-L183) · [Результати нативного стенда](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/web/results.json) · [Окремий Compose-протокол](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/docker.txt) · [HTTPS на OCI](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/oci.txt) · [Історична публічна політика v2.1.0](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/docs/evidence/final/web/availability.txt).

<a id="e18"></a>

### E18. Цілісність робочих даних при оновленні OCI

- **Мета.** Перевірити результати переходу робочої інсталяції з 2.1.0 на 2.1.1.
- **Версія.** Два стабільні випуски.
- **Стенд.** OCI Linux x64, systemd, PostgreSQL 16 та Caddy, наявні чотири встановлені бізнес-модулі.
- **Метод.** До заміни збірки зробити позасерверну зашифровану копію та контрольні відбитки, після заміни порівняти вибрані таблиці/ідентичності, перевірити обидва входи, серверні версії та файли відданих компонентів.
- **Критерій.** Та сама сукупність облікових і бізнес-даних, попередні компоненти доступні, health і версія відповідають новій збірці.
- **Результат.** Збіглися 14 відбитків. До й після оновлення збіглися контрольні кількості облікових записів, заявок, записів історії, сповіщень, принтерів та нотаток. Кількості рядків робочих таблиць зафіксовані в операційному протоколі. Пройшла перевірка восьми модульних компонентів і 14 файлів Web. Збережено попередній каталог сервера для контрольованого повернення.
- **Межа.** Відбитки засвідчують тотожність конкретних охоплених станів у два моменти. Службові тимчасові дані на кшталт нових сеансів авторизації поза цим порівнянням.
- **Докази.** [Що входить у відбитки](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/tests/rc3-data-checkpoint.sh) · [Зіставлення компонентів](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/tests/rc3-deployment.py) · [Операційний протокол без робочих значень](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/oci.txt).

**Межі всього набору.** Архів документує функціональні, інтеграційні й відновлювальні сценарії, ізоляцію прав і фактичні клієнтські інтерфейси. Для оцінки швидкодії потрібні окремі навантаження, визначені метрики та серії повторів. Для оцінки економічного ефекту потрібні базовий процес і вимірювання трудовитрат. Для висновку про сумісність із певною моделлю принтера потрібне її фізичне опитування та незалежне звірення показників. Таких вимірювань у наведеному корпусі немає.

<a id="matrix"></a>

## Компактний реєстр доказів

У стовпці «Код» указано реалізацію, «Перевірка» описує контрольовану дію, «Спостереження» веде до зафіксованого результату конкретної версії. Ідентифікатори E01–E18 зв’язують рядки з описами стенда, методики й обмежень вище.

| Твердження | Версія | Код | Перевірка | Спостереження |
|---|---|---|---|---|
| [E01](#e01). Імпорт Notes додав два UI, записи зберіг один backend | Етап 1 | [NotesModule](https://github.com/DesStalker/AdminCore/blob/042596711909c0f41d6be1497c92d7dc69357ba3/modules/Notes/backend/NotesModule.cs) | [Web](https://github.com/DesStalker/AdminCore/blob/042596711909c0f41d6be1497c92d7dc69357ba3/tests/web-smoke.py) · [Desktop](https://github.com/DesStalker/AdminCore/blob/042596711909c0f41d6be1497c92d7dc69357ba3/tests/desktop-smoke.ps1) | [Протокол і контрольні рядки](https://github.com/DesStalker/AdminCore/blob/042596711909c0f41d6be1497c92d7dc69357ba3/docs/stage-1.md#L44-L58) |
| [E02](#e02). При перериванні оновлення ядро відновлює код і дані | RC.4 | [Керування версіями](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/src/AdminCore.Kernel/ModuleKernel.Lifecycle.cs) | [KernelSmoke](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/tests/KernelSmoke/Program.cs) | [До/після перемикання](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/docs/evidence/rc4/kernel.txt) |
| [E03](#e03). Модульні логіни обмежені своїми БД | RC.4; 2.1.0 | [Provisioner](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/src/AdminCore.Kernel/Provisioner.cs) · [Підготовка кластера](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/deployment/db/setup.sql) | [Стан та ACL](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/tests/docker-state.sh) | [4 успішні, 24 відмови](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/docs/evidence/final/docker.txt#L16-L24) |
| [E04](#e04). Заявка із прив’язкою до принтера доступна в іншому клієнті | 2.0.0 | [TasksModule](https://github.com/DesStalker/AdminCore/blob/53cdb0b5db46692d38768ebeade39153767dfb44/modules/Tasks/backend/TasksModule.cs) | [Заявки API](https://github.com/DesStalker/AdminCore/blob/53cdb0b5db46692d38768ebeade39153767dfb44/tests/tasks-api.ps1) | [Звіт і парні знімки](https://github.com/DesStalker/AdminCore/blob/53cdb0b5db46692d38768ebeade39153767dfb44/docs/stages-2-4.md) |
| [E05](#e05). Довідник додає тип посилань та може бути вилучений | RC.2 | [Реєстр посилань](https://github.com/DesStalker/AdminCore/blob/1e8cb85ec334eb75660639aeaa865806b4f05dbb/src/AdminCore.Kernel/ModuleKernel.References.cs) | [Імпорт та видалення](https://github.com/DesStalker/AdminCore/blob/1e8cb85ec334eb75660639aeaa865806b4f05dbb/tests/fixture/references-acceptance.py) | [SHA й вибір приміщення](https://github.com/DesStalker/AdminCore/blob/1e8cb85ec334eb75660639aeaa865806b4f05dbb/docs/rc2.md) |
| [E06](#e06). Прямий/груповий доступ, видимість і відкликання розрізняються | 2.0.0; RC.3–RC.3.4 | [Групи](https://github.com/DesStalker/AdminCore/blob/5718508779c233c6c27bdccad56753d779e89165/src/AdminCore.Server/AccessGroups.cs) · [Захищені маршрути](https://github.com/DesStalker/AdminCore/blob/5718508779c233c6c27bdccad56753d779e89165/src/AdminCore.Server/Program.cs) | [Видимість](https://github.com/DesStalker/AdminCore/blob/de077dc2fecf5b06ab94a2955a18fcb673ead086/tests/rc3-visibility.py) · [Heartbeat](https://github.com/DesStalker/AdminCore/blob/53cdb0b5db46692d38768ebeade39153767dfb44/tests/desktop-heartbeat.ps1) | [Відповідь 403](https://github.com/DesStalker/AdminCore/blob/de077dc2fecf5b06ab94a2955a18fcb673ead086/docs/rc3.md#L33-L40) · [Успадкований доступ](https://github.com/DesStalker/AdminCore/blob/5718508779c233c6c27bdccad56753d779e89165/docs/evidence/rc3.4/windows-qa.txt) |
| [E07](#e07). Початковий грант зберігає адміністраторське відкликання | RC.4.1 | [Початкові дозволи](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/src/AdminCore.Server/InitialPermissions.cs) | [Сценарій міграції](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/tests/rc41-initial-permissions.py) | [13 перевірок](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/initial-permissions.txt) |
| [E08](#e08). Відомі й відсутні атрибути та помилки IPP мають різні результати | 2.0.0; RC.1 | [IppReader](https://github.com/DesStalker/AdminCore/blob/dee0fd57d600980ea17af3210cbb0287ca2462aa/modules/Printers/collector/IppReader.cs) | [Керовані Printer і Platform](https://github.com/DesStalker/AdminCore/blob/dee0fd57d600980ea17af3210cbb0287ca2462aa/tests/printers-ipp-fixture.py) | [Звіт про loopback](https://github.com/DesStalker/AdminCore/blob/dee0fd57d600980ea17af3210cbb0287ca2462aa/docs/stage-5.md#L50-L61) |
| [E09](#e09). Симульована телеметрія реально проходить HTTPS та відображається обома клієнтами | RC.1 | [Приймання телеметрії](https://github.com/DesStalker/AdminCore/blob/dee0fd57d600980ea17af3210cbb0287ca2462aa/modules/Printers/backend/PrinterModule.cs) | [Симулятор і контроль API](https://github.com/DesStalker/AdminCore/blob/dee0fd57d600980ea17af3210cbb0287ca2462aa/tests/printers-stage5-simulator.ps1) | [Протокол та зміни даних](https://github.com/DesStalker/AdminCore/blob/dee0fd57d600980ea17af3210cbb0287ca2462aa/docs/evidence/stage5/printers/README.md) |
| [E10](#e10). Два провайдери додають елементи до тих самих збірок оболонок | RC.4 | [Web](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/src/AdminCore.Web/client/shell-extensions.ts) · [Desktop](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/src/AdminCore.Desktop/WorkspaceExtensions.cs) | [Імпорти й SHA](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/tests/rc4-shell-web.py) · [Гостьовий сценарій](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/qa/windows/guest/Test-Extensions.ps1) | [SHA до/після](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/docs/evidence/rc4/web/web-results.json) · [Нативний прогін](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/docs/evidence/rc4/native/result.json) |
| [E11](#e11). Повторна доставка одного UUID не дублює Inbox | RC.4; RC.4.1 | [Маршрутизатор подій](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/src/AdminCore.Kernel/ModuleKernel.Events.cs) · [DeliverAsync](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/modules/Notifications/backend/Inbox.cs#L29-L48) | [Втрати підтверджень](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/tests/rc4-events-api.py#L187-L211) | [Події та регресія](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/events.txt) |
| [E12](#e12). Нову непризначену заявку доставлено 133 придатним адресатам | RC.4.1 | [Вибір виконавця й події](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/modules/Tasks/backend/TasksModule.Events.cs) · [Вибір одержувачів](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/src/AdminCore.Kernel/ModuleKernel.Events.cs) | [Синтетична аудиторія](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/tests/rc41-events-api.py#L168-L179) | [Фактичний результат](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/events.txt) |
| [E13](#e13). Справжня подія Tasks з’явилась у Windows, прочитання підтверджено у Web | RC.4.1 | [Інтеграція з Windows](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/src/AdminCore.Desktop/SystemNotifications.cs) · [Стан Inbox](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/modules/Notifications/backend/Inbox.cs) | [Ввід у гостьовому сеансі](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/qa/windows/guest/Test-UnreadPopover.ps1) · [Окремий Web-сеанс](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/tests/rc4-cross-read.py) | [Тег WinRT](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/native/result.json) · [Зіставлення UUID](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/cross-client/cross-client.json) |
| [E14](#e14). Нативну копію піднято в окремому кластері | 2.0.0; RC.4 → RC.4.1 | [Відновлення](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/deployment/restore.sh) | [Запуск відновленого сервера](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/tests/run-restored-server.sh) | [OCI → WSL](https://github.com/DesStalker/AdminCore/blob/53cdb0b5db46692d38768ebeade39153767dfb44/docs/stages-2-4.md) · [Контрольне повернення RC.4](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/rc4-1.md) |
| [E15](#e15). Нова Compose-інсталяція й відновлення з холодної копії | 2.1.0 | [Служби і томи](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/deployment/docker/compose.yaml) · [Копіювання та відновлення](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/deployment/docker/acctl) | [Контроль стану](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/tests/docker-state.sh) | [Знімок із 15 рядків та журнал перезапуску](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/docs/evidence/final/docker.txt) |
| [E16](#e16). Стандартне встановлення, оновлення, вхід, видалення Desktop | 2.1.0 | [Inno Setup](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/deployment/windows/AdminCore.iss) | [Гостьова перевірка](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/qa/windows/guest/Test-Installer.ps1) | [Установлення](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/docs/evidence/final/installer/install.json) · [Вхід](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/docs/evidence/final/installer/compose-login.json) |
| [E17](#e17). Setup з правильним SHA доступний лише чинному сеансу | 2.1.1 + Setup 2.1.0 | [Метадані й байти](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Server/DesktopDistribution.cs) · [Перевірка клієнтом](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Web/client/distribution.ts) | [HTTP та Chromium](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/tests/final-desktop-download.py) | [Нативний стенд](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/web/results.json) · [Compose](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/docker.txt) · [OCI](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/oci.txt) |
| [E18](#e18). Після робочого оновлення збіглася сукупність даних до й після | 2.1.1 | [Перемикання нативної збірки](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/deployment/activate.sh) | [Відбитки даних](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/tests/rc3-data-checkpoint.sh) | [14 збігів](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/oci.txt) |

<a id="screens"></a>

## Реєстр фактичних ілюстрацій

У таблиці відібрані файли з Git-каталогу `docs/evidence/`; кожне посилання вказує на конкретну версію оригінального PNG. Зразки попередніх етапів варто підписувати їхнім випуском, особливо при ілюструванні інтерфейсів входу та завантаження клієнта. Для порівняння інтерфейсів парні знімки мають відповідати однаковому бізнес-об’єкту або контрольній дії. Зберігати кадри в документі повторно не потрібно.

| Рекомендоване місце в роботі | Що видно на оригіналі | Випуск і файл у `docs/evidence/` |
|---|---|---|
| Модульність, перша демонстрація | Нотатки у встановленому Web-компоненті й записи сервера | Етап 1 · [oci-notes-web.png](https://github.com/DesStalker/AdminCore/blob/042596711909c0f41d6be1497c92d7dc69357ba3/docs/evidence/oci-notes-web.png) |
| Модульність, другий клієнт на тій самій ілюстрації | Нативна форма Notes, записи тієї самої OCI-інсталяції | Етап 1 · [oci-notes-desktop.png](https://github.com/DesStalker/AdminCore/blob/042596711909c0f41d6be1497c92d7dc69357ba3/docs/evidence/oci-notes-desktop.png) |
| Наскрізна обробка заявки, Web | Завершена заявка №1 після опрацювання в іншому клієнті | 2.0.0 · [stages-2-4/tasks-web-oci-completed.png](https://github.com/DesStalker/AdminCore/blob/53cdb0b5db46692d38768ebeade39153767dfb44/docs/evidence/stages-2-4/tasks-web-oci-completed.png) |
| Наскрізна обробка заявки, Desktop | Та сама заявка й історія в нативній формі оператора | 2.0.0 · [stages-2-4/oci-tasks-desktop.png](https://github.com/DesStalker/AdminCore/blob/53cdb0b5db46692d38768ebeade39153767dfb44/docs/evidence/stages-2-4/oci-tasks-desktop.png) |
| Міжмодульний пошук | Форма заявки й вибір об’єкта з незалежного довідника приміщень | RC.2 · [rc2/at-independent-provider.png](https://github.com/DesStalker/AdminCore/blob/1e8cb85ec334eb75660639aeaa865806b4f05dbb/docs/evidence/rc2/at-independent-provider.png) |
| Представлення структурованих посилань | Новий опис із вбудованим згадуванням у нативному редакторі | RC.3.1 · [rc3.1/tasks-native-inline.png](https://github.com/DesStalker/AdminCore/blob/ba15f7d67f7cafae23b30e40fc808bf31883ae97/docs/evidence/rc3.1/tasks-native-inline.png) |
| Повноваження та UX адміністратора | Підказка до зміни дозволу в нативному редакторі при клавіатурному фокусі | RC.3.4 · [rc3.4/desktop-keyboard.png](https://github.com/DesStalker/AdminCore/blob/5718508779c233c6c27bdccad56753d779e89165/docs/evidence/rc3.4/desktop-keyboard.png) |
| Повноваження та UX адміністратора | Вкладки редактора користувача й індикація незбережених прав у Web | RC.3.4 · [rc3.4/web-light.png](https://github.com/DesStalker/AdminCore/blob/5718508779c233c6c27bdccad56753d779e89165/docs/evidence/rc3.4/web-light.png) |
| Методика програмної симуляції | Windows-програма з переліком віртуальних пристроїв та органами зміни телеметрії | RC.1 · [stage5/printers/simulator.png](https://github.com/DesStalker/AdminCore/blob/dee0fd57d600980ea17af3210cbb0287ca2462aa/docs/evidence/stage5/printers/simulator.png) |
| Результати моніторингу | Web-картка архівного віртуального принтера із заминанням і показником тонера | RC.1 · [stage5/printers/web-light.png](https://github.com/DesStalker/AdminCore/blob/dee0fd57d600980ea17af3210cbb0287ca2462aa/docs/evidence/stage5/printers/web-light.png) |
| Результати моніторингу, кадр після зміни | Картка того самого принтера після переходу у готовність | RC.1 · [stage5/printers/web-recovery-oci.png](https://github.com/DesStalker/AdminCore/blob/dee0fd57d600980ea17af3210cbb0287ca2462aa/docs/evidence/stage5/printers/web-recovery-oci.png) |
| Контракт Shell Extensions, Web | Тестове незалежне розширення стану лабораторії над відкритою областю заявок | RC.4 · [rc4/web/web-shell-independent-fixture.png](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/docs/evidence/rc4/web/web-shell-independent-fixture.png) |
| Контракт Shell Extensions, Desktop | Інший глобальний елемент відкритий у нативній оболонці | RC.4 · [rc4/native/extensions-fixture.png](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/docs/evidence/rc4/native/extensions-fixture.png) |
| Алгоритм призначення | Сторінка правил Task Manager з режимом і вибором відповідального | RC.4 · [rc4/web-assignment.png](https://github.com/DesStalker/AdminCore/blob/bb72c72c14ee1aef4a5871b7ef16eafb86f8b045/docs/evidence/rc4/web-assignment.png) |
| Вихід бізнес-події до ОС | Відкритий системний центр Windows у гостьовому сеансі з карткою події заявки | RC.4.1 · [rc4.1/native/unread-toast.png](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/native/unread-toast.png) |
| Підтвердження міжклієнтської синхронізації | Запис у браузерній історії після прочитання в Desktop; UUID перевіряється за супровідним JSON | RC.4.1 · [rc4.1/cross-client/web-read-after-desktop.png](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/cross-client/web-read-after-desktop.png) |
| Інтерфейс сповіщень | Темна компактна панель непрочитаних при вузькому вікні, прокручується список | RC.4.1 · [rc4.1/web/popover-narrow-scroll.png](https://github.com/DesStalker/AdminCore/blob/c37a09f96105572f88355df955e4a60c64eb6061/docs/evidence/rc4.1/web/popover-narrow-scroll.png) |
| Встановлення та інтеграція | Робоча область встановленого Desktop у VM з видимим дозволеним Task Manager контейнерної інсталяції | 2.1.0 · [final/installer/setup-workspace.png](https://github.com/DesStalker/AdminCore/blob/de49b937767abcce6f6acd57324e100e386f9722/docs/evidence/final/installer/setup-workspace.png) |
| Захищене поширення Desktop, стан до входу | Форма авторизації фінальної версії без дії завантаження | 2.1.1 · [v2.1.1/web/login.png](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/web/login.png) |
| Захищене поширення Desktop, стан після входу | «Мій простір», картка Windows x64 v2.1.0 та її SHA-256 на сервері v2.1.1 | 2.1.1 · [v2.1.1/web/workspace-download.png](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/web/workspace-download.png) |

Для рисунків про доступ на рівні PostgreSQL, повторну доставку та 133 адресатів первинний матеріал — SQL-перевірки й журнали E03, E11, E12. Їх доречно подати таблицею результатів або діаграмою послідовності. Фотографії фізичного обладнання й екранні знімки лабораторного IPP-принтера як докази відсутні.

<a id="figures"></a>

## Матеріали для архітектурних рисунків

У документі є шість схем Mermaid, побудованих за кодом. Для верстки рукопису їм відповідають наведені нижче сюжети. Для трьох прикладних блок-схем джерелом є наведений поруч псевдокод або умови SQL. Знімки інтерфейсу з окремого реєстру демонструють результат відповідної операції.

| Рисунок і рекомендоване місце | Що нанести на схему або підписати в легенді | Чим перевірити |
|---|---|---|
| 1. Структура клієнт-серверної системи, проєктування | Web, Desktop, Collector → HTTPS → Caddy → єдиний Server/Kernel → PostgreSQL. Показати робочі БД ядра й кожного встановленого модуля. Окремо провести зв’язок від Collector до локального IPP-пристрою або програмного симулятора. | Структурна схема в розділі архітектури, Compose і нативне розгортання, E03, E08, E09, E15. |
| 2. Компоненти і залежності, проєктування | Серверні та клієнтські контракти, Kernel, Accounts, Broker, менеджер, модульні пакети й оболонки. Розрізнити залежність від контракту під час збирання та завантаження конкретного компонента під час виконання. | Діаграма компонентів, контрольні суми оболонок і тестовий пакет в E10. |
| 3. ER-модель, інформаційне забезпечення | Розташувати таблиці в рамках п’яти баз. Зв’язки FK залишити в рамках БД. Окремою умовною лінією позначити логічні згадки про користувача, модуль, принтер і об’єкт переходу; значення ліній пояснити в легенді. | Словник таблиць, ER-діаграма та опис обмежень у розділі даних, E03–E05. |
| 4. Послідовність встановлення та відновлення, алгоритмічне забезпечення | Контроль пакета, журнал, створення ролі й БД, міграції, завантаження й публікація. Для оновлення винести окремо резервну копію, старий пакет і гілку відновлення. | Діаграма послідовності життєвого циклу, лістинг відновлення й E01–E02. |
| 5. Пошук зв’язаного об’єкта, алгоритмічне забезпечення | Заявка → Broker → дозволений постачальник пошуку → БД власника → перевірене структуроване посилання. Виділити дві можливі відмови — недоступність постачальника й відсутність права. | Діаграма Broker, E04–E06. |
| 6. Доставка бізнес-події, алгоритмічне забезпечення | Бізнес-транзакція з Outbox → фонове читання → перевірка аудиторії → Notifications → запис одержувача. Показати повтор після відмови, ключ ідемпотентності й окреме отримання обома клієнтами. | Діаграма доставки, E11–E13. |
| 7. Розрахунок доступу та динамічних елементів, реалізація | Вхід із чинним сеансом, прямі та групові права, адміністративний доступ, глобальне обмеження, модульний дозвіл і дозволи дій. Для Shell Extensions показати появу й зняття елемента при новому стані доступу. | Розділи Kernel про дозволи та Shell, E06, E07, E10. |
| 8. Автопризначення заявки, прикладні алгоритми | Налаштований режим → перевірка кандидата → призначена або непризначена заявка → історія й відповідний тип події. Позначити, у якій транзакції зберігається рішення. | Псевдокод Task Manager, E11–E12. |
| 9. Актуальність принтера, прикладні алгоритми | Джерело спостереження → автентифіковане приймання → порівняння часу → останні показники → обчислення свіжості. Адміністративний простій вводиться окремо. Позначити останню відому телеметрію і час її отримання. | Псевдокод Collector, SQL Printer Monitoring і протоколи E08–E09. |

Для підписів рисунків 1–9 придатне формулювання «Побудовано за вихідним кодом AdminCore v2.1.1» із посиланням на відповідний файл. Для знімків екрана вказуйте версію первинного прогону, клієнт і тип стенда з реєстру ілюстрацій.

<a id="bibliography"></a>

## Зовнішні першоджерела для наукового і технічного опису

Дата перевірки електронних джерел — **01.12.2026**. Для статей наведено вихідні дані публікації, для RFC — метадані RFC Editor, для продуктів — сторінки авторів, документацію або картки конкретних версій. Дати публікації випуску й дати оновлення сторінки позначено окремо. «Б. д.» означає, що окрему дату матеріалу під час перевірки не встановлено. Прив’язку конкретного механізму до AdminCore підтверджують код і журнали з реєстру доказів цього документа.

### Наукові праці та архітектурні першоджерела

| № | Бібліографічний запис | Для якого висновку використовувати |
|---|---|---|
| Н1 | Parnas, D. L. *On the criteria to be used in decomposing systems into modules*. Communications of the ACM, 15(12), 1053–1058, 01.12.1972. DOI 10.1145/361598.361623. [ACM](https://doi.org/10.1145/361598.361623) | Обґрунтування декомпозиції за приховуваними рішеннями. У прототипі кожен модуль визначає зберігання доменних даних і надає зовнішній контракт. Теза статті про вигоди декомпозиції не є вимірюванням витрат на розробку AdminCore. |
| Н2 | Fielding, Roy Thomas. *Architectural Styles and the Design of Network-based Software Architectures*. Дисертація Ph.D., University of California, Irvine, 2000, розд. 5 «Representational State Transfer (REST)». [Титульний аркуш і зміст](https://ics.uci.edu/~fielding/pubs/dissertation/top.htm) · [Розділ 5](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm) | Походження клієнт-серверних обмежень REST і поняття представлення ресурсу. У реалізації є також явні маршрути команд `/actions`, сеанси та Broker. Висновок про дотримання всіх обмежень REST окремо не перевірявся. |
| Н3 | Saltzer, Jerome H., Schroeder, Michael D. *The Protection of Information in Computer Systems*. Proceedings of the IEEE, 63(9), 1278–1308, вересень 1975. DOI 10.1109/PROC.1975.9939. [IEEE](https://doi.org/10.1109/PROC.1975.9939) · [Авторська версія в MIT](https://web.mit.edu/Saltzer/www/publications/protection/) | Наукова основа принципів найменших привілеїв і перевірки кожного звернення. У роботі їх можна пов’язати з окремими ролями PostgreSQL та повторною перевіркою доступу до об’єкта під час читання сповіщення. |
| Н4 | Helland, Pat. *Life beyond Distributed Transactions: an Apostate’s Opinion*. Позиційна доповідь, 3rd Biennial Conference on Innovative Data Systems Research (CIDR), Asilomar, 7–10 січня 2007, с. 132–141. [Оригінал у матеріалах CIDR](https://www.cidrdb.org/cidr2007/papers/cidr07p15.pdf) | Для пояснення локальних транзакцій сутності, доставки повідомлень та повторного опрацювання. Архітектурне міркування допомагає інтерпретувати поділ БД. Випробування AdminCore проводилися на одновузловому прототипі. |
| Н5 | Richardson, Chris. *Pattern: Transactional outbox*. Каталог авторських архітектурних шаблонів Microservices.io, б. д. [Опис шаблону](https://microservices.io/patterns/data/transactional-outbox.html) | Практичне першоджерело для зв’язку бізнес-запису з вихідною подією в одній транзакції та ідемпотентності споживача. AdminCore має власний внутрішній диспетчер, обмеження повторів і строку доставки. Загальні властивості шаблону не доводять безумовної доставки у цьому продукті. |

### Протоколи, вебстандарт і контроль цілісності

| № | Документ, автор або редактори та дата | Застосування |
|---|---|---|
| С1 | Fielding, R., Nottingham, M., Reschke, J. (ред.). *HTTP Semantics*. IETF, STD 97, RFC 9110, червень 2022. DOI 10.17487/RFC9110. [RFC Editor](https://www.rfc-editor.org/info/rfc9110/) | Семантика GET, HEAD, умовних запитів, Range і кодів статусу. Для завантаження Setup ці ситуації перевірено окремими запитами. |
| С2 | Fielding, R., Nottingham, M., Reschke, J. (ред.). *HTTP Caching*. IETF, STD 98, RFC 9111, червень 2022. DOI 10.17487/RFC9111. [RFC Editor](https://www.rfc-editor.org/info/rfc9111/) | Директиви `private` і `no-store` у `Cache-Control`. Документ описує поведінку сумісного кешу, а журнал v2.1.1 засвідчує заголовки в конкретних відповідях сервера. |
| С3 | Jones, M., Hardt, D. *The OAuth 2.0 Authorization Framework: Bearer Token Usage*. IETF, RFC 6750, жовтень 2012, §2.1. DOI 10.17487/RFC6750. [RFC Editor](https://www.rfc-editor.org/info/rfc6750/) | Синтаксис `Authorization: Bearer`. У прототипі випадковий токен видає власна система сеансів. Використання цього заголовка не встановлює наявності потоку OAuth 2.0 або зовнішнього провайдера. |
| С4 | Bray, T. (ред.). *The JavaScript Object Notation (JSON) Data Interchange Format*. IETF, STD 90, RFC 8259, грудень 2017. DOI 10.17487/RFC8259. [RFC Editor](https://www.rfc-editor.org/info/rfc8259/) | Синтаксис даних REST API й `manifest.json`. Обов’язкові поля, перевірки версій і доступу визначені окремо контрактом AdminCore. |
| С5 | Sweet, M., McDonald, I. *Internet Printing Protocol/1.1: Encoding and Transport*. IETF, STD 92, RFC 8010, січень 2017. DOI 10.17487/RFC8010. [RFC Editor](https://www.rfc-editor.org/info/rfc8010/) | Формат двійкового повідомлення IPP і передавання через HTTP. Це підстава для опису кодування запиту й розбору відповіді Collector, перевірених на контрольованому протокольному стенді. |
| С6 | Sweet, M., McDonald, I. *Internet Printing Protocol/1.1: Model and Semantics*. IETF, STD 92, RFC 8011, січень 2017. DOI 10.17487/RFC8011. [RFC Editor](https://www.rfc-editor.org/info/rfc8011/) | Операція `Get-Printer-Attributes`, об’єкт Printer та атрибути стану. Наявність конкретних лічильників, описів помилок і витратних матеріалів залежить від пристрою. |
| С7 | National Institute of Standards and Technology. *Secure Hash Standard (SHS)*. FIPS PUB 180-4, редакція серпня 2015. DOI 10.6028/NIST.FIPS.180-4. [NIST](https://csrc.nist.gov/pubs/fips/180-4/upd1/final) | Визначення SHA-256 для перевірки тотожності байтів інсталятора й компонентів. У висновках слід окремо розглядати контроль цілісності та посвідчення видавця цифровим підписом. |
| С8 | WHATWG. *HTML Standard* (Living Standard), §4.13 «Custom elements». Переглянута пряма вебредакція позначена «Last Updated 1 December 2026». [WHATWG](https://html.spec.whatwg.org/multipage/custom-elements.html) | Реєстрація, імена й життєвий цикл користувацьких елементів. Нормативна модель дає підставу пояснити обмеження повторної реєстрації імені компонента в тому самому реєстрі документа. |

### Офіційна документація інструментів і платформ

| № | Першоджерело | Застосування у кваліфікаційній роботі |
|---|---|---|
| Д1 | Microsoft. *ASP.NET Core fundamentals overview*, документація для ASP.NET Core 10.0. На сторінці вказано оновлення 25.09.2026. [Microsoft Learn](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/?view=aspnetcore-10.0) | Хост застосунку, реєстрація сервісів, конвеєр middleware й Kestrel. Правила обробки сеансів і версій визначає код AdminCore. |
| Д2 | Microsoft. *About System.Runtime.Loader.AssemblyLoadContext*. Оновлено 11.03.2026. [Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/core/dependency-loading/understanding-assemblyloadcontext) | Контексти завантаження, ідентичність типів і спільні залежності Kernel та плагінів. Документація безпосередньо пояснює межі ізоляції коду в одному процесі. |
| Д3 | The PostgreSQL Global Development Group. *PostgreSQL 16 Documentation*, §§5.4, 5.7 та довідка `CREATE DATABASE`. Серія 16 випущена 14.09.2023, версія 16.16 контейнерного комплекту — 12.11.2026. [Release 16](https://www.postgresql.org/docs/16/release-16.html) · [Release 16.16](https://www.postgresql.org/docs/16/release-16-16.html) · [Constraints](https://www.postgresql.org/docs/16/ddl-constraints.html) · [Privileges](https://www.postgresql.org/docs/16/ddl-priv.html) · [CREATE DATABASE](https://www.postgresql.org/docs/16/sql-createdatabase.html) | Семантика `PRIMARY KEY`, `UNIQUE`, FK, прав `CONNECT` і `PUBLIC`, копії з `TEMPLATE` та заборони `CREATE DATABASE` у звичайному транзакційному блоці. |
| Д4 | Проєкт Npgsql. *Npgsql Basic Usage*, б. д. Пакет *Npgsql 10.0.4*, опубліковано 20.11.2026. У маніфесті пакета авторами вказані Shay Rojansky, Nikita Kazmin, Brar Piening, Nino Floris, Yoh Deadfall, Austin Drenski, Emil Lenngren, Francisco Figueiredo Jr., Kenji Uno. [Довідник](https://www.npgsql.org/doc/basic-usage.html) · [Картка точного випуску NuGet](https://www.nuget.org/packages/Npgsql/10.0.4) · [Авторський склад у маніфесті](https://api.nuget.org/v3-flatcontainer/npgsql/10.0.4/npgsql.nuspec) | Параметризовані команди, з’єднання, транзакції, пул. Приклади AdminCore використовують `NpgsqlConnection` і `NpgsqlCommand`. |
| Д5 | Rosenwasser, Daniel. *Announcing TypeScript 5.9*. Microsoft, 01.08.2025. Microsoft TypeScript Team. *TypeScript 5.9.3*, 01.10.2025. [Оголошення](https://devblogs.microsoft.com/typescript/announcing-typescript-5-9/) · [Випуск компілятора](https://github.com/microsoft/TypeScript/releases/tag/v5.9.3) | Типізація й трансляція модулів Web у JavaScript. Точна залежність для збирання зафіксована у `package-lock.json`. |
| Д6 | AvaloniaUI. *What is Avalonia?*, документація гілки 11, б. д. Команда AvaloniaUI. *11.3.23*, випуск 09.11.2026. [Документація v11](https://v11.docs.avaloniaui.net/docs/overview/what-is-avalonia/) · [Випуск 11.3.23](https://github.com/AvaloniaUI/Avalonia/releases/tag/11.3.23) | Нативна оболонка й модульні подання Windows. Версія залежності зіставляється з `AdminCore.Desktop.csproj`. |
| Д7 | Docker, Inc. *Control startup and shutdown order in Compose*. У метаданих сторінки `og:updated_time` — 20.11.2026. [Docker Docs](https://docs.docker.com/compose/how-tos/startup-order/) | `depends_on`, `healthcheck` і умова `service_healthy`. Фактичні порядок запуску та збереження даних підтверджують конфігурація Compose й окремий журнал стенда. |
| Д8 | Caddy Web Server. *reverse_proxy (Caddyfile directive)*, б. д. Команда Caddy. *v2.11.9*, опубліковано 05.11.2026. [Директива](https://caddyserver.com/docs/caddyfile/directives/reverse_proxy) · [Випуск Caddy](https://github.com/caddyserver/caddy/releases/tag/v2.11.9) | Проксіювання HTTP-запитів з HTTPS-зовнішнього контуру до API. Схему підключення слід брати з нативного або контейнерного `Caddyfile` відповідної інсталяції. |
| Д9 | Jordan Russell, Martijn Laan / Inno Setup. *Inno Setup 6 Revision History*, запис «6.7.3» від 26.05.2026. Довідкові статті *[Setup]: PrivilegesRequired* та *[Setup]: AppId*, б. д. [Історія](https://jrsoftware.org/files/is6-whatsnew.htm) · [PrivilegesRequired](https://jrsoftware.org/inno-setup/documentation/topic_setup_privilegesrequired.htm) · [AppId](https://jrsoftware.org/inno-setup/documentation/topic_setup_appid.htm) | Інсталяція для поточного користувача та збереження ідентичності програми при оновленні. Windows Setup у v2.1.1 залишається прийнятою збіркою продукту 2.1.0. |
| Д10 | Microsoft / Playwright contributors. *Installation*. Playwright for Python, б. д. [Документація](https://playwright.dev/python/docs/intro) | Методика відтворення дій браузера в headless-режимі. Підтвердження спостережень забезпечують сценарії й результати конкретного стенда. |
| Д11 | Microsoft. *Manage Windows Virtual Machines with PowerShell Direct*. Оновлено 28.10.2025. [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/powershell-direct) | PowerShell Direct для команд і передавання файлів між Hyper-V-хостом і гостем. Нативні GUI-дії AdminCore запускалися додатковим механізмом в інтерактивному гостьовому сеансі. |

<a id="knutd"></a>

## Нормативні матеріали КНУТД та застосування до рукопису

Після складання технічного пакета перевірено матеріали Moodle та два оприлюднені університетом примірники положення зі змінами 2026 року. Для оформлення й подання роботи користуйтеся [остаточною довідкою КНУТД](KNUTD/KNUTD-Academic-Requirements.md) та [реєстром першоджерел](KNUTD/Sources.md). Нижче збережено реквізити примірника, використаного при первісному технічному дослідженні.

**Що знайдено.** У перевірених локальних матеріалах проєкту та навчальних каталогах окремих затверджених кафедральних рекомендацій для оформлення цієї магістерської роботи не ідентифіковано. Знайдені матеріали практики, лабораторних робіт або приклади робіт інших авторів мають інше призначення. Додаткове джерело — чинне університетське **Положення про атестацію студентів та екзаменаційну комісію**. Його ухвалила Вчена рада КНУТД 04.09.2023, протокол № 1, увів у дію наказ ректора від 06.09.2023 № 265. Прочитаний 01.12.2026 текст включає зміни наказу від 09.11.2026 № 31-ОРГ-2026. Видання ідентифікується також за SHA-256 офіційного PDF `dcbecd374170c38205be41a1f306910a5e7ad635c654d293f4cb6eb25eb80c07`. [Каталог нормативних документів КНУТД](https://www.knutd.edu.ua/university/dostup-do-pi/) · [Положення з додатками, PDF](https://www.knutd.edu.ua/files/ekts/documents/Polozh-pro-atest-stud-ta-exam-kom-KNUTD.pdf)

| Що регламентовано | Як застосувати до кваліфікаційної роботи |
|---|---|
| Типова будова, додатки 3, 5, 6 | Уніфіковані титульна сторінка й завдання, анотації українською та англійською, ключові слова у називному відмінку, зміст, вступ, основні розділи, загальні висновки, джерела та за потреби додатки. Заголовки змісту відтворюють заголовки тексту й мають номер початкової сторінки. Кожний основний розділ завершується власними висновками. |
| Вступ, додаток 6 | Обґрунтувати проблему й методи, сформулювати мету, завдання, об’єкт, предмет, інформаційну базу й практичне значення. Новизну та апробацію зазначають за наявності підстав. Джерела технічних тверджень цього проєкту наведено в реєстрі E01–E18. |
| Використання ШІ, п. 4.7 і додаток 6 | За використання ШІ в роботі вказати мету, спосіб, інструмент та обсяг використання, конкретні частини й характер завдань. Для цієї довідки Codex зіставляв код і журнали, формував схеми та впорядковував посилання. Прийняті випуски, авторство висновків здобувача й документально підтверджені прогони мають власне походження. |
| Джерела й додатки, додаток 6 | Список оформлюють за державним стандартом. Кількість джерел установлюють рекомендації кафедри. Додатки після списку джерел доречні для лістингів, повної ER-схеми, протоколів і великих таблиць. |
| Детальні вимоги, п. 4.13 | Методичні рекомендації відповідної освітньої програми визначають обсяг, оформлення та детальні критерії оцінювання. Значення полів, шрифт, мінімум сторінок або джерел для конкретної програми з матеріалів AdminCore встановити неможливо. |
| Формальне подання завершеної роботи, пп. 4.9–4.12 | За календарним планом, щонайпізніше за два тижні до початку атестації, здобувач подає до електронного кабінету PDF, підписаний особистим КЕП, з прізвищем і групою в назві файла. Далі передбачено перевірку, висновок і процедуру допуску. Цьогоднішнє ознайомлення керівника з технічною довідкою має самостійне призначення. |

Нормативні підстави для таблиці — розділ 4 та додаток 6 Положення. [Розділ 4](https://www.knutd.edu.ua/files/ekts/documents/Polozh-pro-atest-stud-ta-exam-kom-KNUTD.pdf#page=4) · [Додаток 6, с. 20](https://www.knutd.edu.ua/files/ekts/documents/Polozh-pro-atest-stud-ta-exam-kom-KNUTD.pdf#page=20)

Окремо КНУТД публікує односторінкову довідку про випускну роботу магістра спеціальності 123 «Комп’ютерна інженерія». Для цієї програми вона підтверджує поєднання теоретичної та практичної частин. У довідці відсутні персональний автор, дата видання й числові вимоги до оформлення. Належність автора роботи AdminCore до конкретної освітньої програми за цим джерелом установити неможливо. [Довідка КНУТД](https://knutd.edu.ua/files/ekts/friit_mgchki/2.1.5_friit_mgchki_kvalif_robota.pdf) · [Відомості про самооцінювання програми, с. 14](https://www.knutd.edu.ua/files/ekts/results_monitoring/2mag/123mgki/123mgki_CO_form.pdf#page=14)
