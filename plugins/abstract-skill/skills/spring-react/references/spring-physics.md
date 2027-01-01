# React 弹簧动效实现指南

先读 [SKILL.md](../SKILL.md)。本文件给出 `motion/react` 的真实弹簧参数、可中断写法、共享胶囊、按压回弹、速度拉伸挤压、垂直翻滚数字、零依赖 CSS 超调贝塞尔降级，以及完整的 `prefers-reduced-motion` 模式。

训记落地时没有引入物理弹簧库，用超调贝塞尔近似：

- `cubic-bezier(.34, 1.4, .64, 1)`
- `cubic-bezier(.34, 1.56, .64, 1)`

spring-react 在 React 项目中默认使用真实物理弹簧。CSS 表留给轻量静态页和不能加依赖的运行时。

包名以项目已安装的为准：新项目用 `motion`，从 `motion/react` 导入。旧项目若仍是 `framer-motion`，API 同构，不要为了改名强行换包。

---

## 1. 按交互类型分档的弹簧参数

`type: "spring"` 时使用下表。同一控件的进入与返回用同一档，返回可把 damping 略加大 2–4，减少来回抖。

| 档位 | 用途 | stiffness | damping | mass |
| :--- | :--- | ---: | ---: | ---: |
| `press` | 按压缩小、抬起回弹过冲 | 520 | 28 | 0.7 |
| `snap` | 开关滑块、分页节点、小圆点 | 480 | 32 | 0.75 |
| `shared` | 共享胶囊、标签白块、分段滑块 | 420 | 34 | 0.85 |
| `expand` | 搜索展开、加号计数展开、抽屉高度 | 380 | 30 | 0.9 |
| `counter` | 数字垂直滚轮、KPI 弹出 | 500 | 36 | 0.7 |
| `soft` | 面板滑入、Toast、悬停上浮 | 320 | 32 | 1 |
| `pixel` | 像素迸发、星芒、准星（短、干脆） | 640 | 38 | 0.55 |

视频 1 偏强质量感：`expand` / `shared` 可把 mass 提到 1。视频 3 偏欠阻尼高弹性：`press` 的 damping 可降到 24–26，让抬起时更容易看到超过 100% 的回弹。不要把 damping 降到 18 以下，否则会抖多次，干扰连续点击。

```tsx
export const springs = {
  press: { type: "spring", stiffness: 520, damping: 28, mass: 0.7 },
  snap: { type: "spring", stiffness: 480, damping: 32, mass: 0.75 },
  shared: { type: "spring", stiffness: 420, damping: 34, mass: 0.85 },
  expand: { type: "spring", stiffness: 380, damping: 30, mass: 0.9 },
  counter: { type: "spring", stiffness: 500, damping: 36, mass: 0.7 },
  soft: { type: "spring", stiffness: 320, damping: 32, mass: 1 },
  pixel: { type: "spring", stiffness: 640, damping: 38, mass: 0.55 },
} as const;
```

CSS 近似（无弹簧库时）：

| 档位 | 曲线 | 时长 |
| :--- | :--- | :--- |
| 按压回弹、开关、分页 | `cubic-bezier(.34, 1.56, .64, 1)` | 280–420ms |
| 展开、共享胶囊、数字 | `cubic-bezier(.34, 1.4, .64, 1)` | 320–480ms |
| 面板、Toast | `cubic-bezier(.32, .72, 0, 1)` | 350–500ms |
| 减弱动态效果 | 无曲线 | 0–150ms 不透明度，或即时 |

---

## 2. 可中断性

弹簧从当前值与当前速度继续，这是默认优先真实弹簧的原因。实现时遵守：

- 用 `animate` 指向新目标，不要先 `set` 回起点再播。
- 连点加减时，数字滚轮以最新值为目标；中途反向则改方向 `custom`，从当前 `y` 接着走。
- 不要在动画期间 `pointer-events: none` 锁整页。只在必要时挡住重复提交，不挡住反向操作。
- 共享元素用稳定 `layoutId`，切换目标时让同一块滑向新位置。

```tsx
<motion.button
  type="button"
  whileTap={reduce ? undefined : { scale: 0.92 }}
  transition={springs.press}
  onClick={onNext}
/>
```

---

## 3. 共享胶囊 `layoutId`

