# 厘清 · Unblur

v2.0.0

**你不是这个领域的专家，也能拿到专家级的方案。**

Unblur 是一个轻量 agent skill：你丢进一句模糊的、甚至自己都还没想清楚的需求，它替你跨过不熟悉的领域——查证专业术语、写死验收阈值、倒推执行步骤——交回一份清晰、专业、能直接执行的方案。做什么、做到什么算合格、每一步为什么存在、证据在哪，全都有据可查。

**而且它越用越懂你。**

每做完一个项目，它问你是否把案例存入记忆库：同类项目自动合并成一份更厚的案例，档案自我净化——合并重复、删被推翻的旧条、淘汰 180 天没再出现的条目；你的偏好（停点、粒度、术语语言）越积越准。第一次用，它是一位不懂你业务的咨询顾问；第十次用，它已经知道你要什么了。领域越陌生，它替你补的专业判断越多，省下的返工越多。

**案例库会一直长大。**

我们持续发布新版本，不断补充更多领域的优质案例，全部沿用同一套骨架——你只管升级，记忆和数据不受影响。

给谁用——不熟悉这个领域的人、第一次做某件事的人、一个人要覆盖多个领域的咨询顾问。

## 你说不清的，它替你想清楚

丢一句话进去，比如「我想要个能看数据的后台」，它交回来的是一份别人能照着做完的方案：做什么、做到什么算合格、每一步为什么存在、证据在哪。

具体到可检查的程度：

- **需求复述**：先用 ≤300 字说出你真正想要的结果，并列出它替你补的假设，每条注明错了会改范围、验收标准还是交付物。
- **专业术语复述**：取该领域 3–8 个可查证的专业术语，每个单独一句通俗解释并注明出处；再用这些术语把需求复述成 ≤500 字、专业表述，不夹解释。查不到出处就标「业内俗称」，不为凑数生造。
- **验收表**：拆成 A1…An，每条可判断、带数字阈值、绑一种证据。禁形容词——「快」要写成「首屏 < 1s」。
- **拆解表**：从目标倒推，只留必要步骤；每步写清必要性、依赖、产出哪条验收。写完再找一遍更省的替代。
- **成文**：产出 `方案-<简称>.md`（复述 / 专业需求 / 验收表 / 拆解表 / 假设表 / 不做 2–5 项 / 咨询建议 3–5 条）与同名证据夹，证据命名 `A<n>-<src|doc|op>.<ext>`。

全程只有两个固定停点：确认复述、认领术语。其余它连续做完，缺的信息自己补成假设，不让你先把需求想清楚。每一轮的回复开头展示一行思维链。

效果是少返工：需求越模糊、你越不熟这个领域，省下的返工越多。

## 两次停点是代码级强制的

两个停点不是靠自觉：会话开始它会在项目下跑 `script/stop_gate.py init` 建闸门，生成 `.unblur/gate.json` 状态文件，并打印一个本轮确认码。你确认复述、认领术语时，回复中需包含该确认码，它才分别记下 stop1 / stop2（附你的原话留痕）；进入下一步前要过 `require` 检查，没确认就退出码 2 拦截，验收、拆解、成文全部走不下去。注意：宿主需要能执行 Python 脚本。

## 它会记住你

档案里到底存什么、存在哪、怎么删——项目做完时它会问一次「要不要把这次案例存入记忆库」，你同意才写；拒绝，这个项目就不会再问。

- **记什么**：你明确说过的偏好（停点、粒度、术语语言），附你的原话片段；已完成项目按示例骨架（输入 → 三轮复述 → 验收清单 → 最终方案）存为 `example-<简称>.md`，重点留推翻点、新验收口径、可复用的拆解与思维链。模型自己推断的东西不写。
- **存在哪**：全局档案 `~/.unblur/profile.md`（Windows `%USERPROFILE%\.unblur\profile.md`），项目复盘 `<项目>/.unblur/cases/example-<简称>.md`。只存本机，不写进 skill 目录，升级或重装不会覆盖。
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

无依赖、无配置；核心逻辑在 `SKILL.md`，停点闸门脚本在 `script/stop_gate.py`，示例与记忆规则在 `references/`。

## 用法

> 厘清一下：我想给 App 做个从底部拖上来的面板，要像 iOS 那样跟手。

需求含糊、或者你本来就不在这个领域，也可以直接丢给它。

## 示例

按领域读一份，不要全读：

| 文件 | 场景 |
| --- | --- |
| `references/s-example-water.md` | 水面特效（技术 / 引擎选型） |
| `references/s-example-sheet.md` | 底部面板手势（交互设计） |
| `references/s-example-revise.md` | 复述被推翻的完整回合（负例） |

这张表会持续扩充。

## 包结构

