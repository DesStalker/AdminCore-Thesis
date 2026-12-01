# Складання рукопису

Редагуйте розділи в `manuscript/`. Назви файлів визначають послідовність у `build_manuscript.py`. Посилання у квадратних дужках відповідають одному списку в `bibliography.md`. Вступні аркуші використовують незмінений PDF з `KNUTD/Forms/` як джерело офіційного бланка. Перед компонуванням прибираються заголовки й колонтитули додатків до положення. Заповнювані значення виводяться окремим редагованим текстом Word. Їхнє координатне розміщення та текст містить `manuscript/front-fields.json`.

Складання потребує Python 3 з python-docx 1.2.0, Pillow 13.0.0, pypdfium2 5.13.0 і lxml 6.1.1. Для фінального оновлення полів та експорту використано встановлений Microsoft Word для Windows, окремий невидимий екземпляр через COM. Для відтворення однакових переносів потрібен Times New Roman. Готові PNG входять до репозиторію. Щоб змінити рисунок, відредагуйте відповідний сценарій та перезберіть PNG. Для креслення звичайних схем потрібні Arial або DejaVu Sans, для відтворення титулу на Windows — Times New Roman.

```powershell
python -m pip install python-docx==1.2.0 Pillow==13.0.0 pypdfium2==5.13.0 lxml==6.1.1
python tools/draw_figures.py
python tools/draw_er.py
python tools/build_manuscript.py
./tools/export_word.ps1 -Docx ./AdminCore-Thesis-Draft.docx
```

Установка бібліотек потрібна лише для нового середовища. Сценарій складання формує DOCX у корені репозиторію. Експорт через Word оновлює зміст, номери сторінок і послідовності підписів, зберігає DOCX та створює відповідний PDF. Після зміни кількості рисунків, таблиць або джерел звірте номери й текстові посилання в розділах, повторно відрендерте та перегляньте змінені сторінки. Вихідний формат діаграм — код у `draw_figures.py` та `draw_er.py`.

Для додаткової автоматичної перевірки встановіть `pypdf==6.21.4` і виконайте `python tools/check_manuscript.py`. Сценарій зіставить поля Word, підписи, посилання на джерела, межі розділів у PDF та всі 18 записів експериментального реєстру.

## Походження ілюстрацій і лістингів

Рисунки 1.1, 2.1–2.5, 3.1, 3.6 та Б.1–Б.2 побудовані за контрактами і даними прототипу. Для походження чисел та інтерпретації стрілок див. розділи 2–3 й додаток Б. Чотири PNG інтерфейсу перенесено побайтово з програмного репозиторію. Це незалежні ілюстрації випробувань різних версій. [Рис. 3.2, Web v2.1.1](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/web/workspace-download.png) · [Рис. 3.3, Desktop 2.1.0 у Windows QA](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/final/installer/setup-workspace.png) · [Рис. 3.4, симулятор і каталог принтерів](https://github.com/DesStalker/AdminCore/blob/dee0fd57d600980ea17af3210cbb0287ca2462aa/docs/evidence/stage5/printers/web-light.png) · [Рис. 3.5, редактор заявки](https://github.com/DesStalker/AdminCore/blob/ba15f7d67f7cafae23b30e40fc808bf31883ae97/docs/evidence/rc3.1/tasks-web-inline.png)

Лістинги додатка А збережено у `manuscript/listings/` з оригінальною послідовністю рядків. А.1 відповідає рядкам 17–26 файла контракту, А.2 — рядкам 10–23, А.3 — рядкам 25–39 файла обробника. [Контракти](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Contracts/ModuleEvents.cs#L17-L26) · [Обробник подій](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.Events.cs#L10-L39)
