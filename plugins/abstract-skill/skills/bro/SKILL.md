---
name: bro
description: "把上一条消息改写成更简单、更短、没有术语的人话。仅当用户明确说 bro、/bro、说人话、用人话再说一遍、别用术语、讲简单点、plain language、restate in plain language 时使用；普通问答和直接执行任务不要自动触发。"
license: MIT
disable-model-invocation: true
---

# Bro

把上一条消息改写成更简单、更短、像人说话的表述，去掉术语。

Restate your last message. Stop using jargon and speak coherently. State it more simply and concisely, like one human talking to another.

## 来源

改编自 [cursor/plugins 的 pstack bro](https://github.com/cursor/plugins/tree/main/pstack/skills/bro)，插件 pstack `0.15.51`，技能最近提交 `99559f2f52047978602ef365589275831e76af07`。原作采用 MIT 许可，作者 Lauren Tan，见 [LICENSE](LICENSE)。本地适配仅将触发描述改为中文、补充 `license: MIT` 与来源说明，并保留上游 `disable-model-invocation: true`；正文指令未改。
