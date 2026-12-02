"""Fill the editable KNUTD Word forms. Original document bodies are hash-checked."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re
from zipfile import ZipFile

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH as Align
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor
from docx.text.paragraph import Paragraph

FORM_HASHES = {
    "KNUTD-title-2026.docx": "e98e2cfc2b1f878845fb5aa8c8b7a9907b10f19699cfad079599615b06f2a7a3",
    "KNUTD-assignment-calendar-2026.docx": "2db36632325fe0b207b6ef85899bf08929086f8980fa83fdcfac72304083ee56",
}
RED = RGBColor.from_string("BD1726")


def read_form(folder, name):
    path = folder / name
    with ZipFile(path) as package:
        digest = hashlib.sha256(package.read("word/document.xml")).hexdigest()
    if digest != FORM_HASHES[name]:
        raise ValueError("The editable KNUTD form differs from the registered source: " + name)
    return Document(path)


def insert(doc, element):
    doc._element.body.sectPr.addprevious(deepcopy(element))


def form_line(paragraph, text, *, size=14, left=0, before=0, after=0,
              align=Align.LEFT, bold=False, page_break=False):
    """Retain the source paragraph and its horizontal/page flow; fill runs in Word."""
    p = paragraph
    p.clear()
    prop = p._p.get_or_add_pPr()
    for key in ("pStyle", "numPr", "outlineLvl", "tabs"):
        for el in prop.findall(qn("w:" + key)):
            prop.remove(el)
    fmt = p.paragraph_format
    fmt.left_indent, fmt.right_indent, fmt.first_line_indent = Mm(left), Mm(0), Mm(0)
    fmt.space_before, fmt.space_after, fmt.line_spacing = Pt(before), Pt(after), 1
    fmt.page_break_before, fmt.keep_with_next, fmt.keep_together = page_break, False, True
    p.alignment = align
    for piece in re.split(r"(\[[^\]]+\])", text):
        if piece:
            run = p.add_run(piece)
            run.font.name, run.font.size, run.bold = "Times New Roman", Pt(size), bold
            run.font.color.rgb = RED if piece.startswith("[") else RGBColor(0, 0, 0)
    return p._p


def cover(doc, source, cfg):
    ps = source.paragraphs
    def line(i, text, **style):
        insert(doc, form_line(ps[i], text, **style))
    line(0, ps[0].text, align=Align.CENTER, size=14)
    line(2, ps[2].text, align=Align.CENTER, size=13, after=18)
    line(4, cfg["faculty"], align=Align.CENTER, after=5)
    line(8, cfg["department"], align=Align.CENTER, after=48)

    line(15, "КВАЛІФІКАЦІЙНА РОБОТА", align=Align.CENTER, bold=True, size=16)
    line(16, "на тему", align=Align.CENTER, size=15, after=6)
    line(17, cfg["title"].replace(" адміністративно-", "\nадміністративно-"), align=Align.CENTER, size=16, bold=True, after=27)
    line(21, "Рівень вищої освіти — " + cfg["degree"], after=7)
    line(25, "Спеціальність — " + cfg["specialty"], after=7)
    line(33, "Освітня програма — «" + cfg["program"] + "»", after=7)
    line(35, "Форма здобуття освіти — " + cfg["attendance"], after=30)

    line(39, "Виконав студент групи " + cfg["group"], left=68, size=13, after=3)
    line(40, cfg["student_title"], left=68, size=14, after=15)
    line(44, "Керівник", left=68, size=13, after=3)
    line(45, cfg["supervisor_degree"] + ", " + cfg["supervisor_position"], left=68, size=12)
    line(46, cfg["supervisor_title"], left=68, size=14, after=15)
    line(48, "Рецензент", left=68, size=13, after=3)
    line(50, "[Науковий ступінь, вчене звання, прізвище та ініціали]", left=68, size=12)
    line(58, "Київ " + cfg["year"], align=Align.CENTER, before=116)


def assignment(doc, source, cfg):
    ps = source.paragraphs
    def line(i, text, **style):
        insert(doc, form_line(ps[i], text, **style))
    line(0, ps[0].text, align=Align.CENTER, size=13, after=13, page_break=True)
    line(2, cfg["faculty"], size=13, after=4)
    line(4, cfg["department"], size=13, after=4)
    line(6, "Рівень вищої освіти — " + cfg["degree"], size=13, after=4)
    line(9, "Спеціальність — " + cfg["specialty"], size=13, after=4)
    line(13, "Освітня програма — «" + cfg["program"] + "»", size=13, after=13)
    line(16, "ЗАТВЕРДЖУЮ", left=95, bold=True, size=13, after=2)
    line(17, "Завідувач кафедри " + cfg["department_short"], left=95, size=12, after=2)
    line(18, cfg["chair_qualification"], left=95, size=12, after=2)
    line(19, "__________  " + cfg["chair_signature"], left=95, size=12, after=2)
    line(21, "[Дата затвердження]", left=95, size=12, after=16)
    line(23, "ЗАВДАННЯ", align=Align.CENTER, bold=True, size=14)
    line(24, "НА КВАЛІФІКАЦІЙНУ РОБОТУ СТУДЕНТУ", align=Align.CENTER, bold=True, size=14, after=4)
    line(26, "Петровцю Івану Леонідовичу", align=Align.CENTER, size=14, after=13)
    line(28, "1. Тема кваліфікаційної роботи", bold=True, size=13, after=2)
    line(29, cfg["title"] + ".", size=13, after=4)
    line(31, f'Керівник роботи — {cfg["supervisor"]}, {cfg["supervisor_degree"]} (посада — {cfg["supervisor_position"]}).', size=13, after=4)
    line(34, "Тема й керівник затверджені наказом КНУТД від [дата наказу] № [номер].", size=13, after=10)
    line(35, "2. Вихідні дані до кваліфікаційної роботи", bold=True, size=13, after=2)
    line(36, cfg["inputs"], size=13, after=10)
    line(38, "3. Зміст кваліфікаційної роботи", bold=True, size=13, after=2)
    line(39, cfg["scope"], size=13, after=10)
    line(42, "4. Дата видачі завдання — [дата].", size=13)


def calendar(doc, source, cfg):
    ps = source.paragraphs
    insert(doc, form_line(ps[45], ps[45].text, bold=True, align=Align.CENTER,
                          before=8, after=12, page_break=True))
    # These are the two original tables left after excluding the optional consultant table.
    table = source.tables[1]
    for i, row in enumerate(table.rows):
        for j, cell in enumerate(row.cells):
            p = cell.paragraphs[0]
            value = cell.text.strip()
            if i > 0 and j == 2:
                value = "[Термін]"
            elif 2 <= i <= 4 and j == 1:
                value = cfg["chapters"][i - 2]
            elif i == 8 and j == 1:
                value = "Подання кваліфікаційної роботи на рецензування"
            elif i == 7 and j == 1:
                value = "Завантаження завершеної кваліфікаційної роботи з КЕП до електронного кабінету"
            elif i == 0:
                value = ["№ з/п", "Назва етапу кваліфікаційної роботи", "Орієнтовний термін виконання"][j]
            form_line(p, value, align=Align.LEFT if j == 1 and i else Align.CENTER,
                      size=12, bold=(i == 0), before=3, after=3)
            for extra in cell.paragraphs[1:]:
                extra._p.getparent().remove(extra._p)
    for row in table.rows:
        row.height = None
    insert(doc, table._tbl)
    insert(doc, form_line(ps[49], "Із завданням ознайомлений", size=13, before=24, after=8))
    signatures = source.tables[2]
    for i, row in enumerate(signatures._tbl.tr_lst):
        for j, tc in enumerate(row.tc_lst):
            text = [
                ["Студент", "", "", cfg["student_signature"]],
                ["", "(підпис)", "", "(власне ім’я та прізвище)"],
                ["Керівник роботи", "", "", cfg["supervisor_signature"]],
                ["", "(підпис)", "", "(власне ім’я та прізвище)"],
            ][i][j]
            p = Paragraph(tc.p_lst[0], signatures._parent)
            form_line(p, text, size=10 if i % 2 else 12,
                      align=Align.CENTER if j else Align.LEFT,
                      before=9 if i == 2 else 1, after=2)
            for extra in tc.p_lst[1:]:
                tc.remove(extra)
    insert(doc, signatures._tbl)


def front_pages(doc, root, tmp=None):
    cfg = json.loads((root / "manuscript/front-fields.json").read_text("utf-8-sig"))
    folder = root / "KNUTD/Forms"
    cover(doc, read_form(folder, "KNUTD-title-2026.docx"), cfg)
    form = read_form(folder, "KNUTD-assignment-calendar-2026.docx")
    assignment(doc, form, cfg)
    calendar(doc, form, cfg)


def style_abstracts(doc):
    """Apply the layout of the supplied example without importing its personal data."""
    first = False
    in_abstract = False
    for p in doc.paragraphs:
        if p.text in ("АНОТАЦІЯ", "ABSTRACT"):
            first = in_abstract = True
            continue
        if not in_abstract or not p.text.strip():
            continue
        if first:
            # Author and title only; the institutional details are ordinary body text.
            separator = re.search(r"(?<=\.)\s+(?=Кваліфікаційна|Master[’']s)", p.text)
            text = p.text
            p.clear()
            if separator:
                p.add_run(text[:separator.start()]).bold = True
                p.add_run(text[separator.start():])
            else:
                p.add_run(text).bold = True
            first = False
        if p.text.startswith(("Ключові слова", "Keywords")):
            for r in p.runs:
                r.italic = True
            in_abstract = False
