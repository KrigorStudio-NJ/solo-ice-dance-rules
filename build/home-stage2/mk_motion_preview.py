import re,html,urllib.parse
v2=open('home-v2.html').read(); v3=open('home-v3.html').read()
def styles(s): return ''.join(re.findall(r'<style[^>]*>.*?</style>',s,re.S))
doors=re.findall(r'<a class="door"[\s\S]*?</a>',v2)
tiles=re.findall(r'<a class="tile[^"]*"[\s\S]*?</a>',v2)
ph=['#2f6f73','#1d4a57','#4b7f86','#123b43']
def svg(c): return 'data:image/svg+xml,'+urllib.parse.quote(f"<svg xmlns='http://www.w3.org/2000/svg' width='800' height='600'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='{c}'/><stop offset='1' stop-color='#9cc9c5'/></linearGradient></defs><rect width='800' height='600' fill='url(#g)'/></svg>")
tl=''.join(re.sub(r'<img [^>]*>',f'<img alt="" src="{svg(ph[i%4])}">',t).replace('class="tile tile--xl"','class="tile"') for i,t in enumerate(tiles[:4]))
def doc(s,label):
    body=f'''<div class="ksh ksh-b" style="padding:24px">
<p style="font:600 13px/1.4 Arial;letter-spacing:.06em;text-transform:uppercase;color:#5C6366;margin:0 0 14px">{label}</p>
<div class="ctas" style="display:flex;gap:12px;flex-wrap:wrap;margin-bottom:22px"><a class="ksh-btn ksh-btn--primary" href="#">Message us on Instagram</a><a class="ksh-btn ghost" href="#">Book a lesson</a></div>
<div class="doors" style="grid-template-columns:1fr;gap:14px;margin-bottom:22px">{doors[0]}</div>
<div class="bento" style="display:grid;grid-template-columns:1fr 1fr;gap:14px">{tl}</div></div>'''
    body=re.sub(r'href="[^"#][^"]*"','href="#"',body)
    return '<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width,initial-scale=1">'+styles(s)+'<style>body{margin:0;background:#f3f7f7}.ksh .tile{min-height:170px}</style></head><body>'+body+'<script>document.addEventListener("click",e=>{if(e.target.closest("a"))e.preventDefault()})</script></body></html>'
page=open('/home/claude/preview-motion/index.html').read()
page=re.sub(r'<iframe title="Сейчас" srcdoc="[^"]*"></iframe><iframe title="После" srcdoc="[^"]*"></iframe>',
  lambda m:'<iframe title="Сейчас" srcdoc="'+html.escape(doc(v2,'Сейчас на сайте'),quote=True)+'"></iframe><iframe title="После" srcdoc="'+html.escape(doc(v3,'После правок'),quote=True)+'"></iframe>',page)
page=page.replace('height:1010px','height:900px').replace('height:1060px','height:940px')
open('/home/claude/preview-motion/index.html','w').write(page); print(len(page))
