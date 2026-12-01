"""Render the two Ukrainian, print-scale ER figures from the v2.1.1 DDL.

Use Python 3 and Pillow. The output goes to manuscript/figures beside tools/.
Physical foreign keys are solid lines with parent and child multiplicities.
The relation derived by UNION ALL appears separately, with its inputs named.
"""

from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


OUT = Path(__file__).resolve().parents[1] / "manuscript" / "figures"
WIDTH = 1740
LEFT = (52, 732)
RIGHT = (990, 1688)
INK = "#182632"
MUTED = "#435463"
BORDER = "#83909a"
LINE = "#365363"
PAPER = "#ffffff"

# SQL identifiers are case-sensitive in perception even though the DDL uses
# lower case. Keep each identifier whole when choosing line breaks below.
FONT_DIRS = (
    Path("C:/Windows/Fonts"),
    Path("/usr/share/fonts/truetype/dejavu"),
    Path("/Library/Fonts"),
)


@lru_cache(maxsize=None)
def font(size, bold=False):
    names = ("arialbd.ttf", "DejaVuSans-Bold.ttf", "Arial Bold.ttf") if bold else (
        "arial.ttf", "DejaVuSans.ttf", "Arial.ttf"
    )
    for directory in FONT_DIRS:
        for name in names:
            candidate = directory / name
            if candidate.is_file():
                return ImageFont.truetype(str(candidate), size)
    raise RuntimeError("Install Arial or DejaVu Sans to render the figures.")


class Sheet:
    def __init__(self, height):
        self.image = Image.new("RGB", (WIDTH, height), PAPER)
        self.draw = ImageDraw.Draw(self.image)
        self.boxes = []

    def label(self, x, y, text, size, limit, *, fill=INK, bold=False):
        # Validate every text run at generation time. Font substitution on
        # Linux may require slightly smaller type than the Windows original.
        for chosen in range(size, 29, -1):
            face = font(chosen, bold)
            if self.draw.textlength(text, font=face) <= limit:
                self.draw.text((x, y), text, font=face, fill=fill, anchor="lt")
                return
        raise ValueError(f"Text exceeds its column: {text!r}")

    def section(self, y, title, group):
        self.label(52, y, title, 44, 1030, bold=True, fill=group)
        self.draw.line((52, y + 57, WIDTH - 52, y + 57), fill=group, width=3)

    def card(self, span, y, bottom, title, fields, *, color=LINE, tint="#eef3f5"):
        x, right = span
        box = (x, y, right, bottom)
        for a, b, c, d in self.boxes:
            if max(x, a) < min(right, c) and max(y, b) < min(bottom, d):
                raise ValueError(f"Overlapping entities: {title}")
        self.boxes.append(box)
        self.draw.rectangle(box, fill=PAPER, outline=BORDER, width=3)
        self.draw.rectangle((x + 3, y + 3, right - 3, y + 64), fill=tint)
        self.draw.rectangle((x + 3, y + 3, x + 10, y + 64), fill=color)
        self.label(x + 23, y + 16, title, 40, right - x - 44, bold=True)
        # A field without a tag continues the previous value; an em dash
        # marks an ordinary (non-key) attribute, not a relationship.
        for i, (tag, value) in enumerate(fields):
            line_y = y + 84 + i * 48
            if line_y + 36 >= bottom:
                raise ValueError(f"Insufficient entity height: {title}")
            if tag:
                self.label(x + 23, line_y, tag, 32, 114, fill=color, bold=True)
            indent = 161 if tag == "CHECK" else 140
            self.label(x + indent, line_y, value, 35, right - x - indent - 20)

    def relation(self, points, low, high="0..*"):
        # All drawings go parent -> child spatially. Multiplicities are
        # printed next to their respective ends, not on the intermediate bend.
        self.draw.line(points, fill=LINE, width=5, joint="curve")
        x, y = points[0]
        end, y2 = points[-1]
        self.label(x + 11, y - 42, low, 34, 54, bold=True, fill=LINE)
        self.label(end - 88, y2 - 42, high, 34, 77, bold=True, fill=LINE)

    def note(self, y, text):
        self.label(52, y, text, 32, WIDTH - 104, fill=MUTED)

    def save(self, name):
        OUT.mkdir(parents=True, exist_ok=True)
        self.image.save(OUT / name, dpi=(300, 300), optimize=True)


