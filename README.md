# abstract-skill

<img src="plugins/abstract-skill/assets/icon.png" alt="abstract-skill" width="128">

个人 skill 插件市场，当前版本 1.0.16，用来在多台电脑上同步自己的技能。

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
| [`a11y-debugging`](plugins/abstract-skill/skills/a11y-debugging) | 用 Chrome DevTools MCP 调试页面无障碍。触发：a11y debugging、无障碍调试、检查 ARIA、键盘导航、tap targets、color contrast。**许可**：BSD-3-Clause（见技能内 LICENSE）。 |
| [`chrome-devtools`](plugins/abstract-skill/skills/chrome-devtools) | 用 Chrome DevTools MCP 调试网页、自动化浏览器并分析性能。触发：chrome-devtools、Chrome DevTools MCP、调试网页、浏览器自动化、检查网络请求。**许可**：BSD-3-Clause。 |
| [`chrome-devtools-cli`](plugins/abstract-skill/skills/chrome-devtools-cli) | 用 chrome-devtools CLI 在终端里自动化浏览器。触发：chrome-devtools-cli、chrome-devtools CLI、命令行调试 Chrome。**许可**：BSD-3-Clause。 |
| [`cookie-debugging`](plugins/abstract-skill/skills/cookie-debugging) | 用 Chrome DevTools MCP 调试 Cookie、会话与登录问题。触发：cookie debugging、调试 Cookie、401/403、SameSite、HttpOnly、cookie banner。**许可**：BSD-3-Clause。 |
| [`debug-optimize-lcp`](plugins/abstract-skill/skills/debug-optimize-lcp) | 用 Chrome DevTools MCP 调试并优化 LCP。触发：LCP、largest contentful paint、Core Web Vitals、CWV、页面加载慢。**许可**：BSD-3-Clause。 |
| [`inspect-in-devtools`](plugins/abstract-skill/skills/inspect-in-devtools) | 连接 Chrome DevTools UI，展示目标并处理评论。触发：inspect in DevTools、在 DevTools 里看、打开 DevTools、DevTools comments。**许可**：BSD-3-Clause。 |
| [`memory-leak-debugging`](plugins/abstract-skill/skills/memory-leak-debugging) | 用 Chrome DevTools MCP 诊断 JavaScript 内存泄漏。触发：memory leak debugging、内存泄漏、heap snapshot、OOM。**许可**：BSD-3-Clause。 |
| [`troubleshooting`](plugins/abstract-skill/skills/troubleshooting) | 排查 Chrome DevTools MCP 连接与启动问题。触发：chrome-devtools-mcp 连不上、troubleshooting、list_pages 失败、MCP 启动失败。**许可**：BSD-3-Clause。 |

Chrome DevTools 相关技能依赖插件内的 MCP 配置启动 `chrome-devtools-mcp@1.17.0`，需要本机 Node.js 与 Chrome。来源与 BSD-3-Clause 声明见 [`plugins/abstract-skill/THIRD_PARTY_NOTICES.md`](plugins/abstract-skill/THIRD_PARTY_NOTICES.md)。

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

本仓库原创框架、配置与原创技能采用 **MITNC-1.0**（`LicenseRef-MITNC-1.0`），属于 source-available 许可。全文见根目录 [`LICENSE`](LICENSE)。

导入的第三方技能与配置仍适用各自原许可，不因根 `LICENSE` 改写。Chrome DevTools MCP 的来源与 BSD-3-Clause 声明见 [`plugins/abstract-skill/THIRD_PARTY_NOTICES.md`](plugins/abstract-skill/THIRD_PARTY_NOTICES.md)。

| 导入内容 | 原许可 | 声明文件 |
| :--- | :--- | :--- |
| [`grill-me`](plugins/abstract-skill/skills/grill-me) | MIT | [`LICENSE`](plugins/abstract-skill/skills/grill-me/LICENSE) |
| [`session-handoff`](plugins/abstract-skill/skills/session-handoff) | MIT | [`LICENSE`](plugins/abstract-skill/skills/session-handoff/LICENSE) |
| [`lieflat-less-ai-tone`](plugins/abstract-skill/skills/lieflat-less-ai-tone) | MIT | [`LICENSE`](plugins/abstract-skill/skills/lieflat-less-ai-tone/LICENSE) |
| [`motion-web`](plugins/abstract-skill/skills/motion-web) | CC BY-NC 4.0 | [`LICENSE`](plugins/abstract-skill/skills/motion-web/LICENSE) |
| [`renwei-writing`](plugins/abstract-skill/skills/renwei-writing) | 双许可：个人/教育/开源免费；闭源或付费交付需商用许可 | [`LICENSE.md`](plugins/abstract-skill/skills/renwei-writing/LICENSE.md) |
| [`nothing-design`](plugins/abstract-skill/skills/nothing-design) | MIT | 技能目录目前无 LICENSE 文件；上游 [dominikmartn/nothing-design-skill](https://github.com/dominikmartn/nothing-design-skill) |
| [`stop-that-shit`](plugins/abstract-skill/skills/stop-that-shit) | MIT | 技能目录目前无 LICENSE 文件；上游 [lennney/stop-that-shit](https://github.com/lennney/stop-that-shit) |
| Chrome DevTools MCP 技能与 MCP 配置：[`a11y-debugging`](plugins/abstract-skill/skills/a11y-debugging)、[`chrome-devtools`](plugins/abstract-skill/skills/chrome-devtools)、[`chrome-devtools-cli`](plugins/abstract-skill/skills/chrome-devtools-cli)、[`cookie-debugging`](plugins/abstract-skill/skills/cookie-debugging)、[`debug-optimize-lcp`](plugins/abstract-skill/skills/debug-optimize-lcp)、[`inspect-in-devtools`](plugins/abstract-skill/skills/inspect-in-devtools)、[`memory-leak-debugging`](plugins/abstract-skill/skills/memory-leak-debugging)、[`troubleshooting`](plugins/abstract-skill/skills/troubleshooting) | BSD-3-Clause | 各技能目录 `LICENSE`、[`LICENSE.chrome-devtools-mcp`](plugins/abstract-skill/LICENSE.chrome-devtools-mcp)、[`THIRD_PARTY_NOTICES.md`](plugins/abstract-skill/THIRD_PARTY_NOTICES.md) |

[`semver`](plugins/abstract-skill/skills/semver) 为本仓库原创技能，整理自 [SemVer 2.0.0](https://semver.org/lang/zh-CN/) 规范；该规范采用 [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)。