标签白块、分段滑块、分页指示器、开关强调底，用同一 `layoutId` 在互斥位置间移动。外层包 `LayoutGroup`，避免跨组抢 ID。

```tsx
import { LayoutGroup, motion } from "motion/react";
import { springs } from "./springs";

function Segmented({ items, value, onChange, reduce }) {
  return (
    <LayoutGroup id="segmented-nav">
      <div role="tablist" className="track">
        {items.map((item) => {
          const selected = item.id === value;
          return (
            <button
              key={item.id}
              role="tab"
              aria-selected={selected}
              className="tab"
              onClick={() => onChange(item.id)}
            >
              {selected && (
                <motion.span
                  layoutId="segmented-pill"
                  className="pill"
                  transition={reduce ? { duration: 0 } : springs.shared}
                />
              )}
              <span className="label">{item.label}</span>
            </button>
          );
        })}
      </div>
    </LayoutGroup>
  );
}
```

要点：

- 胶囊放在按钮内部、文字下方，文字不跟着 `layout` 缩放变形。需要文字随胶囊走时，让文字保持独立不共享。
- 测宽：训记分段导航按实测滑块位置与宽度。`layoutId` 会处理这件事；若自绘滑块，用 `getBoundingClientRect` 相对轨道取值。CSS 降级用 `scaleX` 改视觉宽度时，基础宽度也用这次实测值，并按第 8 节补偿 `translateX`。
- 减弱模式：`transition={{ duration: 0 }}`，胶囊直接出现在新位置。

动态标签页的父容器宽度与白胶囊同步：

```tsx
<motion.div layout className="tab-rail" transition={springs.expand}>
  {tabs.map((tab) => (
    <Tab key={tab.id} tab={tab} active={tab.id === activeId} />
  ))}
  <button type="button" aria-label="新增标签">+</button>
</motion.div>
```

---

## 4. 按压回弹

视频 3 的普遍手感：pointer-down 缩小，pointer-up 弹簧回到 1 并轻微超过 100%。

```tsx
function Pressable({ reduce, children, ...props }) {
  return (
    <motion.button
      type="button"
      whileTap={reduce ? undefined : { scale: 0.94 }}
      transition={springs.press}
      {...props}
    >
      {children}
    </motion.button>
  );
}
```

- 大圆角箭头用 `scale: 0.92`；小胶囊用 `0.96`。
- 键盘激活没有 `whileTap` 时，在 `onKeyDown` 里短暂设 `scale`，`onKeyUp` 回到 1。
- 禁用态不缩小。

关注按钮在回弹的同时切换形态：

```tsx
<motion.button
  layout
  className={followed ? "btn-on" : "btn-off"}
  whileTap={reduce ? undefined : { scale: 0.96 }}
  transition={springs.press}
  onClick={() => setFollowed((v) => !v)}
>
  {followed ? "✓ 已关注" : "+ 关注"}
</motion.button>
```

---

## 5. 速度拉伸挤压

分页指示器、填色开关滑块：移动中沿速度方向拉长，速度落下后挤回 1。用 `useVelocity` 映射，不要用固定时长的 scale 关键帧冒充。

```tsx
import {
  motion,
  useMotionValue,
  useSpring,
  useTransform,
  useVelocity,
} from "motion/react";
import { springs } from "./springs";

function StretchPill({ xTarget, reduce }) {
  const x = useSpring(xTarget, springs.snap);
  const v = useVelocity(x);
  const scaleX = useTransform(v, [-1200, 0, 1200], [1.18, 1, 1.18]);
  const scaleY = useTransform(v, [-1200, 0, 1200], [0.88, 1, 0.88]);

  if (reduce) {
    return <motion.div className="pill" style={{ x: xTarget }} />;
  }

  return <motion.div className="pill" style={{ x, scaleX, scaleY }} />;
}
```

- 拉伸上限大约 `scaleX` 1.12–1.20，`scaleY` 0.86–0.92。再大就像果冻，不像训记/视频里的质量感。
- 落位后速度归零，形变自然回到 1。若需要更明显的「碰边挤压」，在到达目标后追加一次 `scaleX: 0.94` 再回 1，时长短于 120ms。
- 变形轨道开关关闭时压的是轨道 `scaleY`，滑块保持圆形。
- 零依赖 CSS 降级读不到实时速度。此时不要用固定时长的 `scaleX` / `scaleY` 关键帧伪造拉伸，改走第 8 节：纯位移 + 超调贝塞尔。

