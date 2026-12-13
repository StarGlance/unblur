# 厘清 · Unblur

v1.0.0

一个轻量 agent skill：把说不清的需求，理成一份能直接执行的方案。

给谁用——不熟悉这个领域的人、第一次做某件事的人、一个人要覆盖多个领域的咨询顾问。

## 它像一个咨询顾问，而且越用越懂你

它不只把你说的话整理一遍。每一步都给建议：怎么理解你的需求、哪些术语该采纳、先验哪一条、先做哪一步；方案末尾还有一段「咨询建议」——先做哪步、最大风险、不建议做什么、要投入多少。

同时，它会越用越懂你：每做一个项目就归档一份 case，同类项目合并成一份更厚的 case，而不是散成一堆近义文件；档案会自我净化，合并重复、删被推翻的旧条、淘汰 180 天没再出现的条目。

案例库会持续更新：我们会继续补充新的优质案例，全部沿用同一套七块骨架。

## 你说不清的，它替你想清楚

丢一句话进去，比如「我想要个能看数据的后台」，它交回来的是一份别人能照着做完的方案：做什么、做到什么算合格、每一步为什么存在、证据在哪。

具体到可检查的程度：

- **需求复述**：先用 ≤300 字说出你真正要解决的问题，并列出它替你补的假设，每条注明错了会改范围、验收标准还是交付物。
- **术语重写**：取该领域 3–8 个可查证的术语，每个一句白话并注明出处，再用它们把你的需求重写一遍。查不到出处就标「业内俗称」，不为凑数生造。
- **验收表**：拆成 A1…An，每条可判断、带数字阈值、绑一种证据。禁形容词——「快」要写成「首屏 < 1s」。
- **拆解表**：从目标倒推，只留必要步骤；每步写清必要性、依赖、产出哪条验收。写完再找一遍更省的替代。
- **成文**：产出 `方案-<简称>.md`（复述 / 专业需求 / 验收表 / 拆解表 / 假设表 / 不做 2–5 项 / 咨询建议 3–5 条）与同名证据夹，证据命名 `A<n>-<src|doc|op>.<ext>`。

全程只有两个固定停点：确认复述、认领术语。其余它连续做完，缺的信息自己补成假设，不让你先把需求想清楚。

效果是少返工：需求越模糊、你越不熟这个领域，省下的返工越多。

## 它会记住你

档案里到底存什么、存在哪、怎么删——项目做完时它会问一次「要不要归档」，你同意才写；拒绝，这个项目就不会再问。

- **记什么**：你明确说过的偏好（停点、粒度、术语语言），附你的原话片段；以及已完成项目的复盘骨架（需求原话、被推翻的点、新的验收口径、可复用的拆解）。模型自己推断的东西不写。
- **存在哪**：全局档案 `~/.unblur/profile.md`（Windows `%USERPROFILE%\.unblur\profile.md`），项目复盘 `<项目>/.unblur/cases/`。只存本机，不写进 skill 目录，升级或重装不会覆盖。
- **怎么删**：删文件即可；也可以直接说「把那条删了」，删掉的不会再写回。
- **它不能干什么**：记忆只能调粒度、停点、术语密度和语言，不能改五步顺序，也不能放宽「验收必须可判定」。冲突时以 `SKILL.md` 为准。

规则全文在 [references/memory.md](references/memory.md)。

## 什么时候不该用

需求已经写清、只需要执行的任务，不要用它——只会多花你两轮确认。

## 安装

把仓库 clone 到 skills 目录，目录名用 `unblur`：

```bash
git clone https://github.com/StarGlance/unblur.git ~/.minimax/skills/unblur
```

Claude Code 换成 `~/.claude/skills/unblur`，Cursor 换成 `~/.cursor/skills/unblur`。也可以直接把仓库链接发给正在用的 AI，加一句「从这个仓库把 unblur 装到你的 skills 目录里」。

Codex CLI、DeepSeek Harness 等其他读取 `SKILL.md` 的宿主也能直接用这份文件，放进各自的 skill 目录即可。

无依赖、无脚本、无配置；核心逻辑在 `SKILL.md`，示例与记忆规则在 `references/`。

## 用法

> 厘清一下：我想给 App 做个从底部拖上来的面板，要像 iOS 那样跟手。

需求含糊、或者你本来就不在这个领域，也可以直接丢给它。

## 示例

按领域读一份，不要全读：

| 文件 | 场景 |
| --- | --- |
| `references/example-water.md` | 水面特效（技术 / 引擎选型） |
| `references/example-sheet.md` | 底部面板手势（交互设计） |
| `references/example-event.md` | 发布会策划（项目 / 预算） |
| `references/example-writing.md` | 内部培训大纲（文字产出，没有截图可拍） |
| `references/example-revise.md` | 复述被推翻的完整回合（负例） |
| `references/example-memory.md` | 记忆如何改变第二次的行为 |

这张表会持续扩充。

## 包结构

```
unblur/                      ← 仓库根 = 技能根
├── SKILL.md                 # 全部逻辑，无脚本、无依赖
├── references/
│   ├── example-water.md
│   ├── example-sheet.md
│   ├── example-event.md
│   ├── example-writing.md
│   ├── example-revise.md
│   ├── example-memory.md
│   └── memory.md            # 记忆规则全文
├── README.md
├── LICENSE
└── NOTICE
```

## 许可与致谢

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) © 2026 StarGlance，全文见 [LICENSE](LICENSE)。

