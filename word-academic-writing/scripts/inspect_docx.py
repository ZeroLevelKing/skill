"""Read-only DOCX structure inventory. This does not validate rendered layout or plugin behavior."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as ET

NS = {'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
      'o':'urn:schemas-microsoft-com:office:office',
      'm':'http://schemas.openxmlformats.org/officeDocument/2006/math',
      'cp':'http://schemas.openxmlformats.org/officeDocument/2006/custom-properties'}
W = '{'+NS['w']+'}'

def attrs(node):
    return {k.split('}')[-1]:v for k,v in node.attrib.items()} if node is not None else None

def inspect(path):
    path=Path(path)
    with ZipFile(path) as z:
        bad=z.testzip()
        if bad: raise ValueError('Corrupt ZIP member: '+bad)
        document=ET.fromstring(z.read('word/document.xml'))
        styles=ET.fromstring(z.read('word/styles.xml'))
        settings=ET.fromstring(z.read('word/settings.xml'))
        paragraphs=document.findall('.//w:body/w:p',NS)
        fields=[n.text or '' for n in document.findall('.//w:instrText',NS)]
        text=[''.join(n.text or '' for n in p.findall('.//w:t',NS)) for p in paragraphs]
        used={n.get(W+'val') for n in document.findall('.//w:pStyle',NS)}
        style_data={}
        for s in styles.findall('w:style',NS):
            sid=s.get(W+'styleId')
            if sid not in used: continue
            style_data[sid]={
                'name':attrs(s.find('w:name',NS)), 'basedOn':attrs(s.find('w:basedOn',NS)),
                'fonts':attrs(s.find('w:rPr/w:rFonts',NS)), 'size_half_points':attrs(s.find('w:rPr/w:sz',NS)),
                'spacing':attrs(s.find('w:pPr/w:spacing',NS)), 'indent':attrs(s.find('w:pPr/w:ind',NS)),
                'outline':attrs(s.find('w:pPr/w:outlineLvl',NS)),
            }
        custom={}
        if 'docProps/custom.xml' in z.namelist():
            for p in ET.fromstring(z.read('docProps/custom.xml')):
                custom[p.get('name')]=''.join(p.itertext())
        parts=sorted(((int(k.rsplit('_',1)[1]),v) for k,v in custom.items() if k.startswith('ZOTERO_PREF_')))
        prefs=''.join(v for _,v in parts)
        zotero=None
        if prefs:
            pr=ET.fromstring(prefs)
            zotero={'style':attrs(pr.find('style')),'prefs':[attrs(p) for p in pr.findall('./prefs/pref')]}
        tables=[]
        for t in document.findall('.//w:tbl',NS):
            props=t.find('w:tblPr',NS)
            tables.append({'rows':len(t.findall('w:tr',NS)),'table_properties':ET.tostring(props,encoding='unicode') if props is not None else None})
        bookmarks=[n.get(W+'name') for n in document.findall('.//w:bookmarkStart',NS)]
        return {
            'file':str(path.resolve()),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
            'sections':[{'page_size':attrs(s.find('w:pgSz',NS)), 'margins':attrs(s.find('w:pgMar',NS)), 'columns':attrs(s.find('w:cols',NS))} for s in document.findall('.//w:sectPr',NS)],
            'styles_used':style_data,'field_instructions':fields,
            'zotero':zotero,'zotero_citation_fields':sum('ZOTERO_ITEM CSL_CITATION' in f for f in fields),
            'zotero_bibliography_fields':sum('ZOTERO_BIBL' in f for f in fields),
            'endnote_fields':sum('EN.CITE' in f or 'EN.REFLIST' in f for f in fields),
            'endnote_variables':[n.get(W+'name') for n in settings.findall('.//w:docVar',NS) if n.get(W+'name','').startswith('EN.')],
            'ole_objects':[attrs(n) for n in document.findall('.//o:OLEObject',NS)],
            'omml_equations':len(document.findall('.//m:oMath',NS)),
            'captions':[t for t in text if t.startswith(('图','表','Fig.','Figure ','Table '))],
            'bookmarks':bookmarks,
            'ref_targets':[f for f in fields if f.strip().startswith(('REF ','PAGEREF '))],
            'explicit_page_breaks':len(document.findall('.//w:br[@w:type="page"]',NS)),
            'tracked_insertions':len(document.findall('.//w:ins',NS)), 'tracked_deletions':len(document.findall('.//w:del',NS)),
            'comment_markers':len(document.findall('.//w:commentRangeStart',NS)),
            'tables':tables,
            'limitations':['Direct style properties only; resolve basedOn and direct formatting before judging effective typography.','XML counts do not establish live plugin behavior or visual layout.','A blank template can intentionally have no real citations or REF fields.']
        }

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files',nargs='+');parser.add_argument('--out')
    args=parser.parse_args()
    report=json.dumps([inspect(p) for p in args.files],ensure_ascii=False,indent=2)
    if args.out:Path(args.out).write_text(report,encoding='utf-8')
    else:print(report)