---

## 6. 垂直翻滚数字 `AnimatePresence`

加：旧数上滑出，新数从下入。减：旧数下滑出，新数从上入。

```tsx
import { useEffect, useRef } from "react";
import { AnimatePresence, motion } from "motion/react";
import { springs } from "./springs";

const variants = {
  enter: (dir) => ({ y: dir > 0 ? 18 : -18, opacity: 0 }),
  center: { y: 0, opacity: 1 },
  exit: (dir) => ({ y: dir > 0 ? -18 : 18, opacity: 0 }),
};

function widerLabel(a, b) {
  const left = String(a);
  const right = String(b);
  return left.length >= right.length ? left : right;
}

function RollingNumber({ value, direction, reduce }) {
  const prevRef = useRef(value);
  const previous = prevRef.current;
  const sizer = widerLabel(previous, value);

  useEffect(() => {
    prevRef.current = value;
  }, [value]);

  if (reduce) {
    return <span className="num">{value}</span>;
  }

  return (
    <span
      className="num-window"
      style={{
        width: `${Math.max(String(previous).length, String(value).length)}ch`,
      }}
    >
      <span className="sizer" aria-hidden="true">
        {sizer}
      </span>
      <AnimatePresence custom={direction} initial={false} mode="popLayout">
        <motion.span
          key={value}
          className="num"
          custom={direction}
          variants={variants}
          initial="enter"
          animate="center"
          exit="exit"
          transition={springs.counter}
        >
          {value}
        </motion.span>
      </AnimatePresence>
    </span>
  );
}
```

```css
.num-window {
  position: relative;
  display: inline-block;
  overflow: hidden;
  font-variant-numeric: tabular-nums;
  height: 1.1em;
}
.num-window .sizer {
  visibility: hidden;
  display: inline-block;
}
.num {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
}
```

- `direction` 为 `+1` 或 `-1`，在点击加减时先更新方向再更新数值。
- 窗口高度锁住，避免滚轮把行高撑开。
- 窗口宽度：`mode="popLayout"` 会把离场数字拿出文档流，窗口不会随两位数变宽。示例里同时做了两件事，落地时至少做一件：窗口里放留在文档流中的隐藏 `.sizer`，内容取旧值与新值里更宽的那个；或把宽度写成 `max(旧数字位数, 新数字位数) ch`。两者都保持 `tabular-nums`。一位数到两位数（`9` → `10`）必须立刻变宽，不要等动画结束。
- 视频 1 计数器在 0→1 时先弹出底块，再滚数字；视频 3 加号计数在展开时数字从上落入，之后加减再走滚轮。
- CSS 降级必须同时写旧数字起始态，见第 8 节 `.num-window.prep .out`。

底块弹出：

```tsx
<AnimatePresence>
  {value > 0 && (
    <motion.div
      className="counter-slab"
      initial={reduce ? false : { scale: 0.4, opacity: 0 }}
      animate={{ scale: 1, opacity: 1 }}
      exit={reduce ? { opacity: 0 } : { scale: 0.4, opacity: 0 }}
      transition={springs.expand}
    />
  )}
</AnimatePresence>
```

---

## 7. 其他常用范式

**搜索展开：** 收起态控件本身就是描边圆环（宽高相等、圆角 `999px`），不要在圆角盒子里再套放大镜图标。同一容器 `animate={{ width }}` 把圆环拉成胶囊，描边用固定 `strokeWidth` 或 CSS `border`，全程等宽。占位符在宽度接近终态后再淡入。展开后焦点进入输入框；Esc 清空并收回；失焦且为空时收回。输入框的 `outline` / `border` / `box-shadow` 用更高权重关掉，外层不要再叠焦点 outline。底部搜索在 iOS 上只在搜索输入框聚焦时临时加可滚动余量，平时不要留这段底部空白；聚焦时滚到可见区域。完整降级脚本见第 8 节。

**3D 加减翻转：**

```tsx
<motion.span
  animate={{ rotateX: isMinus ? 180 : 0 }}
  transition={springs.snap}
  style={{ transformPerspective: 600 }}
>
  {isMinus ? "−" : "+"}
</motion.span>
```

过冲由弹簧 damping 产生。减弱模式直接换字符。

