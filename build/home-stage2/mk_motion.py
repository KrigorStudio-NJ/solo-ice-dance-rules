"""home-v2.html -> home-v3.html: ks-motion v1 (Emil Kowalski rules)
1) all :hover rules gated by @media (hover:hover) and (pointer:fine)
2) press feedback on :active
3) easing token --ease-out, named transition properties
"""
import re,sys
src=open('home-v2.html').read()

def gate_hover(css):
    out=[];i=0;depth=0;n=len(css)
    # walk top-level statements; recurse into non-reduced-motion @media blocks
    def walk(s, in_reduce=False):
        res=[];i=0
        while i<len(s):
            j=s.find('{',i)
            if j<0: res.append(s[i:]);break
            head=s[i:j]
            # find matching brace
            d=0;k=j
            while k<len(s):
                if s[k]=='{': d+=1
                elif s[k]=='}':
                    d-=1
                    if d==0: break
                k+=1
            body=s[j+1:k]
            h=head.strip()
            if h.startswith('@media'):
                red='prefers-reduced-motion' in h
                res.append(head+'{'+walk(body, red)+'}')
            elif ':hover' in h and not in_reduce:
                # keep leading whitespace/comments in head
                lead=head[:len(head)-len(head.lstrip())]
                res.append(lead+'@media (hover:hover) and (pointer:fine){'+h+'{'+body+'}}')
            else:
                res.append(head+'{'+body+'}')
            i=k+1
        return ''.join(res)
    return walk(css)

reps=[
 ('.ksh{--teal:#0F6E6A;','.ksh{--ease-out:cubic-bezier(0.23,1,0.32,1);--teal:#0F6E6A;'),
 ('transition:background .2s,color .2s','transition:background-color .2s ease,color .2s ease,transform 160ms var(--ease-out)'),
 ('transition:transform .5s','transition:transform .5s var(--ease-out)'),
 ('transition:border-color .2s,box-shadow .2s,transform .2s','transition:border-color .2s ease,box-shadow .2s ease,transform .2s var(--ease-out)'),
 ('transition:border-color .2s,box-shadow .2s','transition:border-color .2s ease,box-shadow .2s ease,transform 160ms var(--ease-out)'),
 ('transition:transform .2s','transition:transform .2s var(--ease-out)'),
]
s=src
for a,b in reps:
    c=s.count(a); assert c>=1,(a,c)
    s=s.replace(a,b)
# ksh-b root also needs the token (hero is .ksh.ksh-b -> covered by .ksh). ksh-btn outside .ksh? define on :root-safe scope too
press='''
/* ks-motion v1: press feedback (Emil Kowalski: scale .97 buttons, .98 cards, 160ms ease-out) */
.ksh-btn:active,.ksh .btn-s:active{transform:scale(.97)}
.ksh .door:active,.ksh .tool:active,.ksh .tile:active{transform:scale(.98)}
.ksh .tile{transition:transform 160ms var(--ease-out)}
/* /ks-motion v1 */
'''
# gate hover inside every <style>
def fix_style(m):
    return m.group(1)+gate_hover(m.group(2))+m.group(3)
s=re.sub(r'(<style[^>]*>)(.*?)(</style>)',fix_style,s,flags=re.S)
# append press block to the first style
s=s.replace('</style>',press+'</style>',1)
open('home-v3.html','w').write(s)
print('hover rules gated:',s.count('@media (hover:hover) and (pointer:fine){'),'| size',len(s))
