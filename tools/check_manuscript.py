"""Validate the updated Word manuscript and its matching PDF after export."""
from collections import defaultdict
from pathlib import Path
import re
from zipfile import ZipFile
from lxml import etree
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
STEM = ROOT/'handoff/2026-12-02/AdminCore-Thesis-Draft-v2'
W = {'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
     'm':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
NS = '{'+W['w']+'}'
REL = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
PROHIBITED = ('\u200b','\u00ad','{{','}}','\ufffd')
CAPTION = re.compile(r'^(Рисунок|Таблиця) ([\dАБВГ]+)\.(\d+) [–—-] ')
def check():
    with ZipFile(STEM.with_suffix('.docx')) as z:
        assert z.testzip() is None
        xml = etree.fromstring(z.read('word/document.xml'))
        rels = {r.get('Id'):r.get('Target') for r in etree.fromstring(z.read('word/_rels/document.xml.rels'))}
    body = xml.find('.//'+NS+'body')
    codes = [s.strip() for s in xml.xpath('//w:instrText/text()',namespaces=W)]
    assert sum(s.startswith('TOC ') for s in codes)==1 and sum('PAGEREF' in s for s in codes)>25
    assert sum(s=='NUMPAGES' for s in codes)==2
    assert len(xml.xpath('//m:oMath',namespaces=W))==1
    captions = defaultdict(list)
    paragraphs = []
    forms = True
    tables = 0
    for item in body:
        if item.tag==NS+'tbl':
            if not forms:tables+=1
            continue
        if item.tag!=NS+'p': continue
        s=''.join(item.itertext(NS+'t'))
        paragraphs.append(s)
        if s=='АНОТАЦІЯ': forms=False
        if forms: assert not item.xpath('.//w:drawing | .//w:pict',namespaces=W)
        assert not any(t in s for t in PROHIBITED),(s[:85],)
        cap=CAPTION.match(s)
        if cap:captions[cap[1],cap[2]].append(int(cap[3]))
    assert all(ns==list(range(1,len(ns)+1)) for ns in captions.values()),captions
    figures=sum(len(v) for (typ,ch),v in captions.items() if typ=='Рисунок')
    assert tables==sum(len(v) for (typ,ch),v in captions.items() if typ=='Таблиця')
    biblio=(ROOT/'manuscript/bibliography.md').read_text('utf-8-sig')
    references=[int(x) for x in re.findall(r'^(\d+)\. ',biblio,re.M)]
    assert references==list(range(1,len(references)+1))
    cited=set()
    for path in (ROOT/'manuscript').glob('*.md'):
        if path.name=='bibliography.md':continue
        for s in re.findall(r'\[(\d+(?:\s*[,–—-]\s*\d+)*)(?:,\s*(?:с\.|розд\.|п\.|§)[^\]]*)?\]',path.read_text('utf-8-sig')):
            for part in s.split(','):
                ends=list(map(int,re.split(r'\s*[–—-]\s*',part.strip())))
                cited.update(range(ends[0],ends[-1]+1))
    assert cited==set(references),(set(references)-cited,cited-set(references))
    url_count=0
    for h in xml.xpath('//w:hyperlink[@r:id]',namespaces={**W,'r':REL[1:-1]}):
        url=rels[h.get(REL+'id')]
        assert url.startswith(('https://','http://')) and not any(c.isspace() or c in PROHIBITED for c in url),url
        display=''.join(h.xpath('.//w:t/text()',namespaces=W))
        if display.startswith(('https://','http://')):assert display==url,(display,url)
        url_count+=1
    cases=re.findall(r'^\*\*E(\d\d)\.',(ROOT/'manuscript/app-c.md').read_text('utf-8-sig'),re.M)
    assert list(map(int,cases))==list(range(1,19)),cases
    pdf=PdfReader(STEM.with_suffix('.pdf'))
    starts={}
    annotations=set()
    for i,p in enumerate(pdf.pages,1):
        s=p.extract_text() or ''
        assert len(s.strip())>15 and '\ufffd' not in s and 'Error! Reference' not in s,(i,s[:100])
        s=re.sub(r'^\s*\d+\s+','',s).lstrip()
        m=re.match(r'(ВСТУП|РОЗДІЛ [123]|ВИСНОВКИ\b|СПИСОК ВИКОРИСТАНИХ|ДОДАТОК [АБВГ])',s)
        if m and m[1] not in starts:starts[m[1]]=i
        for ann in p.get('/Annots',[]):
            action=ann.get_object().get('/A')
            if action and '/URI' in action:annotations.add(str(action['/URI']))
    expected_appendices={'ДОДАТОК А','ДОДАТОК Б','ДОДАТОК В'}
    assert {heading for heading in starts if heading.startswith('ДОДАТОК ')}==expected_appendices,starts
    assert len(starts)==6+len(expected_appendices),starts
    assert len(annotations)>=len(references)-2,(len(annotations),len(references))
    summary=[s for s in paragraphs if s.startswith(('Обсяг роботи:','Extent:'))]
    expected=[len(pdf.pages),figures,tables,len(references),len(expected_appendices)]
    assert len(summary)==2 and all(list(map(int,re.findall(r'\d+',s)))==expected for s in summary),summary
    for i in (3,4):
        s=pdf.pages[i].extract_text()
        line=s.split('Обсяг роботи:' if i==3 else 'Extent:')[1].split('Ключові слова' if i==3 else 'Keywords')[0]
        assert list(map(int,re.findall(r'\d+',line)))==expected,line
    print(dict(pages=len(pdf.pages),body=starts['СПИСОК ВИКОРИСТАНИХ']-starts['ВСТУП'],starts=starts,
               figures=figures,tables=tables,references=len(references),appendices=len(expected_appendices),experiments=len(cases),
               hyperlinks=url_count,distinct_pdf_uris=len(annotations),abstracts=summary))
if __name__=='__main__':check()
