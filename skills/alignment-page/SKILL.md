---
name: alignment-page
description: Before drafting from a user's draft, outline or idea, or after misreading it, make one interactive HTML page that restates your understanding for the user to confirm, then get to work.
---

# Alignment page

People often hand an agent a compressed draft: keywords, tags, question marks, "TBD". The *why* and *for whom* stay in their head. If the agent starts writing straight away, it fills the gaps with its own preferences and can quietly swap the user's main point for its own.

This skill adds one step: **gather context → restate your understanding on one page → the user confirms → get to work.** The user gets exactly one HTML page, then the work. No extra files or summaries for them to read.

The page must:
- Align with the user on intent before any work.
- Cost the user as little effort as possible.
- Have no bugs: buttons, export and dark mode work on the first try.
- Be written from the user's point of view: what they will get and what changes for them, not the agent's internal process.

## When to use

- The user hands over a new draft, outline, voice transcript or idea for a piece (article, video, design, feature…), before any drafting.
- The user says you misunderstood, or asks how you understood it.
- A large rewrite would change the main point, structure, reader or format.
- The user has corrected the same piece 3 times in a row without a page: **offer** one in one line. They decide; don't make it unasked.

Skip it for small edits whose intent is clear, and when one detail is unclear in the middle of a build: ask one short question in chat instead. If an alignment page already exists for this piece, use it. Never make a second, rival page.

## Before the page: gather context first

Most failed alignment comes from guessing context, not from the page itself. Before writing any card:

1. Read whatever notes or memory the environment keeps for this piece or project.
2. Find and read every skill, file, tool or reference the user names. Never guess what a name means. If you can't find it, ask.
3. Check whether the piece is part of a series, and which part. Don't assume.
4. Ask whether the user already has a sketch, table or rough draft. If so, the page aligns to it.

If something is still unknown after searching, ask 1–3 short questions in chat first, and make the page after the answers.

## Rules

1. Do not draft, build, critique, restructure or hand work to other agents before the page is confirmed. Read-only context gathering is fine.
2. Never change the user's main point, structure, reader or case on your own. You may propose your own ideas: put them in section 3, labelled as your proposal, next to the user's plan, with a recommendation. Never let them silently replace the user's plan. If the user has a sketch, the sketch is the base.
3. Quote the user's original words on every card, so they see exactly which line you are reading.
4. Tag every reading with confidence: high (evidence in the draft or earlier decisions), medium (reasonable guess), low (guessing). Say "I don't know" when you don't.
5. For every open item give a recommendation, the reason and the confidence. Flag conflicts with the user's earlier decisions explicitly.
6. Decisions found in other conversations or projects are not facts yet: put each in section 2 as a card ("In X you chose Y. Same this time?"). Decisions already recorded for this piece go in section 1.
7. Say plainly what you cannot do or verify, and who should do it.
8. When the draft has a list the user only started ("A, B, etc."), brainstorm more candidates.
9. If two versions in a row need a section 0, stop making pages. Ask the user in chat for a sketch, a table or a 3-line brief.

## Language

The page uses the user's language. Go by most of their recent messages, not one stray line. Quote their original words as written, whatever the language. One page per version, in one language. The script below has Chinese and English labels; for another language, translate the `T` object, keeping the same keys.

## Keep the effort low (no hard length limit)

Length is fine when alignment needs it. Cut the user's effort instead:
- Open every card with its one-line takeaway in **bold**. Bold only the few key words they must not miss.
- Put all high-confidence readings into ONE grouped card ("I'm sure about these") with one pair of buttons. Give separate cards only to medium and low readings, where the answer matters.
- One idea per card. Group small lines.
- When a point is visual (layout, storyboard, flow, before/after, a frame), show it: an inline SVG sketch, a screenshot, an image or a short clip, not a paragraph. Keep media inside the single HTML file (inline SVG or base64) or link a file next to it.
- Write about the result for the user ("you'll get…"), not about your steps.

## Page structure

One self-contained HTML file in the page language, with a calm style that follows the reader's light/dark mode. Put every colour in CSS variables, set `color-scheme: light dark` in CSS, add `<meta name="color-scheme" content="light dark">`, and override the variables in `@media (prefers-color-scheme: dark)` (dark ground ~#131314, cards ~#1e1f20, light ink, softened chips). No hard-coded white or text colours anywhere, including buttons, inputs and the reply box. If the user has a design or brand skill, use it.

