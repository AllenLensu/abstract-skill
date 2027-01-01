---
name: unslop-ui
description: 用于 AI 编程中的前端 UI 设计、实现和走查：用户要求去掉界面的 AI 味 / AI slop / 廉价感，或要求按「How to unslop your UI」检查、审查、修改页面、组件、落地页、后台界面时使用。按 gokhan（@gkurttech）五部分视频整理的 50 条规则逐项检查，指出问题并给出修改。普通的前端问答、与界面观感无关的代码问题不触发。
---

# unslop-ui：去掉界面的 AI 味

改编整理自 gokhan（@gkurttech）在 X 上发布的系列视频《How to unslop your UI》Part 1–5。规则标题为原视频画面文字；修正做法根据视频中的前后对比演示整理。

## 使用原则

- 这些规则不是死规定。作者本人在评论区说过：规则不应被盲目遵守，有些做法在合适场景下没问题；关键是界面要体现开发者的意图。规则针对的是 AI 自动驾驶式生成、开发者没有检查观感的情况。
- 判断标准是「是否被过度使用、是否缺少意图」，不是「出现即错误」。作者也说过：「We call it slop when it's overused.」
- 先理解页面要完成什么任务，再删减和调整；不要为了满足清单而破坏可用的设计。
- 没有真实数据时不要编造数字、客户评价或图片内容；用占位说明或真实内容替代。

## 工作流程

1. 明确范围：哪些页面、组件、状态（加载、空、错误、悬停）需要检查。
2. 逐部分过下面 50 条规则，记录命中的条目、位置和证据。
3. 按影响排序：先处理最显眼的 AI 特征（作者说前几部分放的是最强的信号），再处理细节。
4. 修改时一次处理一类问题，保留产品本身的内容和品牌意图。
5. 修改后用文末自查清单复查，并说明哪些规则是有意保留的例外及原因。

## Part 1

1. **No colored left borders**：卡片或圆角元素左侧的彩色竖边是常见 AI 特征。去掉彩色左边线，用留白、分隔线或字重区分条目。（作者说明：这里指卡片或圆角元素上的左边线，表格行的边框本身没问题。）
2. **Delete extra text**：删掉标题下、字段下、按钮下重复解释界面的说明文字。标签和控件本身能说明用途时，不再加一段解释。
3. **Never nest modals**：不要在弹窗里再开弹窗。把后续步骤放进同一个弹窗、改为页面内区域，或用独立页面。
4. **Write plain copy**：把「Your files, finally free」「Let's go!」这类广告腔换成直白的功能名称，如「Files」「Upload files」「Backups」。
5. **Critique it, then delete more**：审视页面后继续删。欢迎语、无意义的统计卡、装饰性标签，如果对当前任务没有帮助就删掉，让主要内容直接出现。
6. **Badges are for exceptions**：不要给每一行状态都加彩色徽章。普通状态用纯文字，只给需要注意的例外状态（如 Delayed）保留徽章。
7. **No layout shift**：图片、异步内容加载前预留尺寸，避免加载完成后把周围内容推开。
8. **Make the full row clickable**：列表行本身可点击，不要在每行放一个「View」按钮；可以在行尾保留一个箭头作为提示。
9. **Study real apps**：布局拿不准时，参照成熟应用里同类页面（如结账页）的常见结构，不要自创别扭的排列。
10. **Use one skeleton**：加载态使用与最终内容结构一致的骨架屏，不用与内容无关的进度条代替。

## Part 2

1. **No glows or gradients**：去掉紫粉渐变、光晕和渐变按钮。用纯色背景和实心按钮。
2. **Emoji are not icons**：导航和列表里不用 emoji 当图标，换成一套风格统一的图标。
3. **No fake live dots**：不要给并非实时的内容加绿色圆点或「Live」标记。只有真正的实时状态才显示状态点。
4. **No eyebrow labels**：删掉大标题上方那行小号大写的眉标（eyebrow），如「POTTERY, REIMAGINED」。
5. **Fix your scrollbar**：不要在卡片内部再套一个滚动区。让内容自然展开，或交给页面滚动。
6. **Buttons name the action**：按钮写具体动作，如「Send invite」「Create term」，不写笼统的「Submit」。
7. **Use fewer font sizes**：减少字号种类，建立少量、清晰的字号层级。
8. **Avoid unusual characters**：去掉「¶」「§」这类装饰性符号。
9. **Don't invent numbers**：不要放「9,961+ happy customers」「99.5% uptime」这类没有来源的统计。改为展示真实的产品内容或真实数据。
10. **Reuse components**：同一类操作使用同一种控件。不要在一组设置里混用开关、复选框、下拉和分段按钮。

## Part 3

1. **Don't draw your photos**：不要用渐变加圆形拼出来的「假照片」当图片。使用真实图片；没有图片时用明确的占位，不伪装成照片。
2. **Never use the sparkles icon**：AI 功能不用闪光（sparkles）图标。用文字按钮或更贴切的图标。（作者说明：闪光图标是一种偷懒的 AI 形象，和粉色渐变一样已与 AI slop 关联。）
3. **Write dates and numbers one way**：同一界面里日期只用一种写法，金额只用一种写法（货币符号位置、小数位、千分位一致）。
4. **Use color only for meaning**：图标和文字不要为了好看而各配一种颜色。默认用中性色，只在颜色表达状态或含义时使用。
5. **Highlight rows on hover**：可交互的列表行在鼠标悬停时给出高亮反馈。
6. **One primary button**：一个区域只保留一个主按钮，其余操作降为次要按钮样式。
7. **Delete AI words**：删掉「Seamlessly」「Unlock effortless」这类 AI 常用的空泛词，改成直接说明功能做什么。
8. **Use fewer borders**：减少层层嵌套的边框和格子，用留白和少量分隔线组织内容。
9. **Keep every page the same width**：同一应用的各个页面使用一致的内容宽度，切换页面时版面不跳动。
10. **Align everything exactly**：标签、输入框、按钮的边缘对齐到同一条线。

