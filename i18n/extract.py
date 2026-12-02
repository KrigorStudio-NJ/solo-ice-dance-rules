"""Extract translatable units from a rules page body (EN) -> src/<slug>.json"""
import json,re,sys,html as H
from html.parser import HTMLParser
from bs4 import BeautifulSoup

def load_body(slug):
    try:
        s=open(f'/home/claude/levels/{slug}.frag.html').read()
        fx=json.load(open('/home/claude/levels/levels_fix.json')).get(slug)
        if fx:
            for a,b in fx['reps']: s=s.replace(a,b)
        return s
    except FileNotFoundError:
        return open(f'/home/claude/req/dist/body/{slug}.html').read()

def inner_before_meta(el):
    el=BeautifulSoup(str(el),'html.parser').find()
    for m in el.select('.ks-rules-meta, .ks-rules-anchor, .ks-rules-copy, .ks-rules-badge-new'): m.decompose()
    return ''.join(str(c) for c in el.contents).strip()

def extract(slug):
    soup=BeautifulSoup(load_body(slug),'html.parser')
    root=soup.select_one('[data-rules-hub]')
    out={'slug':slug,'h1':root.select_one('h1').get_text(' ',strip=True),'headings':{},'items':[],'cells':[],'other':[]}
    lead=root.select_one('.ks-rules-head p.ks-rules-lead')
    if lead: out['lead']=inner_before_meta(lead)
    for h in root.select('.ks-rules-h'):
        sec=h.find_parent('section')
        out['headings'][sec['id']]=inner_before_meta(h)
    for el in root.select('li.ks-rules-li[id], div.ks-rules-p[id]'):
        body=el.select_one('.ks-rules-body') or el
        out['items'].append({'id':el['id'],'lvl':el.get('data-level','p'),'label':(el.select_one('.ks-rules-label').get_text(strip=True) if el.select_one('.ks-rules-label') else ''),'en':inner_before_meta(body)})
    seen=set()
    for c in root.select('table th, table td'):
        t=inner_before_meta(c)
        txt=BeautifulSoup(t,'html.parser').get_text(' ',strip=True)
        if txt and not re.fullmatch(r'[\d\s.,+\-–—/%×()≥≤<>:]*',txt) and t not in seen:
            seen.add(t); out['cells'].append(t)
    for el in root.select('figcaption, .ks-rules-note, .ks-rules-transcript summary'):
        out['other'].append(inner_before_meta(el))
    return out

if __name__=='__main__':
    for slug in sys.argv[1:]:
        o=extract(slug); json.dump(o,open(f'src/{slug}.json','w'),ensure_ascii=False,indent=1)
        words=sum(len(BeautifulSoup(x['en'],'html.parser').get_text().split()) for x in o['items'])+sum(len(BeautifulSoup(c,'html.parser').get_text().split()) for c in o['cells'])
        print(slug,'headings',len(o['headings']),'items',len(o['items']),'cells',len(o['cells']),'other',len(o['other']),'words',words)
