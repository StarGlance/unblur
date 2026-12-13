# Changelog

## v2.0.0（2026-12-14）

大换血重构。聚焦：不熟悉领域，把一句模糊需求变成清晰、专业、可验收的方案——越用越懂你。

- **两轮停点确认**：第 1 轮 ≤300 字复述"你真正想要的结果"；第 2 轮 3–8 个可查证专业术语 + ≤500 字专业复述，两次都停下等你确认
- **停点代码级强制**：新增 `script/stop_gate.py`，确认码 + 退出码 2 拦截，想跳步跳不过去
- **示例重塑**：三份交互式实样 `s-example-water / sheet / revise`（完整思维链 + 唯一最终方案），启动默认读取
- **记忆库改版**：case 按 example 骨架存入 `<项目>/.unblur/cases/`
- **SKILL.md 精简一半**：调用即走完全部流程，入口零判断
- **示例裁剪**：删除 event / writing / memory 三份旧示例

## v1.0.0（2026-12-13）

首个发布版本。

- 五步流程：复述 → 术语重写 → 验收清单 → 拆解 → 成文
- 六份示例（water / sheet / event / writing / revise / memory）与初版记忆库
- 中英双语 README，Codex / DeepSeek Harness 兼容说明
