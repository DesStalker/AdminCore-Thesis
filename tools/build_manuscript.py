"""Build the editable manuscript from the versioned academic sources."""
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.shared import Mm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from forms import front_pages, style_abstracts

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'manuscript'
FIGURES={
 'process':('1.1','Інформація, яку формують учасники процесу технічного обслуговування'),
 'architecture':('2.1','Компоненти AdminCore та розподіл даних між ними'),
 'lifecycle':('2.2','Основні переходи під час установлення та зміни стану пакета'),
 'er':('2.3','Фізичні зв’язки між батьківськими та залежними записами'),
 'events':('2.4','Транзакції джерела і приймача бізнес-події'),
 'access':('2.5','Умови допуску до захищеного об’єкта'),
 'sequence':('3.1','Створення заявки щодо принтера та сповіщення іншого відповідального'),
 'web':('3.2','Захищене завантаження Desktop у Web Client v2.1.1 на ізольованому стенді'),
 'desktop':('3.3','Робочий простір нативного Desktop 2.1.0 після інсталяції у Windows QA'),
 'printer-ui':('3.4','Фрагмент картки віртуального пристрою із заминанням паперу, RC.1'),
 'task-ui':('3.5','Фрагмент чернетки заявки зі згадуваннями приміщення та принтера, RC.3.1'),
 'testing':('3.6','Способи спостереження за поведінкою системи під час випробувань'),
 'er-core':('Б.1','Сутності Core DB, подання дозволів та фізичні ключі'),
 'er-modules':('Б.2','Сутності та фізичні ключі чотирьох модульних баз'),
}

def elem(tag, **attrs):
    e=OxmlElement(tag)
    for k,v in attrs.items():e.set(qn(k),str(v))
    return e

def setfont(style,size,bold=False):
    style.font.name='Times New Roman';style.font.size=Pt(size);style.font.bold=bold
    style.font.color.rgb=RGBColor.from_string('000000')
    rp=style.element.get_or_add_rPr()
    rf=rp.find(qn('w:rFonts'))
    if rf is None:rf=elem('w:rFonts');rp.append(rf)
    for k in ['asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme']:
        rf.attrib.pop(qn('w:'+k),None)
    for k in ['ascii','hAnsi','eastAsia','cs']:rf.set(qn('w:'+k),'Times New Roman')
    rp.append(elem('w:lang',**{'w:val':'uk-UA'}))

def new_style(d,name,size=14,bold=False,first=0,spacing=1.5,after=0,before=0,align=WD_ALIGN_PARAGRAPH.LEFT):
    st=d.styles.add_style(name,WD_STYLE_TYPE.PARAGRAPH);st.base_style=d.styles['Normal']
    setfont(st,size,bold);pf=st.paragraph_format
    pf.first_line_indent=Mm(first);pf.line_spacing=spacing;pf.space_after=Pt(after);pf.space_before=Pt(before);pf.alignment=align
    return st

def field(p,code,cached):
    r=p.add_run()
    r._r.append(elem('w:fldChar',**{'w:fldCharType':'begin'}))
    inst=elem('w:instrText');inst.set(qn('xml:space'),'preserve');inst.text=' '+code+' ';r._r.append(inst)
    r._r.append(elem('w:fldChar',**{'w:fldCharType':'separate'}))
    p.add_run(str(cached))
    p.add_run()._r.append(elem('w:fldChar',**{'w:fldCharType':'end'}))

def link(p,title,url,point_size=None):
    rid=p.part.relate_to(url,RT.HYPERLINK,is_external=True)
    h=elem('w:hyperlink',**{'r:id':rid});r=elem('w:r');pr=elem('w:rPr')
    pr.append(elem('w:color',**{'w:val':'203E5A'}));pr.append(elem('w:u',**{'w:val':'single'}));r.append(pr)
    if point_size:
        pr.append(elem('w:sz', **{'w:val':int(point_size*2)}))
    for i,line in enumerate(title.split('\n')):
        if i:r.append(elem('w:br'))
        t=elem('w:t');t.text=line;r.append(t)
    h.append(r);p._p.append(h)

def bibliography_url(p, url):
    # Put long addresses on their own line, wrapping only after a visible slash.
    # All fragments belong to one unmodified hyperlink target.
    from PIL import ImageFont
    import os
    candidates = [Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts/times.ttf',
                  Path('/usr/share/fonts/truetype/msttcorefonts/Times_New_Roman.ttf'),
                  Path('/usr/share/fonts/truetype/liberation2/LiberationSerif-Regular.ttf')]
    font_path=next((v for v in candidates if v.exists()),None)
    size=13
    width=164/25.4*72-8
    def measure(s):
        return (ImageFont.truetype(str(font_path),size*4).getlength(s)/4
                if font_path else len(s)*size*.52)
    parts=re.findall(r'[^/]+/+|/+|[^/]+$',url)
    while size>10 and any(measure(v)>width for v in parts):
        size-=1
    lines=['']
    for part in parts:
        if lines[-1] and measure(lines[-1]+part)>width:
            lines.append('')
        lines[-1]+=part
    p.add_run().add_break()
    link(p,'\n'.join(lines),url,size)

