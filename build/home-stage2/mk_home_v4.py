"""home-v3.1.html -> home-v4.html: 9 sections (owner 27.12.2026)
Team + Krigor method in one section; Free toolkit + Guides in one section."""
import re
s=open('home-v3.1.html').read()
def cut(id_):
    global s
    i=s.find(f'id="{id_}"'); a=s.rfind('<section',0,i); b=s.find('</section>',a)+10
    t=s[a:b]; s=s[:a]+s[b:]; return t
method=cut('method'); blog=cut('blog')
# method inner -> sub-block inside team
m_in=re.search(r'<div class="wrap method">([\s\S]*)</div>\s*</section>$',method).group(1)
m_in=m_in.replace('<h2 id="h-method">','<h3 id="h-method" class="sub-h">').replace('</h2>','</h3>',1)
ol=re.search(r'<ol class="pillars">[\s\S]*?</ol>',m_in).group(0)
m_in=m_in.replace(ol,'')
ol_row=ol.replace('class="pillars"','class="pillars pillars--row"')
mblock='<div class="method-in" id="method" aria-labelledby="h-method"><div class="method">'+m_in+'</div>'+ol_row+'</div>\n'
i=s.find('id="team"'); end=s.find('</section>',i)
# insert before the closing </div> of .wrap (last </div> before </section>)
k=s.rfind('</div>',i,end)
s=s[:k]+mblock+s[k:]
# blog inner -> sub-block inside tools
b_in=re.search(r'<div class="wrap">([\s\S]*)</div>\s*</section>$',blog).group(1)
b_in=b_in.replace('<h2 id="h-blog">','<h3 id="h-blog" class="sub-h">').replace('</h2>','</h3>',1)
bblock=f'<div class="blog-in" id="blog" aria-labelledby="h-blog">{b_in}</div>\n'
i=s.find('id="tools"'); end=s.find('</section>',i); k=s.rfind('</div>',i,end)
s=s[:k]+bblock+s[k:]
css='''
/* ks-home v4: merged sections */
.ksh .method-in,.ksh .blog-in{margin-top:clamp(48px,6vw,80px);padding-top:clamp(40px,5vw,64px);border-top:1px solid rgba(20,25,27,.12)}
.ksh .sub-h{font-size:clamp(26px,3vw,36px);line-height:1.15;margin:6px 0 12px}
.ksh .method-in .method{align-items:center}
.ksh .pillars--row{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px 32px;margin-top:32px}
.ksh .pillars--row li{border-top:1px solid rgba(20,25,27,.12);padding-top:16px;margin:0}
@media(max-width:820px){.ksh .pillars--row{grid-template-columns:1fr}}
@media(min-width:901px){.ksh .sec{padding-top:72px;padding-bottom:72px}}
/* /ks-home v4 */
'''
s=s.replace('</style>',css+'</style>',1)
open('home-v4.html','w').write(s)
print('sections',s.count('<section'),s.count('</section>'),'h2',s.count('<h2'),'len',len(s))