0. **Where I got it wrong** (only after a misreading): what went wrong, split into your cause and the draft's cause, in 2–3 sentences. Skip it otherwise.
1. **What you've done (facts)**: what the user produced, and everything already decided for this piece. No controls.
2. **How I read it**: start with the main point and the reader, even if the draft never states the reader. Then the grouped high-confidence card, then one card per medium/low reading, then decisions from elsewhere to confirm.
3. **Your call**: every open item, every guess about reader, platform or format, every conflict with earlier decisions, and your own proposals. Each card has a recommendation box.
4. **What happens next**: ONE card with numbered steps, each saying who does it. It lets the user catch a wrong plan before work starts.
5. **Easier next time** (only when this round taught something): 1–3 concrete standing rules that would have avoided this round's questions, e.g. "default videos to 9:16". Each is a `data-kind="rule"` card. Save every accepted rule as a standing preference (in memory or notes, if the environment has them) and apply it from then on. Skip the section when there is nothing new.

## Interaction (required)

- Annotation boxes are auto-growing, wrapping textareas. Never single-line `<input>`, never `prompt()` (in-app viewers block it).
- Section 2 cards: Right / Wrong. Section 3 cards: Agree / Other idea. Section 5 cards: Always do this / No. Each with an annotation box.
- Save state in localStorage, wrapped in try/catch. Every new version gets a new KEY. Only an export-only fix keeps the KEY, so filled answers survive.
- Clipboard is often blocked (app file previews, sandboxed iframes, file://). So always put a read-only textarea `#replyOut` at the bottom, under a heading like "Your reply (auto-generated)", that shows the reply live, with the hint "Select all and copy if the button fails". The copy button tries `navigator.clipboard`, falls back to `execCommand('copy')`, then selects the textarea and says whether it worked.
- If the user typed text but pressed no button, export `- <label>: <text>`. Write "no answer" only when both are empty.

Export format (English page; the Chinese page uses 【对齐回复】 and Chinese labels):

```
[Alignment reply]
- <item label>: <Right | Wrong | Agree | Other idea | Always do this | No>. <text>
```

Use this JS as is. Most page bugs come from rewritten copies.

```html
<script>
const KEY='align-<piece>-v1'; // new KEY for every new version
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
const out=document.getElementById('replyOut'); // <textarea id="replyOut" readonly> at page bottom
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
```

A complete, tested page that follows every rule here is in `references/example.html`. Start from its CSS and markup when building a new page.

Each card: `<div class="item" data-q="short label">` with `.src` (quoted original) and `.me` (bold takeaway + reading + confidence chip). Section 3 cards add `<div class="rec">Recommendation: … Reason: …</div>`. Section 5 cards add `data-kind="rule"`. Set `<html lang="…">` to the page language.

## Before sending (bug check)

- Run `node --check` on the extracted script, if Node is available.
- If a headless browser is available, render the page in light and dark mode and look at both: nothing clipped, no white boxes in dark mode. Click one button of each card kind and check `#replyOut` updates.
- Check the page language and that the KEY is new for this version.
- In chat: one line per section saying what is in it, name the lowest-confidence item and any conflict, and ask the user to press the copy button and paste the reply back (or copy from the box at the bottom).

## After the user replies

The user gets no new deliverable from this step. The rest is your own bookkeeping.

1. Treat every Wrong and every typed note as a correction. If a reply opens a new conflict or the user asks what something means, answer briefly in chat and ask once. Make a new page only if the main point, reader or structure changed.
2. In the same turn:
   - Save the raw reply next to the page as `alignment-vN-reply.md`, if you can write files.
   - Write a short **confirmed brief** for yourself into the piece's notes or memory: main point, reader, focus (what must be shown most), format specs (aspect ratio, length, voice, language), decisions, and what NOT to do. The user never has to read it.
   - Save each accepted section 5 rule as a standing preference.
3. Before showing any draft or build, check it yourself against the brief, item by item, and fix gaps first.
4. Put the brief into every handoff to another agent.
5. Then get to work, marking anything you added beyond the user's draft.
