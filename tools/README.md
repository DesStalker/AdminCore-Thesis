# Складання третьої редакції

Тексти розташовано в `manuscript/`. Порядок розділів визначає `build_manuscript.py`. Номери в квадратних дужках відповідають файлу `bibliography.md`. Зміст рукопису, формулу й нумеровані підписи оформлено полями та елементами Word. Формат `{{RED:текст}}` позначає погоджене тимчасове поле у тексті. Кількісні дані двох анотацій обчислюються під час складання та пагінації. [Початкові редаговані форми](../KNUTD/Forms/README.md) · [Текст і реквізити бланків](../manuscript/front-fields.json).

## Середовище й послідовність

Для складання потрібні Python 3, python-docx 1.2.0, Pillow 13.0.0, lxml 6.1.1 і pypdf 6.21.4. PDF підготовлено в Microsoft Word для Windows. Для відтворення переносів потрібен шрифт Times New Roman. Сценарії рисунків використовують Arial або DejaVu Sans. Готові PNG збережено в репозиторії.

```powershell
python -m pip install python-docx==1.2.0 Pillow==13.0.0 lxml==6.1.1 pypdf==6.21.4
python tools/build_manuscript.py
./tools/export_word.ps1 -Docx ./handoff/2026-12-02/AdminCore-Thesis-Draft-v3.docx
python tools/check_manuscript.py
```

Експортер у фоновому Word оновлює зміст, поля сторінок та підписи, рендерить PDF і синхронізує кеш поля NUMPAGES у DOCX. Перевірка зіставляє фактичні й надруковані кількості, черговість підписів, адреси гіперпосилань, бібліографічні посилання, зміст і 18 записів дослідів. Перша редакція та її засоби складання доступні у [версії 225820de](https://github.com/DesStalker/AdminCore-Thesis/tree/225820de06b806a22618af4def4950352ceb3688).

## Рисунки та лістинги

`python tools/draw_figures.py` оновлює структурні схеми й два фрагменти скриншотів. `python tools/draw_er.py` будує ER-схеми. Для зміни тексту запускати ці команди не потрібно. Для 3.4 і 3.5 координати обрізання повних вихідних PNG містить функція `crop_evidence` та [каталог оригіналів](../manuscript/figures/originals/). Пікселі в обраних ділянках збережено.

[Рис. 3.2, Web v2.1.1](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/v2.1.1/web/workspace-download.png) · [Рис. 3.3, Desktop 2.1.0 у Windows QA](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/docs/evidence/final/installer/setup-workspace.png) · [Рис. 3.4, каталог принтерів](https://github.com/DesStalker/AdminCore/blob/dee0fd57d600980ea17af3210cbb0287ca2462aa/docs/evidence/stage5/printers/web-light.png) · [Рис. 3.5, редактор заявки](https://github.com/DesStalker/AdminCore/blob/ba15f7d67f7cafae23b30e40fc808bf31883ae97/docs/evidence/rc3.1/tasks-web-inline.png).

У `manuscript/listings/` збережено фрагменти контрольного коду v2.1.1. А.1 відповідає рядкам 17–26 файла контрактів, А.2 і А.3 — рядкам 10–23 та 25–39 обробника подій. [Контракти](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/src/AdminCore.Contracts/ModuleEvents.cs#L17-L26) · [Обробник подій](https://github.com/DesStalker/AdminCore/blob/b186785e22e9d9641c38ceb9ec1daaecf297466d/modules/Tasks/backend/TasksModule.Events.cs#L10-L39).