思路改编自 [cursor/plugins](https://github.com/cursor/plugins) 的 pstack（poteto / Lauren Tan，MIT）。第三方版权与许可声明见 [NOTICE](NOTICE)。

---

# Unblur (English)

v1.0.0

A lightweight agent skill that turns a vague request into a plan someone can actually execute.

Who it's for: people working outside their field, people doing something for the first time, and consultants who cover many domains at once.

## It advises like a consultant — and gets to know you

It doesn't just tidy up what you said. It advises at every step: how to read the request, which terms to keep, which criterion to verify first, which step to start with — and the plan ends with a short consulting note: what to do first, the biggest risk, what not to do, and what it will take.

It also gets to know you: one case archived per finished project, and projects of the same kind merge into one thicker case instead of piling up near-duplicate files. The profile purifies itself — merging duplicates, dropping entries a newer preference has overturned, retiring anything unseen for 180 days.

The library keeps growing: we'll keep adding new high-quality cases, all on the same seven-block skeleton.

## What you can't articulate, it works out for you

Give it one line — "I want a dashboard of our data" — and you get back a plan someone else can follow to the end: what to build, what counts as done, why each step exists, and where the evidence is.

Concretely:

- **Restatement**: ≤300 characters on the problem you're really solving, plus the assumptions it filled in, each marked with whether it would change the scope, the acceptance criteria, or the deliverable.
- **Domain rewrite**: 3–8 verifiable terms from the field, each with a one-line gloss and a source, then the request rewritten in those terms. No source? It says "industry slang" — never invents terms to hit the count.
- **Acceptance table**: A1…An, each checkable, with a numeric threshold and one kind of evidence. No adjectives — "fast" becomes "first screen < 1s".
- **Breakdown table**: work backwards from the goal, keep only necessary steps, and state each one's necessity, dependency, and which criterion it produces. Then find a cheaper alternative for every step.
- **Write-up**: `方案-<short-name>.md` (restatement / domain terms / acceptance / breakdown / assumptions / out of scope / a 3–5 item consulting note) plus a matching evidence folder, files named `A<n>-<src|doc|op>.<ext>`.

There are exactly two stops: confirming the restatement and claiming the terminology. Everything else runs to completion, with gaps filled as explicit assumptions instead of questions.

The payoff is less rework: the vaguer the request, the more it saves.

## It remembers you

What's actually stored, where it lives, and how to delete it — when a project is done it asks once whether to archive; nothing is written unless you agree, and a refusal means it won't ask again for that project.

- **What it keeps**: preferences you stated explicitly (stops, granularity, terminology language) with your own words, plus the retrospective skeleton of finished projects (the original request, what was overturned, the new acceptance criteria, the reusable breakdown). Inferences the model made are never written.
- **Where**: a global profile at `~/.unblur/profile.md` (Windows `%USERPROFILE%\.unblur\profile.md`) and project cases under `<project>/.unblur/cases/`. Local only, never inside the skill directory, so upgrades don't overwrite it.
- **How to delete**: delete the file, or just say "drop that one" — a deleted entry is not written back.
- **What it can't do**: memory may only adjust granularity, stops, terminology density and language. It cannot reorder the five steps or loosen "acceptance must be checkable". `SKILL.md` wins any conflict.

Full rules: [references/memory.md](references/memory.md).

## When not to use it

If the request is already clear and only needs execution, don't — it costs you two rounds of confirmation for nothing.

## Install

Clone the repository into your skills directory, named `unblur`:

```bash
git clone https://github.com/StarGlance/unblur.git ~/.minimax/skills/unblur
```

For Claude Code use `~/.claude/skills/unblur`; for Cursor use `~/.cursor/skills/unblur`. Or send the repository link to the AI you're using with: "Install unblur from this repository into your skills directory."

Codex CLI, DeepSeek Harness and any other host that reads `SKILL.md` can use the same files — drop them into that host's skills directory.

No dependencies, no scripts, no configuration; the core logic lives in `SKILL.md`, with examples and memory rules under `references/`.

## Usage

> Clarify this: I want a bottom sheet in our app that drags up and feels like iOS.

Vague requests, or ones from a field you don't work in, can be handed to it directly.

## Examples

Read one for your domain, not all of them:

| File | Scenario |
| --- | --- |
| `references/example-water.md` | Water rendering (technical / engine choice) |
| `references/example-sheet.md` | Bottom sheet gesture (interaction design) |
| `references/example-event.md` | Product launch event (project / budget) |
| `references/example-writing.md` | Internal training outline (writing, no screenshots) |
| `references/example-revise.md` | A full round where the restatement was overturned |
| `references/example-memory.md` | How memory changes the second run |

This table keeps growing.

## Package layout

```
unblur/                      ← repo root = skill root
├── SKILL.md                 # all the logic, no scripts, no dependencies
├── references/
│   ├── example-water.md
│   ├── example-sheet.md
│   ├── example-event.md
│   ├── example-writing.md
│   ├── example-revise.md
│   ├── example-memory.md
│   └── memory.md            # full memory rules
├── README.md
├── LICENSE
└── NOTICE
```

## License & credit

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) © 2026 StarGlance. Full text in [LICENSE](LICENSE).

Adapted from ideas in [cursor/plugins](https://github.com/cursor/plugins)'s pstack (poteto / Lauren Tan, MIT). Third-party copyright and license notices are in [NOTICE](NOTICE).
