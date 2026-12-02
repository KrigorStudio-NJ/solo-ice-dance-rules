"""tr/<slug>.py + src/<slug>.json -> repo data/i18n/<slug>.ru.json (cells keyed like the browser's textContent)."""
import json,re,sys,importlib.util
from bs4 import BeautifulSoup
import os; OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','i18n')
def key(html): return re.sub(r'\s+',' ',BeautifulSoup(html,'html.parser').get_text()).strip()
def build(slug):
    src=json.load(open(f'src/{slug}.json'))
    spec=importlib.util.spec_from_file_location('t',f'tr/{slug}.py'); t=importlib.util.module_from_spec(spec); spec.loader.exec_module(t)
    ids={x['id'] for x in src['items']}
    miss=[i for i in ids if i not in t.ITEMS]; extra=[i for i in t.ITEMS if i not in ids]
    assert not extra, ('unknown ids',extra)
    hmiss=[h for h in src['headings'] if h not in t.HEADINGS]
    assert len(t.CELLS)==len(src['cells']), ('cells',len(t.CELLS),len(src['cells']))
    cells={}
    for en,ru in zip(src['cells'],t.CELLS): cells[key(en)]=ru
    for k in list(getattr(t,'PLAIN',{}))+[]: assert k in ids, ('plain id',k)
    for k in getattr(t,'PLAIN_SECTIONS',{}): assert k in src['headings'], ('plain sec',k)
    d={'v':1,'page':slug,'source':'Krigor Studio unofficial translation','h1':t.H1,'lead':getattr(t,'LEAD',None),'headings':t.HEADINGS,'items':t.ITEMS,'cells':cells,'plain':getattr(t,'PLAIN',{}),'plainSections':getattr(t,'PLAIN_SECTIONS',{})}
    import os; os.makedirs(OUT,exist_ok=True)
    json.dump(d,open(f'{OUT}/{slug}.ru.json','w'),ensure_ascii=False,separators=(',',':'))
    print(slug,'items',len(t.ITEMS),'/',len(ids),'missing',miss,'headings missing',hmiss,'cells',len(cells),'plain',len(d['plain']),'+',len(d['plainSections']))
for s in sys.argv[1:]: build(s)