**悬停上浮链接：** `whileHover` / `whileFocus` 把白色 URL 胶囊 `y` 从 8 弹到 0，父级 `height` 用 `soft` 档。移开收回。

**明暗切换：** 图标 `rotate` + 圆点 `x` 同时走 `snap` 档。

**像素反馈：** 用 `pixel` 档做短位移与缩放；粒子在 `onAnimationComplete` 卸载。

---

## 8. 零依赖 CSS 超调贝塞尔降级

用于轻量静态页、邮件式预览、或明确不能加 `motion` 的运行时（含不能导入 `motion/react` 的 Canvas / 沙盒）。能加依赖时仍走真实弹簧。宿主改写、反相主题 `data-grok-keep-colors`、以及移动端不要 `min-height: 100vh` / `position: sticky`，见 [SKILL.md 受限运行时 / Canvas 适配提示](../SKILL.md#受限运行时--canvas-适配提示)。

允许动画的属性按控件分开，不要混用：

- 共享胶囊、分段滑块、分页指示器、开关滑块：只动画 `transform`。唯一写法是 `translateX(...)`，需要改视觉宽度时再乘 `scaleX(...)`。禁止动画这些控件的 `left` / `width`。
- 搜索框、加号计数：控件本身就是宽度展开，允许动画 `width`。
- 速度拉伸：CSS 降级不做。滑块只做纯位移 + 超调贝塞尔，与 React 里 `useVelocity` 驱动的 `scaleX` / `scaleY` 形变不是同一套效果。禁止用固定时长关键帧伪造速度拉伸。

```css
:root {
  --spring-press: cubic-bezier(.34, 1.56, .64, 1);
  --spring-expand: cubic-bezier(.34, 1.4, .64, 1);
  --spring-panel: cubic-bezier(.32, .72, 0, 1);
  --dur-press: 320ms;
  --dur-expand: 400ms;
}

.pressable {
  transition: transform var(--dur-press) var(--spring-press);
}
.pressable:active {
  transform: scale(0.94);
  transition-duration: 80ms;
  transition-timing-function: ease-out;
}

.pill {
  transform: translateX(var(--pill-x, 0px)) scaleX(var(--pill-sx, 1));
  transform-origin: center;
  transition: transform var(--dur-expand) var(--spring-expand);
}
```

共享胶囊位移补偿（选项宽度不相等时必做）：

- `.pill` 的基础宽度用当前选项的实测宽度 `baseWidth`，不要用估出来的平均值。`scaleX` 会把两端圆角一起拉长，基础宽度越接近目标宽度，圆角变形越小。
- 目标宽度 `targetWidth`，目标左缘 `targetLeft`（相对轨道）。`transform-origin: center` 时：

```text
--pill-sx = targetWidth / baseWidth
--pill-x  = targetLeft - (baseWidth - targetWidth) / 2
```

- 推导：先按中心 `scaleX`，左缘会内收 `(baseWidth - targetWidth) / 2`，所以 `translateX` 要补回这一段。选项等宽时 `targetWidth = baseWidth`，`--pill-sx = 1`，`--pill-x = targetLeft`。
- 胶囊若不是从轨道左缘 `0` 起排，先把布局左缘算进 `targetLeft`，不要再叠加一次未补偿的 `left`。

CSS 降级做不到的部分要降预期：

- 无法从当前速度接管，连点可能重启动画。
- 共享胶囊用上面的 `transform: translateX(...) scaleX(...)`，或 FLIP 后只改 `transform`。选项宽度不等时必须用上面的补偿公式。
- 数字滚轮用两个绝对定位的数字做 enter/exit，方向 class 切换 `translateY`。必须同时写出旧数字的起始/离开位移和新数字的起始/终止位移。两个数字都绝对定位后，窗口不会随内容变宽，宽度要单独定。

数字滚轮最小完整示例（加：旧数上滑出、新数从下入；减：方向相反）：

```html
<span class="num-window" aria-live="polite">
  <span class="sizer" aria-hidden="true">2</span>
  <span class="out">1</span>
  <span class="in">2</span>
</span>
```

```css
.num-window {
  position: relative;
  display: inline-block;
  overflow: hidden;
  height: 1.1em;
  font-variant-numeric: tabular-nums;
}
.num-window .sizer {
  visibility: hidden;
  display: inline-block;
}
.num-window .out,
.num-window .in {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  transition:
    transform var(--dur-expand) var(--spring-expand),
    opacity 160ms linear;
}

/* 静止：只显示当前数字 */
.num-window:not(.up):not(.down) .out { display: none; }
.num-window:not(.up):not(.down) .in { transform: translateY(0); opacity: 1; }

/* 加：新数字起始在下方，终止回到窗口中央；旧数字向上离开 */
.num-window.up .out { transform: translateY(-100%); opacity: 0; }
.num-window.up.prep .in { transform: translateY(100%); opacity: 0; transition: none; }
.num-window.up:not(.prep) .in { transform: translateY(0); opacity: 1; }

/* 减：新数字起始在上方，终止回到窗口中央；旧数字向下离开 */
.num-window.down .out { transform: translateY(100%); opacity: 0; }
.num-window.down.prep .in { transform: translateY(-100%); opacity: 0; transition: none; }
.num-window.down:not(.prep) .in { transform: translateY(0); opacity: 1; }

/* 预备帧：旧数字停在窗口中央。必须写在 .up/.down 的离开规则之后，否则同权重时旧数字会直接消失 */
.num-window.prep .out { transform: translateY(0); opacity: 1; transition: none; }
```

窗口宽度：`.out` 与 `.in` 都是绝对定位，窗口不会随两位数变宽。用文档流里的 `.sizer` 撑开，内容取旧值与新值里更宽的那个；动画结束后改成当前值。已知最大位数时，也可以写成 `width: Nch`，并保持 `tabular-nums`。

切换顺序：把 `.sizer` 设成更宽的那个值，写入旧值到 `.out`、新值到 `.in`，加上 `up prep` 或 `down prep`，强制回流后去掉 `prep`。去掉 `prep` 后旧数字才从中央离开，新数字从起始位移过渡到 `translateY(0)`。若漏写 `.num-window.prep .out`，一加上 `.up` / `.down` 旧数字会直接消失。动画结束后把当前值留在窗口内，去掉 `.out`。

搜索框展开 / 收起最小完整示例（圆环本身拉成输入框；宽度展开，允许动画 `width`；描边是输入控件例外）：

```html
<div class="page sr">
  <div class="search" data-open="false">
    <button type="button" class="search-toggle" aria-label="搜索" aria-expanded="false"></button>
    <input type="search" placeholder="搜索" aria-label="搜索" tabindex="-1" />
  </div>
</div>
```

```css
.page:has(.search input:focus) {
  padding-bottom: max(40vh, 280px);
}
.search {
  position: relative;
  display: inline-flex;
  align-items: center;
  box-sizing: border-box;
  width: 44px;
  height: 44px;
  padding: 0;
  border: 2.5px solid currentColor;
  border-radius: 999px;
  background: transparent;
  color: inherit;
  overflow: hidden;
  outline: none;
  transition: width var(--dur-expand) var(--spring-expand);
}
.search[data-open="true"] {
  width: 220px;
  padding: 0 14px;
}
.search-toggle {
  position: absolute;
  inset: 0;
  appearance: none;
  border: 0;
  background: transparent;
  padding: 0;
}
.search-toggle::after {
  content: "";
  position: absolute;
  width: 2.5px;
  height: 10px;
  right: 11px;
  bottom: 10px;
  background: currentColor;
  transform: rotate(-45deg);
  transform-origin: top center;
}
.search[data-open="true"] .search-toggle {
  display: none;
}
.sr .search,
.sr .search:focus-within,
.sr .search-toggle:focus-visible {
  outline: none;
}
.sr .search input,
.sr .search input:focus,
.sr .search input:focus-visible {
  appearance: none;
  flex: 1;
  min-width: 0;
  width: 0;
  margin: 0;
  padding: 0;
  border: 0;
  outline: none;
  box-shadow: none;
  background: transparent;
  color: inherit;
  font: inherit;
  opacity: 0;
  transition: opacity 160ms linear 80ms;
}
.sr .search[data-open="true"] input,
.sr .search[data-open="true"] input:focus,
.sr .search[data-open="true"] input:focus-visible {
  width: 100%;
  opacity: 1;
  border: 0;
  outline: none;
  box-shadow: none;
}
```

收起时 `44×44` 加 `border-radius: 999px`，控件本身就是放大镜圆环，手柄用 `::after` 画在圆环右下。展开时只拉宽这同一个圆环，手柄随按钮一起隐藏。不要再在圆圈里放一枚 SVG 放大镜。

全局若写了 `.sr :focus-visible { outline: 2px solid ... }`，它会盖过单独的 `.search input { outline: none }`。上面把输入框规则写成 `.sr .search input:focus-visible`，权重更高，用来关掉 `outline`、`border`、`box-shadow`。外层 `.search` 与 `.search-toggle` 也不再叠焦点 outline，可见焦点就是胶囊描边本身。

```js
const pageSearch = document.querySelector(".search");
const searchToggle = pageSearch.querySelector(".search-toggle");
const searchInput = pageSearch.querySelector("input");

function revealSearch() {
  searchInput.scrollIntoView({ block: "center", inline: "nearest" });
}

function openSearch() {
  pageSearch.dataset.open = "true";
  searchToggle.setAttribute("aria-expanded", "true");
  searchInput.tabIndex = 0;
  searchInput.focus();
  revealSearch();
}

function closeSearch() {
  if (searchInput.value) return;
  pageSearch.dataset.open = "false";
  searchToggle.setAttribute("aria-expanded", "false");
  searchInput.tabIndex = -1;
}

searchToggle.addEventListener("click", openSearch);
searchToggle.addEventListener("keydown", (event) => {
  if (event.key === "Enter" || event.key === " ") {
    event.preventDefault();
    openSearch();
  }
});
searchInput.addEventListener("keydown", (event) => {
  if (event.key === "Escape") {
    searchInput.value = "";
    closeSearch();
    searchToggle.focus();
  }
});
searchInput.addEventListener("focus", revealSearch);
searchInput.addEventListener("blur", closeSearch);
```

展开：点击圆环，或在收起态按 Enter / Space，把 `data-open` 设为 `true` 并让输入框获得焦点。收起：Esc 清空并收回；失焦且内容为空时收回；有内容时保持展开。平时不要给 `.page` 加底部留白。只在搜索输入框聚焦时用 `.page:has(.search input:focus)` 临时加上 `padding-bottom: max(40vh, 280px)`，给 iOS 键盘留出可滚动空间；聚焦时 `scrollIntoView` 把输入框滚到可见区域。失焦后这段留白去掉。

---

## 9. prefers-reduced-motion 完整模式

### React 根部

```tsx
import { MotionConfig } from "motion/react";

export function AppProviders({ children }) {
  return (
    <MotionConfig reducedMotion="user">
      {children}
    </MotionConfig>
  );
}
```

`reducedMotion="user"` 会跟随系统设置，自动减弱 `motion` 的位移类动画。组件里仍要读 `useReducedMotion()`，关掉速度拉伸、粒子、3D 翻转、交错入场这些 `MotionConfig` 覆盖不到的效果。

### 组件内

```tsx
import { useReducedMotion } from "motion/react";

function useSpringOrCut(spring) {
  const reduce = useReducedMotion();
  return reduce ? { duration: 0 } : spring;
}

function FadeOrMove({ reduce, children }) {
  return (
    <motion.div
      initial={reduce ? { opacity: 0 } : { opacity: 0, y: 8 }}
      animate={{ opacity: 1, y: 0 }}
      transition={reduce ? { duration: 0.15 } : springs.soft}
    >
      {children}
    </motion.div>
  );
}
```

规则：

- 位移、缩放、旋转、弹跳、交错、粒子、速度拉伸：减弱模式下全部关闭。
- 允许即时切换，或不超过约 150ms 的不透明度变化。
- 终态元素保持可见。不要把内容的可见性绑在动画结束回调上。
- 共享元素直接落到终态布局。

### CSS

```css
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }

  .drifting-geometry,
  .skeleton-shimmer {
    animation: none !important;
  }
}
```

`0.01ms` 用来停掉动画，同时让 `transitionend` / `animationend` 仍有机会触发。停掉之后检查终态：透明度必须是 1，位移必须是终值，折叠行若默认靠动画展开，减弱模式下直接给展开高度。

### 验收

- 系统关闭减弱动态效果：按压、共享胶囊、数字滚轮、速度拉伸按本文件执行。
- 系统开启减弱动态效果：上述运动消失，状态切换仍正确，内容全部可见，焦点顺序不变。
- 中途切换系统设置：下一次交互即按新设置执行，不要求刷新才能生效（`useReducedMotion` 会更新）。
