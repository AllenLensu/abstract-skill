# abstract-skill

<img src="plugins/abstract-skill/assets/icon.png" alt="abstract-skill" width="128">

个人 skill 插件市场，当前版本 1.0.20，用来在多台电脑上同步自己的技能。

## About

这是给自己用的 skill 插件市场，方便在 Cursor、OpenAI Codex、Google Antigravity 和 Claude Code 之间安装同一套技能。

## Skills

| Skill | 说明 |
| :--- | :--- |
| [`abstract-skill-selftest`](plugins/abstract-skill/skills/abstract-skill-selftest) | 仅当明确输入「abstract-skill 自检」时使用，用于确认插件已加载。应只回复 `abstract-skill OK`。其他问题不要触发。 |
| [`grill-me`](plugins/abstract-skill/skills/grill-me) | 通过分轮追问检验计划、设计或决策，澄清假设、依赖和取舍。触发：grill me、拷问方案、深挖想法或做决策压力测试。 |
| [`session-handoff`](plugins/abstract-skill/skills/session-handoff) | 把当前对话整理成交接文档，供下一个智能体接着做。触发：hand this off、handoff doc、交接、写份 handoff、给下一个会话做摘要、先停在这里、明天再继续。 |
| [`lieflat-less-ai-tone`](plugins/abstract-skill/skills/lieflat-less-ai-tone) | 清理中文成稿中的 AI 味与模板腔。触发：去 AI 味、降低 AI 感、less AI tone、remove AI taste、de-AI、做成稿清理。 |
| [`ui-motion-continuity`](plugins/abstract-skill/skills/ui-motion-continuity) | 诊断并改造界面连续性动画。触发：界面连续性动画改造、连续过渡、共享元素转场、shared element transition、UI motion continuity。 |
| [`accessibility-review`](plugins/abstract-skill/skills/accessibility-review) | 按 WCAG 2.1 AA 审查设计稿或页面无障碍。触发：无障碍审查、审查无障碍、检查无障碍、audit accessibility、check a11y、is this accessible?。 |
| [`design-critique`](plugins/abstract-skill/skills/design-critique) | 从易用性、信息层级和一致性做结构化设计点评。触发：设计点评、评审这个设计、点评这个原型图、review this design、critique this mockup。 |
| [`renwei-writing`](plugins/abstract-skill/skills/renwei-writing) | 打磨润色时保住人味儿。触发：人味儿写作、打磨文案、润色、帮我改、polish this writing、humanize this text。**双许可**：个人/教育/开源免费；闭源或付费交付需商用许可（见技能内 LICENSE.md）。 |
| [`stop-that-shit`](plugins/abstract-skill/skills/stop-that-shit) | 完成该完成的活，拦住臆测性防御和范围蔓延。触发：Stop That Shit、别乱加戏、别过度设计、别扩范围。 |
| [`nothing-design`](plugins/abstract-skill/skills/nothing-design) | 仅在明确要求时应用 Nothing 设计系统。触发：Nothing style、Nothing design、/nothing-design、Nothing 风格、Nothing 设计、应用 Nothing 设计系统。 |
| [`motion-web`](plugins/abstract-skill/skills/motion-web) | 以动效为先的创意建站与交互编排。触发：motion-web、motion first、animated landing、动效网页、动效建站、高手感动效。**许可**：CC BY-NC 4.0（署名 feitangyuan；非商用；见技能内 LICENSE）。 |
| [`semver`](plugins/abstract-skill/skills/semver) | 按 SemVer 2.0.0 判断、递增和校验语义化版本。触发：SemVer、语义化版本、版本号、升级版本、发布版本、major/minor/patch、预发布版、build metadata。 |
| [`bro`](plugins/abstract-skill/skills/bro) | 把上一条消息改写成更简单、没有术语的人话。触发：bro、/bro、说人话、用人话再说一遍、别用术语、讲简单点、plain language。 |
| [`unslop-ui`](plugins/abstract-skill/skills/unslop-ui) | 按 50 条规则检查并去掉界面的 AI 味。触发：去掉 AI 味、AI slop、廉价感、How to unslop your UI。改编整理自 gokhan @gkurttech 的公开分享：[Part 1](https://x.com/gkurttech/status/2136014514784989589)、[Part 2](https://x.com/gkurttech/status/2136422260567314558)、[Part 3](https://x.com/gkurttech/status/2137095387035128179)、[Part 4](https://x.com/gkurttech/status/2137453999968153607)、[Part 5](https://x.com/gkurttech/status/2137800281685471526)。 |
| [`spring-react`](plugins/abstract-skill/skills/spring-react) | 按黑白灰分层与真实弹簧规范实现 React 微动效界面。触发：spring-react、弹簧微动效、训记风格、按压回弹、共享胶囊、数字滚轮。总结自 @yu1dot（三个公开 X 演示视频），暂按非商用转载。原视频未声明开源许可，组件描述按公开画面整理。并结合「训记」实践：[视频 1](https://x.com/yu1dot/status/2132309618462253399)、[视频 2](https://x.com/yu1dot/status/2134943666712215693)、[视频 3](https://x.com/yu1dot/status/2133154711440392655)。 |

## Installation

### Codex

```powershell
codex plugin marketplace add AllenLensu/abstract-skill
codex plugin add abstract-skill@abstract-skill
```

如果 GitHub HTTPS 连不上（本机曾出现 `github.com:443` 失败），改用 SSH：

```powershell
codex plugin marketplace add git@github.com:AllenLensu/abstract-skill.git
codex plugin add abstract-skill@abstract-skill
```

更新已添加的市场：

```powershell
codex plugin marketplace upgrade abstract-skill
```

若 upgrade 没有把已装插件升到新版本，先卸再装：

```powershell
codex plugin remove abstract-skill@abstract-skill
codex plugin add abstract-skill@abstract-skill
```

### Antigravity

插件在仓库子目录，需要带上插件路径，不能只写仓库根 URL：

```powershell
agy plugin install https://github.com/AllenLensu/abstract-skill/tree/main/plugins/abstract-skill
```

若没有覆盖升级，先卸载再安装：

```powershell
agy plugin uninstall abstract-skill
agy plugin install https://github.com/AllenLensu/abstract-skill/tree/main/plugins/abstract-skill
```

也可安装本地目录：

```powershell
agy plugin install C:\Users\lensu\OneDrive\Project\abstract-skill\plugins\abstract-skill
```

### Claude Code

在 Claude Code 里添加市场并安装：

```
/plugin marketplace add AllenLensu/abstract-skill
/plugin install abstract-skill@abstract-skill
```

也可使用等价 CLI：

```
claude plugin marketplace add AllenLensu/abstract-skill
claude plugin install abstract-skill@abstract-skill
```
### Cursor
目前已验证的方式是在界面里导入：

1. 打开 Cursor，进入 Customize
2. 选择 From GitHub Repository
3. 填入：`https://github.com/AllenLensu/abstract-skill`
4. 安装 `abstract-skill` 插件（用户范围即可）
5. 如有需要，执行 Developer: Reload Window

本地临时验证可以把 `plugins/abstract-skill` **复制**（不要用指向仓库外的符号链接）到 `~/.cursor/plugins/local/abstract-skill`，然后 Reload Window。

## 验收

安装成功后，在对话里明确输入「abstract-skill 自检」，应得到：`abstract-skill OK`。

## License

本仓库原创框架、配置与原创技能采用 **MITNC-1.1**（`LicenseRef-MITNC-1.1`），属于 source-available 许可。全文见根目录 [`LICENSE`](LICENSE)。

导入的第三方技能仍适用各自原许可，不因根 `LICENSE` 改写。完整第三方清单见 [`plugins/abstract-skill/THIRD_PARTY_NOTICES.md`](plugins/abstract-skill/THIRD_PARTY_NOTICES.md)。

| 导入内容 | 原许可 | 声明文件 |
| :--- | :--- | :--- |
| [`grill-me`](plugins/abstract-skill/skills/grill-me) | MIT | [`LICENSE`](plugins/abstract-skill/skills/grill-me/LICENSE) |
| [`session-handoff`](plugins/abstract-skill/skills/session-handoff) | MIT | [`LICENSE`](plugins/abstract-skill/skills/session-handoff/LICENSE) |
| [`lieflat-less-ai-tone`](plugins/abstract-skill/skills/lieflat-less-ai-tone) | MIT | [`LICENSE`](plugins/abstract-skill/skills/lieflat-less-ai-tone/LICENSE) |
| [`motion-web`](plugins/abstract-skill/skills/motion-web) | CC BY-NC 4.0 | [`LICENSE`](plugins/abstract-skill/skills/motion-web/LICENSE) |
| [`renwei-writing`](plugins/abstract-skill/skills/renwei-writing) | 双许可：个人/教育/开源免费；闭源或付费交付需商用许可 | [`LICENSE.md`](plugins/abstract-skill/skills/renwei-writing/LICENSE.md) |
| [`nothing-design`](plugins/abstract-skill/skills/nothing-design) | MIT | 技能目录目前无 LICENSE 文件；上游 [dominikmartn/nothing-design-skill](https://github.com/dominikmartn/nothing-design-skill) |
| [`stop-that-shit`](plugins/abstract-skill/skills/stop-that-shit) | MIT | 技能目录目前无 LICENSE 文件；上游 [lennney/stop-that-shit](https://github.com/lennney/stop-that-shit) |
| [`bro`](plugins/abstract-skill/skills/bro) | MIT | [`LICENSE`](plugins/abstract-skill/skills/bro/LICENSE)；上游 [cursor/plugins pstack](https://github.com/cursor/plugins/tree/main/pstack/skills/bro)，作者 Lauren Tan |

[`semver`](plugins/abstract-skill/skills/semver) 为本仓库原创技能，整理自 [SemVer 2.0.0](https://semver.org/lang/zh-CN/) 规范；该规范采用 [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)。
