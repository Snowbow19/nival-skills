---
name: alignment-page
description: Before drafting from a user's draft, outline or idea, or after misreading it, make one interactive HTML page that restates your understanding for the user to confirm, then get to work. For any agent.
---

# Alignment page

**Version 2.0.1.** Written for any coding or writing agent, not only one vendor's. "You" means the agent reading this; "the user" means the person whose draft it is. Everything you need is in this one file, including the full page template and a checker at the end. The same files also ship as `assets/template.html` and `scripts/check_page.py`.

People often hand an agent a compressed draft: keywords, tags, question marks, "TBD". The *why* and *for whom* stay in their head. If you start working straight away, you fill those gaps with your own preferences and can quietly swap the user's main point for your own.

The workflow: **gather context → restate your understanding on one HTML page → the user presses Right / Wrong and pastes the reply back → only then start work.** The user gets exactly one page, then the work.

What the page must achieve:
- Align with the user on intent before any work.
- Cost the user as little effort as possible.
- Have no bugs: buttons, export and dark mode work on the first try.
- Be written from the user's point of view: what they will get and what changes for them, not your internal process.

## The 10 non-negotiables

Pages made without the template went wrong on exactly these. A page that breaks any of them is not an alignment page. Check each one before you send.

1. **Copy the template at the end of this file.** Keep its CSS and its `<script>` exactly as they are. Only replace the `⟦…⟧` placeholders and add or delete cards. Do not invent your own layout, radio buttons, or JSON export.
2. **Section 1 opens with the card "What I think you mean"** (Chinese page: 「我猜你想说的是：」): one or two sentences in the user's own voice ("I want…, because…") that say what they really want and why. It has Right / Wrong buttons. Write the intent, not a list of tasks.
3. **Section 2 is the heart of the page: readings, not decisions.** Every reading card quotes the user's own words in `.src` and gives your reading with a confidence chip (high / medium / low). A page made only of choices is the most common failure.
4. **Every section 3 card has a `.rec` box** with your recommendation and the reason.
5. **Section 4 is one card with numbered steps**, each saying who does it (the user, you, another agent) and what the user will get.
6. **Never change the user's main point, structure, reader or case.** Your own ideas go in section 3, labelled as your proposal, next to the user's plan. If the user has a sketch, the sketch is the base.
7. **No work before the reply.** Read-only context gathering is fine. No drafting, building, critiquing, or handing work to other agents.
8. **The page uses the user's language** (go by most of their recent messages, not one stray line) and sets `<html lang>` to it. Quote their words as written, in any language. Never make twin pages in two languages.
9. **One page per version.** A new version gets a new file `alignment-vN.html` and a new `KEY`. Never make a rival page if another agent already made one for this piece: use theirs.
10. **Run the check** (see "Check before sending") and fix every FAIL.

If you cannot read this file completely, or cannot see the template, stop and say so. Do not improvise a page from memory.

## Shell commands can end your run

Some command-line agents stop with no output when they ask for a shell command and nobody is there to approve it. In testing, one did this on a plain `ls`, before writing any page. So:

- Read and write with your file tools (view file, list folder, write file), not with shell commands such as `ls`, `cat`, `cp` or `python3`.
- Write the complete page file before you try any shell command.
- If you were started with a single prompt (headless) and don't know that commands are allowed, run none. Use the hand check in "Check before sending" and tell the user the checker and browser checks were not run.
- Never ask for, or switch on, a mode that skips permissions.

This file can be read too late to prevent the first command. Whoever starts an agent headless should add this line to the prompt itself: "Nobody is here to approve commands. Use only your file reading and writing tools; do not run terminal commands."

## When to use

- The user hands over a new draft, outline, voice transcript, idea, or a review result that needs decisions, before any work.
- The user says you misunderstood, or asks how you understood it.
- A large rewrite would change the main point, structure, reader or format.
- The user has corrected the same piece 3 times in a row without a page: **offer** one in one line. They decide; don't make it unasked.

Skip it for small edits whose intent is clear. When one word or detail is unclear in the middle of a build, ask one short question in chat instead.

## Step 1: gather context first

Most failed alignment comes from guessing context, not from the page itself. Before writing any card:

1. Read whatever notes or memory the environment keeps for this piece or project (memory, `AGENTS.md`, `CLAUDE.md`, the piece's README). Decisions the user confirmed for this piece go into section 1 as facts. Standing rules and decisions from other pieces go into section 2 as cards to confirm.
2. Find and read every skill, file, tool or earlier page the user names. Never guess what a name means. If you can't find it, ask.
3. Check whether the piece is part of a series, and which part. Don't assume.
4. Ask whether the user already has a sketch, table or rough draft. If so, the page aligns to it.

If something is still unknown after searching, ask 1–3 short questions in chat first, and make the page after the answers.

## Step 2: write the page

Copy the template into `<piece folder>/alignment-vN.html`. Fill it section by section.

**0. Where I got it wrong** (only after a misreading; otherwise delete it): what went wrong, split into your cause and the draft's cause, in 2–3 sentences.

**1. What you've done (facts)**
- First card: "What I think you mean" (`data-q="What I think you mean"`, class `item guess`; on a Chinese page `data-q="我猜你想说的是"`). The most important line on the page. Say the outcome the user wants and why, in their voice, in at most two sentences, with a confidence chip. Example: *"What I think you mean: I want the alignment pages other agents make to be as easy to read and answer as the best ones I've seen, because I'm about to hand this skill to all of them."*
- Then one plain card (class `card`, no buttons): what the user gave you, and everything already decided for this piece ("Already decided (not reopened)"). List only what the user wrote in this draft or confirmed for this piece. Anything you inferred, or found in another piece or a general rule, is a section 2 card, not a fact.

**2. How I read it**
- First reading card: the main point or goal, and the reader or user, even when the draft never states the reader.
- Then ONE grouped card "I'm sure about these" with all high-confidence readings as a list, one pair of buttons.
- Then one card per medium / low reading, each with `.src` (the user's exact words) and `.me` (bold one-line takeaway, then your reading, then the chip).
- Then decisions found in other conversations or projects, each as a card such as "In X you chose Y. Same this time?". They are not facts yet.

Every section 2 card must make sense when answered with only Right or Wrong. If the user has to pick from a list (such as extra candidates you brainstormed), make it a section 3 card with a recommendation.

**3. Your call**: every open or "TBD" item, every guess about reader, platform or format, every conflict with the user's earlier decisions, and your own proposals. One question per card. Each card has a `.rec` box: "Recommendation: … Reason: …". If there are options, name them A / B / C in one line each and recommend one.

**4. What happens next**: one card, numbered steps, who does each, what the user gets. It lets the user catch a wrong plan before work starts.

**5. Easier next time** (only when this round taught something): 1–3 concrete standing rules that would have avoided this round's questions, e.g. "default videos to 9:16". Each is `data-kind="rule"`. Delete the section otherwise.

### Writing rules

- **Write from the user's side:** what they will get and what changes for them ("you'll get…"), not your steps.
- **Open every card with a bold one-line takeaway.** Bold only the few words they must not miss.
- **Confidence:** high = evidence in the draft or earlier decisions; medium = reasonable guess; low = guessing. Write "I don't know" when you don't.
- **Check facts against their source.** When you cite a number or a finding from the user's notes, name the file and keep its limits: a result measured on one platform says nothing about another.
- **Say what you cannot do or verify** (accounts you don't have, tools you can't run) and who should do it.
- When the draft has a list the user only started ("A, B, etc."), brainstorm more candidates.
- When a point is visual (layout, storyboard, flow, before/after, a frame), show it: inline SVG, or an image as base64 or a file next to the page, not a paragraph.
- Aim for 8–14 `.item` cards. Group small lines; one idea per card.
- `data-q` labels are short (2–6 words) and unique. They become the lines of the user's reply.
- For a language other than English or Chinese, translate the `T` object in the script, keeping the same keys, and the `.src::before` label in the CSS.

### Good vs bad

Bad: a page that is only option radios per issue ("Fix now (recommended) / Re-split / Skip") with a JSON export. The user can choose, but cannot see or correct how the agent understood the goal, the reply is not in the reply format, and there is no dark mode.

Good: the same issue becomes (a) a section 2 reading card quoting the user's note, with your reading and a chip, so they can press Wrong, and (b) a section 3 card with the options in one line and a `.rec` box. Any evidence image stays in the card.

A complete page that passes the checker is in `references/example.html`.

## Check before sending

1. If you may run shell commands and Python 3 is available, run `python3 scripts/check_page.py alignment-vN.html [alignment-v(N-1).html]` (or save the checker at the end of this file next to the page). Fix every FAIL. Treat WARN as a prompt to look again.
2. If you can run a browser (Playwright, headless Chrome), render the page in light and dark mode and look at both, then press one button per card kind and check that the reply box at the bottom shows the matching line. If you cannot, say so in your message.
3. If you cannot run commands, reread the page file and check by hand: no `⟦` left; first card is "What I think you mean"; sections 1–4 present; every section 2 card has a quote and a chip; every section 3 card has a `.rec`; every card has a short, unique `data-q`; the KEY is new.

## Step 3: hand it over

Send the page path (and attach the file if your tool can). In chat, write one line per section saying what is in it, name the lowest-confidence item and any conflict with earlier decisions, and end with: "Press Right / Wrong, then 'Copy my reply' and paste it back here. If the button does nothing, copy from the box at the bottom of the page." Then stop and wait.

## After the user replies

The user gets no new deliverable from this step. The rest is your own bookkeeping.

1. Treat every Wrong and every typed note as a correction. If a reply opens a new conflict or the user asks what something means, answer briefly in chat. Make a new page only when the main point, reader or structure changed.
2. In the same turn, never skipped:
   - Save the raw reply next to the page as `alignment-vN-reply.md`, if you can write files.
   - Write a short **confirmed brief** into the piece's notes or memory: main point, reader, focus, format specs (ratio, length, voice, language), decisions, and what NOT to do.
   - Save each accepted section 5 rule as a standing preference.
3. Before showing any draft or build, check it against the brief item by item and fix gaps. Confirmed details are easy to lose after alignment.
4. Put the brief into every handoff to another agent.
5. Then work, marking anything you added beyond the user's draft.

If two versions in a row needed a section 0, stop making pages and ask the user in chat for a sketch, a table or a 3-line brief.

## How the page works (do not rebuild)

- Cards with class `item` get buttons automatically: section 1, 2 and 4 cards get Right / Wrong; cards with a `.rec` get Agree / Other idea; `data-kind="rule"` cards get Always do this / No. Each also gets an auto-growing note box.
- Cards with class `card` get no buttons (facts).
- Answers are saved in localStorage under `KEY`. A new version needs a new KEY; only a pure bug fix to the same version keeps it.
- The reply box `#replyOut` at the bottom updates live; the copy button tries the clipboard, then `execCommand`, then selects the box. A note typed without a button press still goes into the reply. Reply format:

```
[Alignment reply]
- <data-q>: <Right | Wrong | Agree | Other idea | Always do this | No>. <note>
```

- On a page with `<html lang="zh-CN">` the buttons and reply switch to Chinese (对 / 不对, 同意建议 / 有别的想法, 以后都这样 / 不用) and the header becomes 【对齐回复】. Translate the template's placeholder text and headings too.
- The page follows the reader's light / dark mode. Every colour is a CSS variable. Don't hard-code colours on anything you add.

## Template (copy all of it)

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>Alignment page · ⟦piece name⟧ · v1</title>
<style>
:root{color-scheme:light dark;--bg:#f8f9fc;--card:#fff;--ink:#1f1f1f;--sub:#5f6368;--line:#e3e6ea;--src:#f1f3f4;--blue:#0b57d0;--bluebox:#e8f0fe;--h:#e6f4ea;--hi:#137333;--m:#fef7e0;--mi:#8a5a00;--l:#fce8e6;--li:#b3261e;--on:#0b57d0;--onink:#fff;--guess:#eef3ff}
@media (prefers-color-scheme:dark){:root{--bg:#131314;--card:#1e1f20;--ink:#e3e3e3;--sub:#a8abb0;--line:#3c4043;--src:#28292a;--blue:#a8c7fa;--bluebox:#1f2a3d;--h:#17301f;--hi:#81c995;--m:#3a3015;--mi:#fdd663;--l:#3b1f1d;--li:#f2b8b5;--on:#a8c7fa;--onink:#062e6f;--guess:#1c2433}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 -apple-system,BlinkMacSystemFont,"PingFang SC","Noto Sans SC","Segoe UI",sans-serif}
main{max-width:760px;margin:0 auto;padding:40px 20px 80px}
h1{font-size:26px;line-height:1.3;margin:0 0 6px}
.meta{color:var(--sub);font-size:14px;margin:0 0 28px}
h2{font-size:19px;margin:36px 0 12px}
.card,.item{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 18px;margin:0 0 12px}
.guess{background:var(--guess);border-color:var(--blue)}
.guess .lead{font-size:18px}
.src{background:var(--src);border-radius:10px;padding:8px 12px;margin:0 0 10px;color:var(--sub);font-size:14px;white-space:pre-wrap}
.src::before{content:"Your words: ";font-weight:600}
html[lang|=zh] .src::before{content:"你的原话："}
.me{margin:0}
.me ul{margin:6px 0 0;padding-left:20px}
.conf{display:inline-block;font-size:12px;font-weight:600;border-radius:999px;padding:1px 9px;margin-left:6px;vertical-align:1px}
.conf.h{background:var(--h);color:var(--hi)}.conf.m{background:var(--m);color:var(--mi)}.conf.l{background:var(--l);color:var(--li)}
.rec{background:var(--bluebox);border-radius:10px;padding:10px 12px;margin:10px 0 0;font-size:15px}
.steps{margin:0;padding-left:22px}
.ctrl{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px;align-items:flex-start}
.seg{font:inherit;font-size:14px;padding:6px 14px;border-radius:999px;border:1px solid var(--line);background:transparent;color:var(--ink);cursor:pointer}
.seg[aria-pressed=true]{background:var(--on);border-color:var(--on);color:var(--onink)}
textarea{font:inherit;font-size:14px;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:7px 10px;flex:1 1 220px;min-height:36px;resize:none;overflow:hidden;white-space:pre-wrap;word-break:break-word}
#replyOut{width:100%;min-height:160px;overflow:auto;resize:vertical;margin-top:8px}
#exportBtn{font:inherit;font-weight:600;padding:10px 20px;border-radius:999px;border:0;background:var(--on);color:var(--onink);cursor:pointer}
.hint{color:var(--sub);font-size:13px}
svg{max-width:100%;height:auto}
img{max-width:100%;border-radius:10px}
</style>
</head>
<body><main>
<h1>Alignment: ⟦piece name⟧</h1>
<p class="meta">v1 · ⟦date⟧ · Made by ⟦agent name⟧ · Press Right / Wrong, then "Copy my reply" and paste it back to me</p>

<!-- Section 0 ONLY after a misreading; otherwise delete it -->
<!-- <h2>0. Where I got it wrong</h2><div class="card"><p class="me"><b>⟦what went wrong, one line⟧</b> My cause: ⟦…⟧ The draft's cause: ⟦…⟧</p></div> -->

<h2>1. What you've done (facts)</h2>
<div class="item guess" data-q="What I think you mean">
  <p class="me lead"><b>What I think you mean:</b> ⟦one or two sentences in the user's own voice ("I want…, because…"): the outcome they want and why⟧ <span class="conf m">medium</span></p>
</div>
<div class="card">
  <p class="me"><b>You gave me:</b> ⟦draft / outline / screenshots / files, one line each⟧</p>
  <ul><li>Already decided (not reopened): ⟦decisions already confirmed for this piece⟧</li></ul>
</div>

<h2>2. How I read it</h2>
<div class="item" data-q="Main point and reader">
  <p class="src">⟦the user's exact words⟧</p>
  <p class="me"><b>⟦one line: the main point, and who it is for⟧</b> ⟦your reading⟧ <span class="conf m">medium</span></p>
</div>
<div class="item" data-q="I'm sure about these">
  <p class="me"><b>I'm sure about these. Mark Wrong and name the line if one is off.</b> <span class="conf h">high</span></p>
  <ul><li>"⟦their words⟧" → ⟦your reading⟧</li></ul>
</div>
<div class="item" data-q="⟦short label⟧">
  <p class="src">⟦their words⟧</p>
  <p class="me"><b>⟦one-line takeaway⟧</b> ⟦your reading; write "I don't know" if you don't⟧ <span class="conf l">low</span></p>
</div>

<h2>3. Your call</h2>
<div class="item" data-q="⟦short label⟧">
  <p class="src">⟦their words, or: not in the draft⟧</p>
  <p class="me"><b>⟦one-line question⟧</b> ⟦options A / B⟧ <span class="conf m">medium</span></p>
  <div class="rec"><b>Recommendation:</b> ⟦…⟧ <b>Reason:</b> ⟦…⟧</div>
</div>

<h2>4. What happens next</h2>
<div class="item" data-q="Plan">
  <ol class="steps"><li><b>⟦who: you / me / another agent⟧</b>: ⟦what the user gets from this step⟧</li></ol>
</div>

<!-- Section 5 ONLY when this round taught a reusable rule; otherwise delete it -->
<!-- <h2>5. Easier next time</h2>
<div class="item" data-kind="rule" data-q="⟦rule label⟧"><p class="me"><b>From now on, ⟦…⟧</b> ⟦reason⟧</p></div> -->

<h2>Your reply (auto-generated)</h2>
<button id="exportBtn" type="button">Copy my reply</button>
<p class="hint">If the button does nothing: select all in the box below and copy by hand.</p>
<textarea id="replyOut" readonly></textarea>
</main>
<script>
const KEY='align-⟦piece-slug⟧-v1'; // new KEY for every new version
const ZH=(document.documentElement.lang||'').startsWith('zh');
const T=ZH?{hdr:'【对齐回复】',read:['对','不对'],dec:['同意建议','有别的想法'],rule:['以后都这样','不用'],ph:'补一句（可选）',dph:'你的决定或想法',none:'未回复',sep:'：',dot:'。',copy:'复制我的回复',ok:'已复制 ✓',fail:'复制被拦截：请在下方文本框里全选复制'}
 :{hdr:'[Alignment reply]',read:['Right','Wrong'],dec:['Agree','Other idea'],rule:['Always do this','No'],ph:'Add a note (optional)',dph:'Your decision or idea',none:'no answer',sep:': ',dot:'. ',copy:'Copy my reply',ok:'Copied ✓',fail:'Copy blocked: select all in the box below'};
let S={};try{S=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){S={}}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}};
const kindOf=it=>it.dataset.kind||(it.querySelector('.rec')?'dec':'read');
document.querySelectorAll('.item').forEach(it=>{
  const q=it.dataset.q,k=kindOf(it),st=S[q]||(S[q]={v:'',t:''});
  const c=document.createElement('div');c.className='ctrl';
  [['y',T[k][0]],['n',T[k][1]]].forEach(([v,l])=>{const b=document.createElement('button');b.type='button';b.className='seg '+v;b.textContent=l;
    b.setAttribute('aria-pressed',String(st.v===v));
    b.onclick=()=>{st.v=st.v===v?'':v;c.querySelectorAll('.seg').forEach(x=>x.setAttribute('aria-pressed',String(x===b&&st.v===v)));save()};c.append(b)});
  const i=document.createElement('textarea');i.rows=1;i.value=st.t;i.placeholder=k==='read'?T.ph:T.dph;
  const fit=()=>{i.style.height='auto';i.style.height=i.scrollHeight+'px'};
  i.oninput=()=>{st.t=i.value;save();fit()};c.append(i);it.append(c);requestAnimationFrame(fit);
});
function buildReply(){
  const L=[T.hdr];
  document.querySelectorAll('.item').forEach(it=>{const q=it.dataset.q,s=S[q]||{},k=kindOf(it);
    const v=s.v==='y'?T[k][0]:s.v==='n'?T[k][1]:'';
    L.push('- '+q+T.sep+(v&&s.t?v+T.dot+s.t:v||s.t||T.none))});
  return L.join('\n');
}
const out=document.getElementById('replyOut');
const refresh=()=>{out.value=buildReply()};
document.addEventListener('click',()=>setTimeout(refresh,0));
document.addEventListener('input',()=>setTimeout(refresh,0));
refresh();
const btn=document.getElementById('exportBtn');btn.textContent=T.copy;
btn.onclick=async()=>{
  refresh();let ok=false;
  try{await navigator.clipboard.writeText(out.value);ok=true}catch(e){}
  if(!ok){try{out.focus();out.select();ok=document.execCommand('copy')}catch(e){}}
  out.scrollIntoView({block:'center'});out.focus();out.select();
  btn.textContent=ok?T.ok:T.fail;
  setTimeout(()=>btn.textContent=T.copy,3000);
};
</script>
</body></html>
```

## Checker (save as check_page.py)

```python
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
```