```
unblur/                      ← 仓库根 = 技能根
├── SKILL.md                 # 全部逻辑
├── script/
│   └── stop_gate.py         # 停点闸门：代码级拦截，保证两次停点真实发生
├── references/
│   ├── s-example-water.md
│   ├── s-example-sheet.md
│   ├── s-example-revise.md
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

v2.0.0

**You don't have to be the expert to get an expert-grade plan.**

Unblur is a lightweight agent skill: hand it a vague request — one you can't fully articulate yet — and it crosses the unfamiliar field for you, verifying professional terms, hardening acceptance thresholds, working the steps backwards, and returning a clear, professional, directly executable plan. What to build, what counts as done, why each step exists, where the evidence is — all checkable.

**And it gets to know you.**

After each finished project it offers to store the case in the memory bank: same-kind cases merge into one thicker case, the profile purifies itself — merging duplicates, dropping overturned entries, retiring anything unseen for 180 days — and your preferences (stops, granularity, terminology language) sharpen with every run. The first time, it's a consultant who doesn't know you; the tenth time, it already does. The more unfamiliar the field, the more professional judgment it fills in, and the more rework you save.

**The case library keeps growing.**

We ship new versions regularly, adding high-quality cases across more domains, all on the same skeleton — upgrade freely; your memory and data stay untouched.

Who it's for: people working outside their field, people doing something for the first time, and consultants who cover many domains at once.

## What you can't articulate, it works out for you

Give it one line — "I want a dashboard of our data" — and you get back a plan someone else can follow to the end: what to build, what counts as done, why each step exists, and where the evidence is.

Concretely:

- **Restatement**: ≤300 characters on the result you actually want, plus the assumptions it filled in, each marked with whether it would change the scope, the acceptance criteria, or the deliverable.
- **Domain restatement**: 3–8 verifiable professional terms, each glossed in plain language with a source; then the request restated in those terms, ≤500 characters, professional register, no explanations inside. No source? It says "industry slang" — never invents terms to hit the count.
- **Acceptance table**: A1…An, each checkable, with a numeric threshold and one kind of evidence. No adjectives — "fast" becomes "first screen < 1s".
- **Breakdown table**: work backwards from the goal, keep only necessary steps, and state each one's necessity, dependency, and which criterion it produces. Then find a cheaper alternative for every step.
- **Write-up**: `方案-<short-name>.md` (restatement / domain terms / acceptance / breakdown / assumptions / out of scope / a 3–5 item consulting note) plus a matching evidence folder, files named `A<n>-<src|doc|op>.<ext>`.

There are exactly two stops: confirming the restatement and claiming the terminology. Everything else runs to completion, with gaps filled as explicit assumptions instead of questions. Each round's reply opens with a one-line chain of thought.

The payoff is less rework: the vaguer the request, the more it saves.

## The two stops are enforced in code

The stops are not left to goodwill: at session start it runs `script/stop_gate.py init`, creating `.unblur/gate.json` in your project and printing a per-session confirmation code. Your reply must include that code when you confirm the restatement or claim the terms; only then are stop1 / stop2 recorded (with your own words kept as evidence). `require` gates the next step and exits with code 2 — blocking acceptance, breakdown and write-up — unless both are confirmed. Note: the host must be able to run Python scripts.

## It remembers you

What's actually stored, where it lives, and how to delete it — when a project is done it asks once whether to store this case into the memory bank; nothing is written unless you agree, and a refusal means it won't ask again for that project.

- **What it keeps**: preferences you stated explicitly (stops, granularity, terminology language) with your own words; finished projects are stored as `example-<short-name>.md` on the same skeleton as the samples (input → three restatement rounds → acceptance list → final plan), keeping what was overturned, the new acceptance criteria, the reusable breakdown and chain of thought. Inferences the model made are never written.
- **Where**: a global profile at `~/.unblur/profile.md` (Windows `%USERPROFILE%\.unblur\profile.md`) and project cases under `<project>/.unblur/cases/example-<short-name>.md`. Local only, never inside the skill directory, so upgrades don't overwrite it.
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

No dependencies, no configuration; the core logic lives in `SKILL.md`, the stop-gate script in `script/stop_gate.py`, with examples and memory rules under `references/`.

## Usage

> Clarify this: I want a bottom sheet in our app that drags up and feels like iOS.

Vague requests, or ones from a field you don't work in, can be handed to it directly.

## Examples

Read one for your domain, not all of them:

| File | Scenario |
| --- | --- |
| `references/s-example-water.md` | Water rendering (technical / engine choice) |
| `references/s-example-sheet.md` | Bottom sheet gesture (interaction design) |
| `references/s-example-revise.md` | A full round where the restatement was overturned |

This table keeps growing.

## Package layout

```
unblur/                      ← repo root = skill root
├── SKILL.md                 # all the logic
├── script/
│   └── stop_gate.py         # stop gate: code-level enforcement of the two stops
├── references/
│   ├── s-example-water.md
│   ├── s-example-sheet.md
│   ├── s-example-revise.md
│   └── memory.md            # full memory rules
├── README.md
├── LICENSE
└── NOTICE
```

## License & credit

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) © 2026 StarGlance. Full text in [LICENSE](LICENSE).

Adapted from ideas in [cursor/plugins](https://github.com/cursor/plugins)'s pstack (poteto / Lauren Tan, MIT). Third-party copyright and license notices are in [NOTICE](NOTICE).