def core():
    g = Sheet(2005)
    burgundy, pink = "#76324b", "#f4edf0"
    g.section(38, "БД admincore · облікові записи та доступ", burgundy)
    g.card(LEFT, 128, 440, "core_accounts", [
        ("PK", "username : text"),
        ("—", "permissions : text[]"),
        ("—", "is_admin, active : boolean"),
        ("—", "revision : bigint"),
    ], color=burgundy, tint=pink)
    g.card(RIGHT, 128, 324, "core_sessions", [
        ("PK", "token_hash : bytea"),
        ("FK", "username : text"),
    ], color=burgundy, tint=pink)
    g.card(RIGHT, 398, 649, "core_initial_decisions", [
        ("PK", "(username, permission)"),
        ("FK", "username : text"),
        ("—", "decision : text"),
    ], color=burgundy, tint=pink)
    g.card(LEFT, 714, 972, "core_access_groups", [
        ("PK", "id : uuid"),
        ("UQ¹", "lower(name)"),
        ("—", "permissions : text[]"),
    ], color=burgundy, tint=pink)
    g.card(RIGHT, 714, 972, "core_group_members", [
        ("PK", "(username, group_id)"),
        ("FK", "username : text"),
        ("FK", "group_id : uuid"),
    ], color=burgundy, tint=pink)
    g.relation([(LEFT[1], 231), (868, 231), (868, 277), (RIGHT[0], 277)], "1")
    g.relation([(LEFT[1], 330), (862, 330), (862, 548), (RIGHT[0], 548)], "1")
    g.relation([(LEFT[1], 410), (799, 410), (799, 863), (RIGHT[0], 863)], "1")
    g.relation([(LEFT[1], 914), (RIGHT[0], 914)], "1")

    g.section(1035, "Інсталяції модулів", burgundy)
    g.card(LEFT, 1128, 1384, "ac_installations", [
        ("PK", "module_id : text"),
        ("UQ", "install_key : uuid"),
        ("—", "enabled, preparing : boolean"),
    ], color=burgundy, tint=pink)
    g.card(RIGHT, 1128, 1384, "ac_upgrades", [
        ("PK/FK", "install_key : uuid"),
        ("UQ", "stage_key : uuid"),
        ("—", "previous_folder : uuid"),
    ], color=burgundy, tint=pink)
    g.relation([(LEFT[1], 1277), (864, 1277), (864, 1229), (RIGHT[0], 1229)], "1", "0..1")

    g.section(1453, "Налаштування та представлення", burgundy)
    g.card(LEFT, 1545, 1752, "core_settings", [
        ("PK", "name : text"),
        ("—", "value : jsonb"),
    ], color=burgundy, tint=pink)
    g.card(RIGHT, 1545, 1752, "core_grants", [
        ("VIEW", "username, permission"),
        ("SQL", "UNION ALL двох вибірок"),
    ], color=burgundy, tint=pink)
    g.note(1797, "Джерела core_grants: core_accounts, core_group_members і core_access_groups.")
    g.note(1851, "PK — первинний ключ; FK — зовнішній ключ; UQ — унікальність; ¹ — індекс за виразом.")
    g.note(1905, "Лінія — фізичний FK. Числа біля кінців означають допустиму кількість пов’язаних рядків.")
    g.save("er-core.png")


def modules():
    g = Sheet(2290)
    groups = {
        "tasks": ("#315a70", "#eaf2f6"),
        "printers": ("#22675e", "#eaf3ef"),
        "inbox": ("#71522a", "#f7f0e5"),
        "notes": ("#644a70", "#f4eef7"),
    }

    def card(group, span, y, bottom, title, fields):
        color, tint = groups[group]
        g.card(span, y, bottom, title, fields, color=color, tint=tint)

    g.section(32, "БД Task Manager", groups["tasks"][0])
    card("tasks", LEFT, 119, 322, "tickets", [
        ("PK", "id : bigint"),
        ("—", "object_refs : jsonb"),
    ])
    card("tasks", RIGHT, 119, 322, "ticket_history", [
        ("PK", "id : bigint"),
        ("FK", "ticket_id : bigint"),
    ])
    g.relation([(LEFT[1], 220), (863, 220), (863, 268), (RIGHT[0], 268)], "1")
    card("tasks", LEFT, 348, 550, "assignment_policy", [
        ("PK", "singleton : boolean"),
        ("CHECK", "singleton = true"),
    ])
    card("tasks", RIGHT, 348, 550, "ac_event_outbox", [
        ("PK", "id : uuid"),
        ("—", "object_id : text"),
    ])

    g.section(607, "БД Printer Monitoring", groups["printers"][0])
    card("printers", LEFT, 689, 897, "printers", [
        ("PK", "id : text"),
        ("—", "last_success : jsonb"),
    ])
    card("printers", RIGHT, 689, 897, "state_history", [
        ("PK", "event_id : bigint"),
        ("FK", "printer_id : text"),
    ])
    g.relation([(LEFT[1], 790), (863, 790), (863, 838), (RIGHT[0], 838)], "1")
    card("printers", (LEFT[0], RIGHT[1]), 925, 1126, "ac_event_outbox", [
        ("PK", "id : uuid"),
        ("—", "object_id : text; occurred_at, next_attempt : timestamptz"),
    ])

    g.section(1183, "БД Notifications", groups["inbox"][0])
    card("inbox", LEFT, 1264, 1675, "inbox_messages", [
        ("PK", "id : uuid"),
        ("UQ", "(recipient, installation,"),
        ("", "event_id)"),
        ("UQ", "(recipient, seq)"),
        ("—", "object_id : text"),
        ("—", "read_at : timestamptz"),
    ])
    card("inbox", RIGHT, 1264, 1461, "inbox_settings", [
        ("PK", "username : text"),
        ("—", "windows_mode : text"),
    ])
    card("inbox", RIGHT, 1480, 1675, "inbox_categories", [
        ("PK", "(username, source, kind)"),
        ("—", "enabled : boolean"),
    ])

    g.section(1735, "БД Notes", groups["notes"][0])
    card("notes", (LEFT[0], RIGHT[1]), 1813, 2013, "notes", [
        ("PK", "id : bigint"),
        ("—", "body : text; created_at : timestamptz"),
    ])
    g.note(2077, "Лінія — фізичний FK. Для кожного рядка історії існує рівно один батьківський запис.")
    g.note(2131, "Кожний модуль має окрему БД; однойменні ac_event_outbox належать різним інсталяціям.")
    g.note(2185, "PK — первинний ключ; FK — зовнішній ключ; UQ — унікальність набору полів.")
    g.save("er-modules.png")


if __name__ == "__main__":
    core()
    modules()