## Part 4

1. **Make it feel like one app**：各页面使用同一套导航（项目、顺序、位置一致）和同一种按钮样式，不要每页一套。
2. **No toast for the obvious**：开关切换这类结果显而易见的操作，不再弹「Saved」提示；控件自身的状态就是反馈。
3. **Say what went wrong**：错误提示不要写「Oops! Something went wrong」。写清楚出了什么问题、用户接下来该做什么，按钮写对应动作（如「Change card」）。
4. **Line up your numbers**：同一列的金额、数量右对齐，让位数和小数点对齐，便于比较。
5. **No arrows on buttons**：按钮文字后不加「→」。
6. **Use words customers know**：把内部代号和技术术语换成用户认识的说法，如「Unit-01」改为「Living room vacuum」，「DISCONNECTED」改为「Unplugged」，「04:59」改为「5 minutes left」。
7. **No grid backgrounds**：去掉方格纸式的网格背景，使用纯色或有意图的背景。
8. **Stop fading everything in**：不要让页面内容逐块淡入，直接显示内容。
9. **Number only real steps**：只有真正有先后顺序的步骤才编号。并列的理由、特点不要标成 01、02、03。
10. **Match nested corners**：嵌套元素的圆角要相互匹配，避免外层卡片、内部图片和按钮的圆角看起来不协调。（视频只演示了匹配后的效果，没有给出计算公式。）

## Part 5

1. **One strong visual anchor**：页面需要一个明确的视觉重心，例如一张大幅主图，而不是一屏平均分布的文字。
2. **Beige is the new AI slop**：米色背景配米色卡片已经成为新的 AI 默认风格。选择与产品相关、有辨识度的配色。（作者在评论区提到，橙色强调色或奶油色背景近来更像 AI 特征。）
3. **Keep filters in the URL**：筛选、排序等状态写入 URL 查询参数，刷新、分享、后退时能还原。
4. **No separator characters**：不要用「·」「|」把多项信息串成一行。改成分列对齐，或分行展示。
5. **Don't squeeze text**：选项文字较多时，不要挤进分段按钮。改为每项一行，配说明和下拉或单选。
6. **Put controls next to what they change**：操作按钮放在它修改的那一项旁边，不要把所有操作集中到远处的「Quick actions」。
7. **Skip the greeting**：去掉「Good morning, Dave! 👋」这类问候和「Here's what's happening today.」，直接展示用户要看的内容。
8. **Group related things**：相关字段归为一组（如 Traveler、Passport），组内间距一致，组间间距更大。
9. **Change the default font and icons**：不要直接沿用默认字体和通用图标库的默认样式，选择与产品气质相符的字体和图标。
10. **Show logos, skip the names**：展示第三方应用或品牌时，用 logo 网格代替「名称 + 箭头」的列表（前提是 logo 本身可识别）。

## 自查清单

- [ ] 没有卡片左侧彩色竖边、紫粉渐变、光晕、网格背景、米色默认配色
- [ ] 没有 emoji 图标、闪光图标、假实时圆点、按钮箭头、¶ / § / · / | 等装饰字符
- [ ] 没有眉标、问候语、广告腔文案、Seamlessly 一类 AI 词、解释界面本身的多余文字
- [ ] 没有编造的统计数字、渐变拼出的假图片
- [ ] 弹窗不嵌套；一个区域只有一个主按钮；同类控件样式一致
- [ ] 徽章只用于例外；颜色只用于表达含义
- [ ] 日期、金额写法统一；数字列右对齐；边缘对齐；各页宽度一致；嵌套圆角匹配
- [ ] 列表整行可点；悬停有反馈；加载用同结构骨架屏；图片预留空间不跳动
- [ ] 错误提示说明原因和下一步；显而易见的操作不弹 toast
- [ ] 按钮写明动作；用词是用户认识的说法
- [ ] 导航在各页一致；筛选状态保存在 URL；操作按钮靠近它修改的内容
- [ ] 页面有一个视觉重心；字体和图标不是默认样式；品牌展示优先用 logo
- [ ] 有意保留的例外已说明原因

## 来源与归属

改编整理自公开分享，并注明出处。原作者未在帖子中声明开源许可，本技能不标注 MIT 或其他许可证。

- 作者：gokhan（@gkurttech），https://x.com/gkurttech
- Part 1：https://x.com/gkurttech/status/2136014514784989589 （2026-12-24）
- Part 2：https://x.com/gkurttech/status/2136422260567314558 （2026-12-25）
- Part 3：https://x.com/gkurttech/status/2137095387035128179 （2026-12-27）
- Part 4：https://x.com/gkurttech/status/2137453999968153607 （2026-12-28）
- Part 5：https://x.com/gkurttech/status/2137800281685471526 （2026-12-29）
