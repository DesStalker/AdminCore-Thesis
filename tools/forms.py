"""Use the original blank PDF as a page background; values remain editable Word text."""
import json
from pathlib import Path
import re
from PIL import ImageDraw, ImageFont
import pypdfium2 as pdfium
from lxml import etree
from docx.shared import Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH

WP='http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'
V='urn:schemas-microsoft-com:vml'
O='urn:schemas-microsoft-com:office:office'

def front_pages(doc,root,tmp):
    cfg=json.loads((root/'manuscript/front-fields.json').read_text('utf-8'))
    pdf=pdfium.PdfDocument(root/cfg['basis'])
    for i,(pg,key) in enumerate(((2,'title'),(0,'assignment'),(1,'calendar'))):
        p=doc.add_paragraph(style='Form Anchor')
        p.paragraph_format.page_break_before=i!=0
        im=pdf[pg].render(scale=2.2).to_pil().convert('RGB')
        d=ImageDraw.Draw(im)
        def white(x1,y1,x2,y2): d.rectangle(tuple(round(q*2.2) for q in (x1,y1,x2,y2)),fill='white')
        # The heading and page number of the enclosing regulation are not part of the form.
        white(0,0,595,99 if key!='calendar' else 57)
        if key=='title':
            white(247,741,360,774)
            white(71,286,551,357)
        if key=='calendar':
            for y in (233,254,275):white(103,y-1,410,y+13)
        if key=='assignment':
            white(350,363,548,378)
            white(270,552,404,570);white(452,552,523,570)
        bg=tmp/(key+'.png')
        im.save(bg)
        inline=p.add_run().add_picture(str(bg),width=Pt(595.28),height=Pt(841.89))._inline
        a=etree.Element('{'+WP+'}anchor',nsmap=inline.nsmap)
        for k,v in {'distT':'0','distB':'0','distL':'0','distR':'0','simplePos':'0','relativeHeight':'0','behindDoc':'1','locked':'0','layoutInCell':'1','allowOverlap':'1'}.items():a.set(k,v)
        sp=etree.SubElement(a,'{'+WP+'}simplePos');sp.set('x','0');sp.set('y','0')
        for dim in ('H','V'):
            pos=etree.SubElement(a,'{'+WP+'}position'+dim);pos.set('relativeFrom','page')
            etree.SubElement(pos,'{'+WP+'}posOffset').text='0'
        for el in list(inline):
            if el.tag==qn('wp:docPr'): etree.SubElement(a,'{'+WP+'}wrapNone')
            a.append(el)
        inline.getparent().replace(inline,a)
        for n,(x,y,w,h,size,txt) in enumerate(cfg[key]):
            if key=='title' and n in (0,1,2,3,13):
                import os
                fontfile=Path(os.getenv('WINDIR','/'))/'Fonts/times.ttf'
                if not fontfile.exists():fontfile=Path('/usr/share/fonts/truetype/liberation2/LiberationSerif-Regular.ttf')
                font=ImageFont.truetype(str(fontfile),int(4*size))
                x=310-font.getlength(txt)/8
                if n in (2,3):y+=13
            run=p.add_run()
            pict=OxmlElement('w:pict');run._r.append(pict)
            shape=etree.SubElement(pict,'{'+V+'}rect',nsmap={'v':V,'o':O})
            shape.set('id',f'{key}_{n}');shape.set('stroked','f');shape.set('filled','f')
            shape.set('style',f'position:absolute;margin-left:{x}pt;margin-top:{y}pt;width:{w}pt;height:{h}pt;z-index:5;mso-position-horizontal-relative:page;mso-position-vertical-relative:page;mso-wrap-style:none')
            tb=etree.SubElement(shape,'{'+V+'}textbox');tb.set('inset','0,0,0,0')
            layer=OxmlElement('w:txbxContent');tb.append(layer)
            from docx.text.paragraph import Paragraph
            pe=OxmlElement('w:p');layer.append(pe);paragraph=Paragraph(pe,p._parent)
            pf=paragraph.paragraph_format
            pf.first_line_indent=Pt(0);pf.space_before=Pt(0);pf.space_after=Pt(0);pf.line_spacing=1
            paragraph.alignment=WD_ALIGN_PARAGRAPH.LEFT
            r=paragraph.add_run(txt);r.font.name='Times New Roman';r.font.size=Pt(size)
