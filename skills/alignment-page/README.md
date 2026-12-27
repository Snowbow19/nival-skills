<div align="center">

# Alignment Page

**Make your AI agent show you what it understood, before it writes a single word.**

**先让 AI 说清楚它理解了什么，再让它动手。**

[English](#english) · [中文](#中文)

<a href="../../docs/images/alignment-page-demo.mp4"><img src="../../docs/images/alignment-page-demo.gif" alt="28-second demo: stuck on a prompt, the alignment page, Right / Wrong, then the work gets done" width="100%"></a>

<b><a href="../../docs/images/alignment-page-demo.mp4">▶ Watch with sound (MP4)</a> · <a href="../../docs/images/alignment-page-demo.mp4">有声版</a></b><br><sub>The preview above is a silent GIF · 上面是无声预览</sub>

![Agent Skill](https://img.shields.io/badge/Agent_Skill-SKILL.md-0b57d0?style=flat-square)
![Works with](https://img.shields.io/badge/works_with-Claude_·_Codex_·_any_agent-1e8e3e?style=flat-square)
![Output](https://img.shields.io/badge/output-one_HTML_page-f9ab00?style=flat-square)
![Languages](https://img.shields.io/badge/page-English_·_中文-a142f4?style=flat-square)
![Version](https://img.shields.io/badge/version-2.0.1-5f6368?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-5f6368?style=flat-square)

</div>

---

<a id="english"></a>

## Why

You hand your agent a rough outline: keywords, a few question marks, a "TBD". The *why* and the *for whom* are still in your head.

The agent fills those gaps with its own guesses and starts writing. Three drafts later you realise it swapped your main point for its own.

**Alignment Page adds one short step before any work starts:**

```mermaid
flowchart LR
    A["Your draft<br/>or idea"] --> B["Agent gathers<br/>context"]
    B --> C["One alignment<br/>page"]
    C --> D{"You click<br/>Right / Wrong"}
    D -- "paste reply back" --> E["Agent gets<br/>to work"]
```

You read one page, press a few buttons, paste the reply back, and the agent starts from what you actually meant.

## What you get

<img src="../../docs/images/alignment-page-hero.png" alt="The top of an alignment page in light and dark mode, opening with the 'What I think you mean' card" width="100%">

The page opens with the one line that matters most: what the agent thinks you actually want, in your voice. If that's wrong, you say so before anything else happens.

| | |
|---|---|
| 💬 **"What I think you mean" first** | The page opens with one or two sentences, in your voice, of what you really want and why. If that line is wrong, nothing else matters, so you see it first. |
| 🧭 **Your words, quoted** | Every card quotes the exact line of your draft it is reading, so you can spot a misread in one glance. |
| 🎯 **Confidence on every reading** | High / medium / low chips show where the agent is guessing. All the high-confidence items sit in one card, so you only answer once. |
| 💡 **A recommendation for every open question** | No bare "what do you want?" questions. Each comes with a suggested answer and the reason behind it. |
| 🖼️ **Pictures when words aren't enough** | Layouts, storyboards and before/after ideas are shown as small sketches, not paragraphs. |
| 📋 **A reply that always gets back** | The copy button falls back gracefully, and a live text box at the bottom always holds your reply, even in previews that block the clipboard. |
| 🌗 **Light and dark mode, no bugs** | One self-contained HTML file with tested JavaScript that works offline. |
| 🔁 **Easier every time** | After a misread, the page suggests 1–3 standing rules ("default videos to 9:16"). Accept one and you're never asked again. |
| 🤖 **Same quality from any agent** | A fill-in template and a small checker (`scripts/check_page.py`, Python stdlib) ship with the skill, so Codex, Cursor or any other agent makes the same page instead of improvising one. |

### Open questions come with a recommendation

<img src="../../docs/images/alignment-page-decisions.png" alt="Section 3: open questions with recommendations" width="560">

### Your answers become one reply to paste back

<img src="../../docs/images/alignment-page-reply.png" alt="The auto-generated reply box" width="560">

```text
[Alignment reply]
- What I think you mean: Right
- Main point: Right
- Reader: Wrong. Close, but also people who never used apps at all.
- Title: Agree
- Rule: reader line: Always do this
```

## Install

```sh
git clone https://github.com/Snowbow19/nival-skills.git
```

Copy the whole `skills/alignment-page/` folder into your agent's skills folder. Keep `SKILL.md`, `assets/`, `scripts/`, `references/` and `agents/` together. `SKILL.md` alone also works: it contains the template and the checker.

| Agent | Where it goes |
|---|---|
| **Claude Code** | `~/.claude/skills/alignment-page/` |
| **Claude app** | Zip the `alignment-page` folder and upload it wherever your Claude app lets you add skills |
| **Codex** | `~/.codex/skills/alignment-page/` (or `$CODEX_HOME/skills/`) |
| **Any other agent** | Ask it to read `SKILL.md` and follow it |

## Use

Most of the time you don't need to ask: the skill kicks in when you hand over a draft or an idea. You can also call it directly:

```text
Use the alignment-page skill. Here's my outline for a post about going back to paper planners.
Show me how you understood it before you write anything.
```

```text
You misunderstood the video idea. Make an alignment page so we can sort it out.
```

Open the page, click **Right / Wrong** or **Agree / Other idea**, add a note where you want, press **Copy my reply**, and paste it back into the chat.

**Running an agent from the command line with nobody watching?** Some agents stop with no page if they ask to run a command and nobody approves it. Add this line to your prompt:

```text
Nobody is here to approve commands. Use only your file reading and writing tools; do not run terminal commands.
```

See a full working page: [`references/example.html`](references/example.html) (download it and open it in your browser).

## What's on the page

| Section | What it does |
|---|---|
| **0. Where I got it wrong** | Only after a misread: what went wrong, in 2–3 sentences |
| **1. What you've done** | Opens with **"What I think you mean"** (your intent, in your voice, Right / Wrong), then the facts and decisions already made |
| **2. How I read it** | The main point and reader first, then one card per uncertain reading |
| **3. Your call** | Open questions and the agent's own proposals, each with a recommendation |
| **4. What happens next** | One card with the plan and who does each step |
| **5. Easier next time** | Optional standing rules you can accept with one click |

## FAQ

<details>
<summary><b>Won't this slow me down?</b></summary>

It adds one page, usually answered in 5–15 minutes. Pages that read the draft right went from page to first draft in about 10 minutes. Pages that skipped context gathering cost hours of rewrites, which is why the skill now gathers context and asks 1–3 short questions *before* it makes a page.
</details>

<details>
<summary><b>Does it work in Chinese?</b></summary>

Yes. The page follows your language. Chinese and English button labels are built in; for any other language, the agent translates one small label object in the script.
</details>

<details>
<summary><b>Does it upload my data anywhere?</b></summary>

No. The page is a single offline HTML file. Your answers are kept only in your browser's local storage and in the text you choose to paste back.
</details>

<details>
<summary><b>When does it skip the page?</b></summary>

For small edits whose intent is clear, and when only one detail is unclear mid-build. Then the agent asks one short question in chat instead.
</details>

---

<a id="中文"></a>

## 为什么需要它

你交给 AI 一份很简略的草稿：几个关键词、几个问号、一个「待定」。**为什么写**、**写给谁**，其实都还在你脑子里。

AI 会用自己的猜测把这些空白填上，直接开写。改到第三版你才发现，它早就把你的主旨换成了它自己的。

**对齐页 (Alignment Page) 在动手之前只加一步：**

```mermaid
flowchart LR
    A["你的草稿<br/>或想法"] --> B["AI 先收集<br/>背景"]
    B --> C["一份<br/>对齐页"]
    C --> D{"你点<br/>对 / 不对"}
    D -- "回复贴回聊天" --> E["AI 开始<br/>干活"]
```

你只看一页，点几个按钮，把回复贴回去，AI 就从你真正的意思出发。

## 你会得到什么

<img src="../../docs/images/alignment-page-hero-zh.png" alt="对齐页顶部的浅色和深色模式，第一张卡片是「我猜你想说的是」" width="100%">

页面第一句就是最要紧的那句：AI 觉得你真正想要什么，用你的口吻写出来。这句不对，你马上就能说，后面的事都不会跑偏。

| | |
|---|---|
| 💬 **先说「我猜你想说的是」** | 页面第一张卡片用你的口吻，一两句说出你真正想要什么、为什么。这句错了，后面都白搭，所以放在最前面。 |
| 🧭 **引用你的原话** | 每张卡片都引用它正在理解的那一句草稿，读偏了一眼就能看出来。 |
| 🎯 **每条理解都标把握** | 高 / 中 / 低 标签告诉你 AI 哪里是在猜。所有高把握的内容合成一张卡片，点一次就行。 |
| 💡 **每个问题都附建议** | 不会只问「你想要什么」，每个问题都带一个建议答案和理由。 |
| 🖼️ **该用图就用图** | 版式、分镜、前后对比这类内容，用小示意图展示，不写大段文字。 |
| 📋 **回复一定拿得回来** | 复制按钮有备用方案；页面底部还有一个实时文本框，即使预览里剪贴板被拦截，也能手动全选复制。 |
| 🌗 **浅色 / 深色模式，没有 bug** | 一个独立的 HTML 文件，脚本经过测试，离线也能用。 |
| 🔁 **越用越省事** | 读偏之后，页面会建议 1–3 条长期规则（比如「以后视频默认 9:16」）。点一下采纳，以后就不再问。 |
| 🤖 **换哪个 Agent 都一样好** | 技能自带可直接填写的模板和一个小检查脚本（`scripts/check_page.py`，只用 Python 标准库），Codex、Cursor 等其他 Agent 也能做出同样的页面，而不是自己乱发挥。 |

### 待定的问题都附建议

<img src="../../docs/images/alignment-page-decisions-zh.png" alt="第 3 部分：待定问题，每条都附建议" width="560">

### 你的回答汇成一段回复，贴回去就行

<img src="../../docs/images/alignment-page-reply-zh.png" alt="自动生成的回复框" width="560">

```text
【对齐回复】
- 我猜你想说的是：对
- 主旨：对
- 读者：不对。差不多，但也包括从没用过 App 的人。
- 标题：同意建议
- 规则：写读者：以后都这样
```

## 安装

```sh
git clone https://github.com/Snowbow19/nival-skills.git
```

把整个 `skills/alignment-page/` 文件夹复制到你所用 Agent 的技能目录，保持 `SKILL.md`、`assets/`、`scripts/`、`references/` 和 `agents/` 在一起。只有 `SKILL.md` 也能用：模板和检查脚本都写在里面。

| Agent | 放在哪里 |
|---|---|
| **Claude Code** | `~/.claude/skills/alignment-page/` |
| **Claude 应用** | 把 `alignment-page` 文件夹压缩成 zip，在 Claude 应用里添加技能的地方上传 |
| **Codex** | `~/.codex/skills/alignment-page/`（或 `$CODEX_HOME/skills/`） |
| **其他 Agent** | 让它读 `SKILL.md` 并按照执行 |

## 怎么用

大多数时候你不用特意调用：你交出草稿或想法时，技能会自动生效。也可以直接说：

```text
用 alignment-page 技能。这是我一篇文章的提纲，讲我为什么回到纸质计划本。
动笔之前，先给我看看你是怎么理解的。
```

```text
你理解错了这期视频的想法，做一份对齐页，我们对一下。
```

打开页面，点 **对 / 不对** 或 **同意建议 / 有别的想法**，需要的地方补一句，然后按 **复制我的回复**，贴回聊天里。

**在命令行里无人值守地运行 Agent？** 有些 Agent 想运行命令却没人批准时，会直接退出，不留下页面。在提示词里加上这一句：

```text
这次没有人在旁边批准命令，请只用读写文件的工具，不要运行终端命令。
```

完整示例页：[`references/example-zh.html`](references/example-zh.html)（中文）或 [`references/example.html`](references/example.html)（英文），下载后用浏览器打开。

## 页面上有什么

| 部分 | 作用 |
|---|---|
| **0. 先说我错在哪** | 只在读偏之后出现：2–3 句说清哪里错了 |
| **1. 你做了什么** | 先是 **「我猜你想说的是」**（用你的口吻说出你的意图，点对 / 不对），再列事实和已经定下的事 |
| **2. 我是怎么理解的** | 先写主旨和读者，再给每条没把握的理解单独一张卡片 |
| **3. 需要你判断的** | 待定问题和 AI 自己的提议，每条都附建议 |
| **4. 我接下来要做什么** | 一张卡片，列出计划和每一步由谁做 |
| **5. 下次更省事** | 选填的长期规则，点一下就能采纳 |

## 常见问题

<details>
<summary><b>会不会拖慢进度？</b></summary>

只多一页，通常 5–15 分钟就能回完。读对了的时候，从对齐页到第一版稿子大约 10 分钟。真正浪费时间的是没收集背景就做页面，返工可能要好几个小时，所以技能现在会先收集背景，必要时先在聊天里问 1–3 个短问题，再做页面。
</details>

<details>
<summary><b>支持中文吗？</b></summary>

支持。页面跟着你的语言走，内置中文和英文的按钮文字；其他语言由 AI 翻译脚本里一个很小的文字对象即可。
</details>

<details>
<summary><b>会上传我的数据吗？</b></summary>

不会。页面是一个离线的 HTML 文件，你的回答只保存在浏览器本地，以及你自己选择贴回去的文字里。
</details>

<details>
<summary><b>什么时候不做对齐页？</b></summary>

意图已经很清楚的小改动不做；做到一半只有一个细节不清楚时也不做，AI 会在聊天里问一个短问题。
</details>

---

<div align="center">

Demo video: desk scenes made with Google Flow, page footage recorded from [`references/example.html`](references/example.html), voice and music made with ElevenLabs.

Made by [Nival](https://github.com/Snowbow19) · Part of [nival-skills](../../README.md) · [MIT License](LICENSE)

</div>
