"""Render the thesis diagrams. Canvas coordinates are in logical pixels."""
import math
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'manuscript/figures'
INK, ACCENT, LINE = '#172532', '#703449', '#648092'
PALE, GREY, PAPER = '#f8f2f4', '#f0f4f6', '#ffffff'
S = 2
FONTDIR = Path(os.getenv('WINDIR', '/'))/'Fonts'

def font(size, bold=False):
    for name in (FONTDIR/('arialbd.ttf' if bold else 'arial.ttf'),
                 Path('/usr/share/fonts/truetype/dejavu')/('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')):
        if name.exists(): return ImageFont.truetype(str(name),round(size*S))
    raise RuntimeError('Install Arial or DejaVu Sans for diagram labels.')

class Diagram:
    def __init__(self,height,width=1000):
        self.im=Image.new('RGB',(width*S,height*S),PAPER)
        self.d=ImageDraw.Draw(self.im)
    def label(self,x,y,s,size=23,bold=False,col=INK,align='mm'):
        self.d.multiline_text((x*S,y*S),s,font=font(size,bold),anchor=align,fill=col,align='center',spacing=4*S)
    def box(self,x,y,w,h,title,detail=None,accent=False):
        self.d.rounded_rectangle((x*S,y*S,(x+w)*S,(y+h)*S),radius=9*S,
             fill=PALE if accent else GREY,outline=ACCENT if accent else LINE,width=2*S)
        self.label(x+w/2,y+h*(0.34 if detail else 0.5),title,23,True)
        if detail:self.label(x+w/2,y+h*0.70,detail,19)
    def arrow(self,pts):
        coords=[(round(x*S),round(y*S)) for x,y in pts]
        self.d.line(coords,fill=LINE,width=3*S)
        x,y=pts[-1]; b=math.atan2(y-pts[-2][1],x-pts[-2][0])
        self.d.polygon([(x*S,y*S)]+[((x-12*math.cos(b+a))*S,(y-12*math.sin(b+a))*S) for a in (-0.48,0.48)],fill=LINE)
    def line(self,x1,y1,x2,y2):
        self.d.line((x1*S,y1*S,x2*S,y2*S),fill=LINE,width=2*S)
    def save(self,name): self.im.save(OUT/(name+'.png'),optimize=True)

def stations(name,rows,serial=True):
    c=Diagram(len(rows)*104+12)
    for i,(left,right) in enumerate(rows):
        y=12+104*i
        c.box(18,y,310,72,left,accent=i==0)
        c.arrow([(330,y+36),(378,y+36)])
        c.box(383,y,600,72,right)
        if serial and i+1<len(rows): c.arrow([(173,y+73),(173,y+100)])
    c.save(name)

def render_sequence():
    c = Diagram(633)
    xs = (125, 442, 828)
    for x, title, detail in zip(xs, ('Оболонка', 'Task Manager', 'Kernel / Broker'),
                                ('Web або Desktop', 'модуль заявок', 'постачальник Printers')):
        c.box(x-105, 10, 210, 66, title, detail, accent=x==442)
        c.line(x, 77, x, 383)

    def message(source, target, y, text):
        middle = (source + target) / 2
        bounds = c.d.textbbox((middle*S, (y-15)*S), text, font=font(21), anchor='mm')
        c.d.rectangle((bounds[0]-5*S, bounds[1]-S, bounds[2]+5*S, bounds[3]+S), fill=PAPER)
        c.label(middle, y-15, text, 21)
        c.arrow([(source, y), (target, y)])

    message(xs[0], xs[1], 120, 'Відкрити форму з ключем')
    message(xs[1], xs[2], 169, 'Уточнити об’єкт і доступ')
    message(xs[1], xs[0], 220, 'Заповнена чернетка')
    message(xs[0], xs[1], 272, 'Підтвердити створення')
    message(xs[1], xs[2], 323, 'Повторно перевірити посилання')
    message(xs[2], xs[1], 372, 'Поточні дані об’єкта')
    c.box(123, 392, 750, 74, 'Одна транзакція в БД Task Manager',
          'Заявка + історія + подія в Outbox → COMMIT', True)
    c.arrow([(442, 373), (442, 390)])
    c.arrow([(500, 467), (500, 494)])
    c.box(123, 496, 750, 68, 'Окремий цикл доставки Kernel',
          'Відбір адресатів → перевірка прав → запис у Notifications')
    c.label(500, 601, 'Одержувач переглядає власну скриньку в окремому сеансі.', 22)
    c.save('sequence')


