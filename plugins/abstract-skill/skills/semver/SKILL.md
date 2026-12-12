---
name: semver
description: >-
  依据 SemVer 2.0.0 判断、递增和校验语义化版本。用于分析变更兼容性、选择 major/minor/patch 升级、处理 0.x、预发布版与构建元数据、校验版本号、比较版本优先级，以及生成发布说明或版本标签。触发：SemVer、语义化版本、版本号、升级版本、发布版本、major/minor/patch、pre-release、build metadata、v1.2.3。
license: CC-BY-3.0
metadata:
  version: "1.0.0"
  allowed-tools: [Read, Write, Edit, Glob, Grep]
---

# SemVer

依据[语义化版本 2.0.0](https://semver.org/lang/zh-CN/)判断和递增版本号。版本号必须传达公共 API 的兼容性，而不是只反映开发进度。

## 开始前

- 确认当前版本、版本标签和公共 API 边界。检查代码导出、类型、协议、配置格式、命令行接口、文件格式，以及文档中承诺稳定的行为。
- 用户只要求分析、校验或比较版本时，输出结论和依据，不修改文件。用户要求更新版本时，优先使用项目已有的版本管理、changelog 和发布工具，避免手工改动生成文件。
- SemVer 的前提是项目拥有定义精确、完整的公共 API。如果项目没有定义公共 API，明确指出这一前提，不要凭空承诺兼容性。
- 包管理器的依赖范围语法（例如 `^1.2.3`、`~1.2.3`）不是 SemVer 版本号本身，由各包管理器自行定义。

## 工作流程

1. **确认当前版本**：读取项目清单、标签或发布记录。区分版本值和标签名：`v1.2.3` 是常见标签名，但 SemVer 版本值是 `1.2.3`。
2. **确认公共 API**：列出本次变更涉及的稳定接口和行为承诺。
3. **分类变更**：逐项判断是不兼容修改、兼容新功能、弃用、兼容修复，还是不影响公共 API 的内部改动。
4. **选择升级级别**：按最高影响级别选择 `MAJOR`、`MINOR` 或 `PATCH`，并归零更低位。
5. **处理扩展信息**：需要预发布时添加 `-<标识符>`；需要构建元数据时添加 `+<标识符>`。
6. **校验目标版本**：确认格式合法、优先级正确，并检查是否复用了已发布版本。
7. **说明影响**：列出兼容性影响、迁移要求和发布说明要点。

## 快速升版表

适用于 `1.0.0` 及以上的稳定版本：

| 变更类型 | 递增 | 同时归零 |
| :--- | :--- | :--- |
| 公共 API 的不兼容修改 | `MAJOR` | `MINOR`、`PATCH` |
| 向下兼容的新功能，或公共 API 被标记为弃用 | `MINOR` | `PATCH` |
| 向下兼容的问题修正 | `PATCH` | 无 |

`0.y.z` 表示公共 API 尚不稳定，先遵循项目既定策略；没有策略时，不要虚构兼容承诺，并在结果中说明假设。详见 [`references/versioning-rules.md`](references/versioning-rules.md)。

## 输出格式

执行升版任务时，按以下结构给出结果：

```text
当前版本：
目标版本：
升级级别：
变更依据：
兼容性影响：
迁移或发布说明：
校验结果：
```

如果结论是“无需升版”，明确说明原因，例如变更仅涉及内部实现且未改变公共 API。

## 参考文件

- [`references/versioning-rules.md`](references/versioning-rules.md)：核心规则、升级决策、`0.x` 策略和完整工作流程。
- [`references/precedence.md`](references/precedence.md)：先行版本号、构建信息和版本优先级。
- [`references/validation.md`](references/validation.md)：官方推荐正则、合法与不合法示例、校验清单。

## 来源

本技能依据 [SemVer 2.0.0 简体中文规范](https://semver.org/lang/zh-CN/)整理。原规范由 Tom Preston-Werner 建立，采用 [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) 许可。
