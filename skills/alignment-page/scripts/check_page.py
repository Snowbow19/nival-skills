#!/usr/bin/env python3
"""Static check for an alignment page (alignment-page skill). Usage: python3 check_page.py page.html [previous-page.html]
Prints FAIL/WARN lines; exit code 1 if any FAIL. Stdlib only."""
import re, sys
from html.parser import HTMLParser
VOID={'area','base','br','col','embed','hr','img','input','link','meta','source','track','wbr'}

class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.items=[]; s.h2=[]; s.cur=None; s.depth=0; s._h2=False; s.ids=set(); s.lang=''; s.inputs=[]
    def handle_starttag(s, tag, a):
        a=dict(a); cls=(a.get('class') or '').split()
        if tag=='html': s.lang=a.get('lang','')
        if a.get('id'): s.ids.add(a['id'])
        if tag=='input': s.inputs.append(a.get('type','text'))
        if tag=='h2': s._h2=True; s.h2.append('')
        if s.cur is not None:
            if tag not in VOID: s.depth+=1
            for c in ('src','conf','rec'):
                if c in cls: s.cur[c]=True
        elif 'item' in cls:
            s.cur={'q':a.get('data-q',''),'kind':a.get('data-kind',''),'sec':len(s.h2),'src':False,'conf':False,'rec':False}; s.depth=1
    def handle_endtag(s, tag):
        if tag=='h2': s._h2=False
        if s.cur is not None and tag not in VOID:
            s.depth-=1
            if s.depth==0: s.items.append(s.cur); s.cur=None
    def handle_data(s, d):
        if s._h2: s.h2[-1]+=d

def main():
    path=sys.argv[1]; html=open(path,encoding='utf-8').read(); p=P(); p.feed(html)
    fails, warns = [], []
    F=fails.append; W=warns.append
    if not p.lang: F('<html lang> missing')
    if 'name="color-scheme"' not in html: F('meta color-scheme missing')
    if 'prefers-color-scheme:dark' not in html.replace(' ',''): F('no dark-mode override')
    for i in ('replyOut','exportBtn'):
        if i not in p.ids: F(f'#{i} missing')
    if 'radio' in p.inputs: F('radio inputs found: use the template buttons, not radios')
    if re.search(r'\bprompt\(',html): F('prompt() used')
    if 'JSON.stringify(getState' in html or 'json-preview' in html: F('JSON export found: the reply must be the [Alignment reply] / 【对齐回复】 text format')
    m=re.search(r"const KEY='([^']+)'",html)
    if not m: F('localStorage KEY line missing (template JS not used?)')
    body=re.sub(r'<!--[\s\S]*?-->','',html)
    left=re.findall(r'⟦[^⟧]*⟧',body)
    if left: F(f'{len(left)} template placeholder(s) left, e.g. {left[0]}')
    heads=[h.strip() for h in p.h2]
    zh=p.lang.startswith('zh')
    need=['1','2','3','4']
    for n in need:
        if not any(h.startswith(n) for h in heads): F(f'section {n} heading missing (h2 starting with "{n}")')
    if not p.items: F('no .item cards'); 
    else:
        first=p.items[0]
        want='我猜你想说的是' if zh else 'What I think you mean'
        if first['q']!=want: F(f'first card must be data-q="{want}" (section 1 guess card)')
        qs=[it['q'] for it in p.items]
        empty=sum(not (q or '').strip() for q in qs)
        if empty: F(f'{empty} card(s) with an empty or missing data-q label')
        dup={q for q in qs if (q or '').strip() and qs.count(q)>1}
        if dup: F(f'duplicate data-q labels: {sorted(dup)}')
        sec_of=lambda it: heads[it['sec']-1][:1] if it['sec'] else ''
        s2=[it for it in p.items if sec_of(it)=='2']
        s3=[it for it in p.items if sec_of(it)=='3']
        if not s2: F('section 2 has no reading cards')
        for it in s2:
            if not it['conf']: F(f'section 2 card "{it["q"]}" has no confidence chip')
            if not it['src'] and it['q'] not in ('这些我很确定','Things I am sure of',"I'm sure about these"): W(f'section 2 card "{it["q"]}" quotes no original words (.src)')
        for it in s3:
            if not it['rec']: F(f'section 3 card "{it["q"]}" has no .rec recommendation box')
        if len(p.items)>16: W(f'{len(p.items)} cards: more than ~14 costs the user effort; group small lines')
    if len(sys.argv)>2:
        prev=open(sys.argv[2],encoding='utf-8').read(); pm=re.search(r"const KEY='([^']+)'",prev)
        if m and pm and m.group(1)==pm.group(1): F('KEY reused from previous version')
    for x in fails: print('FAIL', x)
    for x in warns: print('WARN', x)
    print('OK' if not fails else f'{len(fails)} fail(s)')
    sys.exit(1 if fails else 0)
main()