def inlines(p,s):
    pattern=re.compile(r'\[([^\]]+)\]\((https?://[^)]+)\)|\*\*([^*]+)\*\*|`([^`]+)`|(https?://[^\s)]+)|\{\{RED:(.+?)\}\}')
    pos=0
    for m in pattern.finditer(s):
        if m.start()>pos:p.add_run(s[pos:m.start()])
        label,url,strong,code,naked,placeholder=m.groups()
        if url:link(p,label,url)
        elif strong:p.add_run(strong).bold=True
        elif code:p.add_run(code)
        elif placeholder:p.add_run(placeholder).font.color.rgb=RGBColor.from_string('B00020')
        elif naked:
            clean=naked.rstrip('.,;')
            if p.style.name=='Source Entry':
                bibliography_url(p,clean)
            else:
                link(p,clean,clean)
            p.add_run(naked[len(clean):])
        pos=m.end()
    if pos<len(s):p.add_run(s[pos:])

def initialize(d):
    n=d.styles['Normal'];setfont(n,14);p=n.paragraph_format
    p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY;p.first_line_indent=Mm(12.5)
    p.line_spacing=1.5;p.space_before=Pt(0);p.space_after=Pt(0);p.widow_control=True
    for level in (1,2):
        st=d.styles['Heading '+str(level)];setfont(st,14,True);p=st.paragraph_format
        p.first_line_indent=Mm(0);p.line_spacing=1.35;p.space_before=Pt(13 if level==2 else 0)
        p.space_after=Pt(8);p.keep_together=True;p.keep_with_next=True;p.page_break_before=(level==1)
        p.alignment=WD_ALIGN_PARAGRAPH.CENTER if level==1 else WD_ALIGN_PARAGRAPH.LEFT
    for name,sz,bold,sp in [('Source Entry',14,False,1.5),('Thesis Table',12,False,1.06),('Table Legend',13,False,1.2),('Figure Legend',13,False,1.2),('Illustration',10,False,1),('Thesis Formula',14,False,1.5),('Listing Line',9.5,False,1.1),('Inner Label',14,True,1.3),('Front Title',14,True,1.5)]:
        st=new_style(d,name,sz,bold,spacing=sp)
        if name in ('Table Legend','Illustration','Inner Label'):st.paragraph_format.keep_with_next=True
        if name in ('Figure Legend','Illustration','Front Title'):st.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
    for name,before,after in [('Illustration',12,0),('Figure Legend',6,12),('Table Legend',12,0),('Thesis Formula',12,12),('Inner Label',4,0)]:
        pf=d.styles[name].paragraph_format
        pf.space_before=Pt(before);pf.space_after=Pt(after);pf.keep_together=True
    d.styles['Figure Legend'].font.italic=True
    after_table=d.styles.add_style('Body After Table',WD_STYLE_TYPE.PARAGRAPH)
    after_table.base_style=n
    after_table.paragraph_format.space_before=Pt(12)
    d.styles['Source Entry'].paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT
    d.styles['Source Entry'].paragraph_format.space_after=Pt(0)
    d.styles['Source Entry'].paragraph_format.line_spacing=1.35
    d.styles['Source Entry'].paragraph_format.keep_together=True
    for name in ['TOC 1','TOC 2']:
        s=d.styles[name] if name in d.styles else new_style(d,name,12)
        setfont(s,12,name=='TOC 1');p=s.paragraph_format;p.line_spacing=1.05;p.first_line_indent=Pt(0);p.space_after=Pt(2);p.space_before=Pt(0)
        p.left_indent=Mm(5 if name=='TOC 2' else 0);p.alignment=WD_ALIGN_PARAGRAPH.LEFT
    section=d.sections[0]
    section.page_height=Mm(297);section.page_width=Mm(210)
    section.top_margin=section.bottom_margin=Mm(15);section.left_margin=Mm(25);section.right_margin=Mm(15)
    section.footer_distance=Mm(8);section.header_distance=Mm(8)
    d.core_properties.title='Модульна комп’ютерна система автоматизації адміністративно-технічних процесів'
    d.core_properties.author='Іван Петровець';d.core_properties.subject='Чернетка магістерської кваліфікаційної роботи'
    d.core_properties.comments=''
    d.settings.element.append(elem('w:updateFields',**{'w:val':'true'}))