def crop_evidence():
    # Pixel coordinates refer to the full-size, unmodified acceptance screenshots.
    crops = {'printer-ui': (634, 210, 1414, 951), 'task-ui': (247, 79, 977, 437)}
    for name, bounds in crops.items():
        with Image.open(OUT / 'originals' / (name + '.png')) as image:
            image.crop(bounds).save(OUT / (name + '.png'), optimize=True)


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    stations('process',[('Спостереження','Пристрій, час і технічний стан'),('Звернення','Працівник описує проблему й підтверджує заявку'),('Опрацювання','Виконавець змінює стан, залишає коментар'),('Зворотний зв’язок','Учасник бачить результат у дозволеному каналі')])
    c=Diagram(438)
    for x,t,s in [(15,'Браузер','Web Components'),(347,'Desktop','Windows · Avalonia'),(679,'Collector','IPP/IPPS або симуляція')]:
        c.box(x,10,306,74,t,s); c.arrow([(x+153,84),(x+153,111)])
    c.box(15,114,970,65,'HTTPS / REST через Caddy','Маршрути застосунку та Web Host',True)
    c.arrow([(500,180),(500,208)])
    c.box(15,211,970,79,'ASP.NET Core · єдиний серверний процес','Сеанси й дозволи   •   ModuleKernel / Broker   •   доставка подій')
    for x,t,s in [(15,'Core','облік і реєстр'),(213,'Tasks','заявки'),(411,'Printers','пристрої'),(609,'Notifications','скриньки'),(807,'Notes','нотатки')]:
        c.arrow([(x+89,291),(x+89,326)])
        c.box(x,329,178,74,t,s,accent=t=='Core')
    c.label(500,424,'PostgreSQL · окремі бази даних та ролі',21)
    c.save('architecture')
    c=Diagram(402)
    for x,t,s in [(24,'Перевірка','пакет і маніфест'),(360,'Підготовка','намір, каталог, Backend'),(696,'Ініціалізація','роль, БД, схема')]:
        c.box(x,18,280,80,t,s,accent=x==24)
    c.arrow([(304,58),(355,58)]);c.arrow([(640,58),(690,58)])
    c.arrow([(835,99),(835,135)])
    c.box(130,138,740,63,'Публікація','Готова інсталяція, preparing=false',True)
    c.line(500,201,500,230);c.line(164,230,836,230)
    for x,t,s in [(24,'Зміна стану','увімкнути / вимкнути'),(360,'Оновлення','міграція на копії'),(696,'Видалення','після підтвердження')]:
        c.arrow([(x+140,230),(x+140,274)])
        c.box(x,278,280,82,t,s)
    c.label(500,390,'Після збою ядро звіряє журнал операції з фактичним станом інсталяції.',19)
    c.save('lifecycle')
    c=Diagram(527)
    for x,w,t in [(12,485,'Core DB'),(514,474,'Tasks DB')]:
        c.box(x,8,w,54,t,accent=True)
    c.label(250,89,'Батьківський запис → залежний запис',18)
    for i,t in enumerate(['accounts → sessions','accounts → group_members','access_groups → group_members','accounts → initial_decisions','ac_installations → ac_upgrades']):
        c.label(254,129+i*43,t,23)
    c.label(252,344,'У назвах перших чотирьох пар',18)
    c.label(252,371,'опущено префікс core_.',18)
    c.label(751,110,'tickets → ticket_history',24)
    c.label(751,150,'Ключ: ticket_id → tickets.id',19)
    c.box(514,197,474,54,'Printers DB',accent=True)
    c.label(751,293,'printers → state_history',24)
    c.label(751,332,'Ключ: printer_id → printers.id',19)
    c.line(20,402,980,402)
    c.label(500,434,'Notes DB та Notifications DB не оголошують зовнішніх ключів.',21)
    c.label(500,478,'Ідентифікатори між базами перевіряються прикладним кодом.',21,True)
    c.save('er')
    c=Diagram(372)
    c.box(22,12,956,82,'Транзакція джерела','Запис заявки / зміни стану та вставлення події в локальний Outbox',True)
    c.arrow([(500,95),(500,122)])
    c.box(22,125,956,78,'Обробник подій Kernel','Читання події, перевірка джерела, адресатів та доступу до об’єкта')
    c.arrow([(500,204),(500,233)])
    c.box(22,237,956,77,'Транзакція Notifications','Ідемпотентний запис за інсталяцією, подією та одержувачем',True)
    c.label(500,348,'Після успіху приймача Kernel вилучає рядок із Outbox джерела. Можливий повтор.',18)
    c.save('events')
    stations('access',[('Сеанс','Чинність токена, активність облікового запису'),('Платформа','Системне обмеження та сумісність API'),('Модуль і дія','Активна інсталяція та потрібні дозволи'),('Об’єкт','Власник модуля перевіряє конкретний запис')])
    render_sequence()
    crop_evidence()
    stations('testing',[('API / PostgreSQL','Сценарій, транзакція, стан БД і код відповіді'),('Playwright Headless','Дія у Web та спостереження за станом клієнта'),('Windows QA','Сеанс у Hyper-V, нативний UI, журнал і знімок'),('IPP / симулятор','Керована відповідь протоколу або сценарій стану')],serial=False)

if __name__=='__main__': main()
