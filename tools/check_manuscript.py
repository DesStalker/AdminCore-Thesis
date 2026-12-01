"""Inspect the exported Word fields and rendered PDF; run after export_word.ps1."""
from pathlib import Path
import re
from collections import Counter
from zipfile import ZipFile
from lxml import etree
from pypdf import PdfReader

ROOT=Path(__file__).resolve().parents[1]
NS={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
    'm':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
def check():
    with ZipFile(ROOT/'AdminCore-Thesis-Draft.docx') as z:
        assert z.testzip() is None
        xml=etree.fromstring(z.read('word/document.xml'))
        field_codes=xml.xpath('//w:instrText/text()',namespaces=NS)
        assert sum(c.strip().startswith('TOC ') for c in field_codes)==1
        assert sum('PAGEREF' in c for c in field_codes)>=25
        assert len(xml.xpath('//m:oMath',namespaces=NS))==1
        captions={'Рисунок':[], 'Таблиця':[]}
        for p in xml.xpath('//w:body/w:p',namespaces=NS):
            t=''.join(p.xpath('.//w:t/text()',namespaces=NS))
            assert '{{' not in t and '}}' not in t
            m=re.match(r'^(Рисунок|Таблиця) ([\dБВ]+)\.(\d+) – ',t)
            if m:captions[m[1]].append((m[2],int(m[3])))
        for kind,items in captions.items():
            for ch in dict(items):
                nums=[n for c,n in items if c==ch]
                assert nums==list(range(1,len(nums)+1)),(kind,ch,nums)
        assert len(xml.xpath('/w:document/w:body/w:tbl',namespaces=NS))==len(captions['Таблиця'])
    sources=(ROOT/'manuscript/bibliography.md').read_text('utf-8')
    references=[int(n) for n in re.findall(r'^(\d+)\. ',sources,re.M)]
    assert references==list(range(1,len(references)+1))
    parts=[p for p in (ROOT/'manuscript').glob('*.md') if p.name!='bibliography.md']
    cited=set()
    for p in parts:
        for s in re.findall(r'\[(\d+(?:\s*[,–—-]\s*\d+)*(?:,\s*с\.\s*\d+(?:[–-]\d+)?)?)\]',p.read_text('utf-8')):
            s=s.split('с.')[0].strip(' ,')
            for segment in s.split(','):
                ends=[int(v) for v in re.split('[–—-]',segment)]
                cited.update(range(ends[0],ends[-1]+1))
    assert cited==set(references),(set(references)-cited,cited-set(references))
    cases=re.findall(r'^\*\*E(\d\d)\.',(ROOT/'manuscript/app-c.md').read_text('utf-8'),re.M)
    assert list(map(int,cases))==list(range(1,19)),cases
    pages=PdfReader(ROOT/'AdminCore-Thesis-Draft.pdf').pages
    marks={}
    for i,page in enumerate(pages,1):
        text=page.extract_text() or ''
        if i>=4:
            assert len(text.strip())>15 and '\ufffd' not in text,(i,text[:25])
        t=re.sub(r'^\s*\d+\s+','',text)
        m=re.match(r'(ВСТУП|РОЗДІЛ [123]|ВИСНОВКИ\b|СПИСОК ВИКОРИСТАНИХ|ДОДАТОК [АБВ])',t)
        if m and m[1] not in marks:marks[m[1]]=i
        assert 'Error! Reference' not in t and 'Error! Bookmark' not in t
    assert len(marks)==9,marks
    stats={'pages':len(pages),'body':marks['СПИСОК ВИКОРИСТАНИХ']-marks['ВСТУП'],
           'figures':len(captions['Рисунок']),'tables':len(captions['Таблиця']),'references':len(references),
           'appendices':3,'experiments':len(cases),'pages_start':marks}
    print(stats)
    return stats

if __name__=='__main__':check()