def grid(d,rows):
    count=len(rows[0]);t=d.add_table(rows=0,cols=count);t.autofit=False
    from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
    t.alignment=WD_TABLE_ALIGNMENT.CENTER
    if any('Відношення' in s or 'первинний ключ' in s.lower() for s in rows[0]) and count==3:weights=[.31,.30,.39]
    elif count==4 and 'База' in rows[0][0]: weights=[.22,.12,.17,.49]
    elif count==4 and any('Представ' in a or 'Таблиц' in a for a in rows[0]):weights=[.20,.13,.17,.50]
    elif count==4: weights=[.21,.26,.26,.27]
    elif count==3: weights=[.24,.36,.40]
    else: weights=[1/count]*count
    for c,w in zip(t.columns,weights):c.width=Mm(164*w)
    pr=t._tbl.tblPr;b=elem('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        b.append(elem('w:'+edge,**{'w:val':'single','w:sz':5,'w:color':'888888'}))
    pr.append(b)
    for i,row in enumerate(rows):
        if len(row)!=count:raise ValueError('Inconsistent table row: '+repr(row))
        cells=t.add_row().cells;trpr=cells[0]._tc.getparent().get_or_add_trPr();trpr.append(elem('w:cantSplit'))
        if not i:trpr.append(elem('w:tblHeader',**{'w:val':'true'}))
        for cell,txt,w in zip(cells,row,weights):
            cell.width=Mm(164*w);cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p=cell.paragraphs[0];p.style='Thesis Table'
            p.paragraph_format.space_before=Pt(2);p.paragraph_format.space_after=Pt(3)
            if not i: cell._tc.get_or_add_tcPr().append(elem('w:shd',**{'w:fill':'EDF0F2'}))
            inlines(p,txt)
            if not i:
                p.paragraph_format.keep_with_next=True
                for r in p.runs:r.bold=True

def space_after_tables(d):
    from docx.text.paragraph import Paragraph
    for table in d.tables:
        # Leave the editable university forms' paragraph spacing intact.
        if table.cell(0,0).paragraphs[0].style.name!='Thesis Table':
            continue
        following=table._tbl.getnext()
        if following is None or following.tag!=qn('w:p'):
            continue
        p=Paragraph(following,d)
        if p.style.name=='Normal':
            p.style='Body After Table'
        elif p.style.name!='Table Legend':
            p.paragraph_format.space_before=Pt(12)

def illustration(d,key):
    num,title=FIGURES[key];p=d.add_paragraph(style='Illustration')
    fp=SRC/'figures'/(key+'.png')
    from PIL import Image
    with Image.open(fp) as im:w,h=im.size
    width=min(164,194*w/h)
    pic=p.add_run().add_picture(str(fp),width=Mm(width))
    pic._inline.docPr.set('descr',title)
    p=d.add_paragraph(style='Figure Legend');p.add_run('Рисунок '+num.split('.')[0]+'.')
    field(p,'SEQ Fig'+{'Б':'B'}.get(num[0],num[0])+(' \\r 1' if num.endswith('.1') else ''),num.split('.')[1]);p.add_run(' – '+title)

def formula(d):
    p=d.add_paragraph(style='Thesis Formula')
    p.paragraph_format.first_line_indent=Mm(0);p.alignment=WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.tab_stops.add_tab_stop(Mm(81),WD_TAB_ALIGNMENT.CENTER)
    p.paragraph_format.tab_stops.add_tab_stop(Mm(164),WD_TAB_ALIGNMENT.RIGHT)
    p.add_run('\t');m=elem('m:oMath')
    def mr(t):
        a=elem('m:r');b=elem('m:t');b.text=t;a.append(b);return a
    m.append(mr('G(u) = D(u) ∪ '));q=elem('m:limLow');e=elem('m:e');e.append(mr('⋃'));q.append(e);lim=elem('m:lim');lim.append(mr('g ∈ M(u)'));q.append(lim);m.append(q);m.append(mr(' P(g)'));p._p.append(m);p.add_run('\t(2.1)')

def document_counts(d,english):
    chapters=[path for path in SRC.glob('*.md') if path.name not in ('bibliography.md','front.md')]
    body='\n'.join(p.read_text('utf-8-sig') for p in chapters)
    figures=len(re.findall(r'^\{\{fig:[\w-]+\}\}',body,re.M))
    tables=len(re.findall(r'^Таблиця [\dА-Я]+\.\d+\s+[–—-]\s+',body,re.M))
    sources=len(re.findall(r'^\d+\. ',(SRC/'bibliography.md').read_text('utf-8-sig'),re.M))
    appendices=len(re.findall(r'^## ДОДАТОК ',body,re.M))
    p=d.add_paragraph()
    p.add_run('Extent: ' if english else 'Обсяг роботи: ')
    field(p,'NUMPAGES',1)
    if english:
        p.add_run(f' pages, {figures} figures, {tables} tables, {sources} references and {appendices} appendices.')
    else:
        p.add_run(f' с. Рисунків — {figures}, таблиць — {tables}, джерел — {sources}, додатків — {appendices}.')

def content(d,name):
    lines=(SRC/name).read_text('utf-8-sig').splitlines();i=0
    while i<len(lines):
        s=lines[i].strip();i+=1
        if not s:continue
        if s in ('{{STATS_EN}}','{{STATS_UA}}'):
            document_counts(d,s.endswith('EN}}'));continue
        if s.startswith('## '):
            d.add_heading(s[3:],level=1);continue
        if s.startswith('### '):
            d.add_heading(s[4:],level=2);continue
        if s.startswith('#### '):
            d.add_paragraph(s[5:],style='Inner Label');continue
        if s.startswith('|'):
            pending=[s]
            while i<len(lines) and lines[i].strip().startswith('|'):pending.append(lines[i].strip());i+=1
            rows=[re.split(r'\s*\|\s*',q.strip('|').strip()) for q in pending if not re.fullmatch(r'[ |:\-]+',q)]
            grid(d,rows);continue
        f=re.fullmatch(r'\{\{fig:([\w-]+)\}\}',s)
        if f:illustration(d,f[1]);continue
        if s=='{{formula:grants}}':formula(d);continue
        f=re.fullmatch(r'\{\{listing:(\w+)\}\}',s)
        if f:
            code=(SRC/'listings'/(f[1]+'.txt')).read_text('utf-8').rstrip()
            for j,row in enumerate(code.splitlines()):
                p=d.add_paragraph(style='Listing Line');r=p.add_run(row);r.font.name='Consolas'
                p.paragraph_format.keep_with_next=j<len(code.splitlines())-1
            continue
        tb=re.match(r'^Таблиця ([0-9А-Я]+)\.(\d+)\s*[–—-]\s*(.+)',s)
        if tb:
            n,seq,caption=tb.groups();p=d.add_paragraph(style='Table Legend')
            p.add_run('Таблиця '+n+'.')
            field(p,'SEQ Table'+{'Б':'B','В':'C'}.get(n,n)+(' \\r 1' if seq=='1' else ''),seq);p.add_run(' – '+caption);continue
        if s.startswith('```'):
            while i<len(lines) and not lines[i].strip().startswith('```'):
                d.add_paragraph(lines[i],style='Listing Line');i+=1
            i+=1;continue
        p=d.add_paragraph(style='Source Entry' if name=='bibliography.md' else 'Normal')
        if s.startswith('**') and s.endswith('**') and s.count('**')==2:p.style='Inner Label'
        if s.startswith('**Лістинг '):p.paragraph_format.keep_with_next=True
        inlines(p,s)

def main():
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,default=ROOT/'handoff/2026-12-02/AdminCore-Thesis-Draft-v3.docx');parser.add_argument('--sample',action='store_true')
    args=parser.parse_args();d=Document();initialize(d)
    with TemporaryDirectory() as tmp:
        front_pages(d,ROOT,Path(tmp))
        sec=d.add_section(WD_SECTION.NEW_PAGE);sec.left_margin=Mm(30);sec.top_margin=sec.bottom_margin=Mm(20);sec.right_margin=Mm(15);sec.footer_distance=Mm(9)
        sec.footer.is_linked_to_previous=False
        foot=sec.footer.paragraphs[0];foot.paragraph_format.first_line_indent=Mm(0);foot.alignment=WD_ALIGN_PARAGRAPH.CENTER;field(foot,'PAGE',4)
        content(d,'front.md')
        style_abstracts(d)
        p=d.add_paragraph('ЗМІСТ',style='Front Title');p.paragraph_format.page_break_before=True
        p=d.add_paragraph();p.paragraph_format.first_line_indent=Pt(0);field(p,'TOC \\o "1-2" \\h \\z \\u','Зміст оновлюється за заголовками документа.')
        for f in (('00-introduction.md',) if args.sample else ('00-introduction.md','01-analysis.md','02-design.md','03-implementation.md','04-conclusions.md','bibliography.md','app-a.md','app-b.md','app-c.md')):
            content(d,f)
        space_after_tables(d)
        args.out.parent.mkdir(parents=True,exist_ok=True);d.save(args.out)
if __name__=='__main__':main()
