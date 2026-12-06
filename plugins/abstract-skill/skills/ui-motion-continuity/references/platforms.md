# 按现有平台选实现

先核对项目实际版本、最低支持版本、宿主和现有依赖，再读对应条目。以下 API 是实现选项；没有匹配依赖时优先用现有能力。沿用真实导航、关闭和后退入口。

## Web

- 优先核对 View Transitions API。同文档路由在现有导航钩子调用 `document.startViewTransition(update)`，让更新回调提交真实目标视图。跨文档沿用正常的同源导航，源页和目标页都用 `@view-transition { navigation: auto; }` 选择加入。用稳定且在各状态内唯一的 `view-transition-name` 配对主体，覆盖默认快照交叉淡化。环境不支持时，原操作直接更新到终态。[同文档指南](https://developer.chrome.com/docs/web-platform/view-transitions/same-document) · [跨文档指南](https://developer.chrome.com/docs/web-platform/view-transitions/cross-document)
- 其他场景用 FLIP：测量初态，提交变更，测量末态，在末态元素上施加反向 transform 将它对齐初态，再动画到单位变换。需要逐帧跟手、连续反向时使用可接管当前变换的动画器；重复启动快照转场会跳过旧转场。
- 项目已使用对应框架时，可复用 Motion 的 `layout` / `layoutId`、Svelte 的 `animate:flip` / `crossfade` 或 Vue 的 `TransitionGroup`。按共享主体、移动列表项或配角进退选择能力；检查实际渲染，消除主体重影和文字交叉淡化。

## iOS

- SwiftUI 同一视图层次用 `matchedGeometryEffect`。iOS 18 及以上的 Push 或 Sheet，在源视图使用 `.matchedTransitionSource(id:in:)`，目标视图使用 `.navigationTransition(.zoom(sourceID:in:))`，共用稳定 ID 与 namespace。[Apple SwiftUI 示例](https://developer.apple.com/documentation/SwiftUI/wishlist-planning-travel-in-a-swiftui-app)
- UIKit 在 iOS 18 及以上给目标控制器配置 `preferredTransition = .zoom { … }`，返回时按 ID 找到当前源视图。自定义可交互转场用 `UIViewControllerAnimatedTransitioning` 的 `interruptibleAnimator(using:)` 提供同一 `UIViewPropertyAnimator`，由交互控制器接管手势进度、取消与完成。[Apple UIKit 转场](https://developer.apple.com/documentation/uikit/enhancing-your-app-with-fluid-transitions)

## Android

Compose 用 `SharedTransitionLayout` 配合 `Modifier.sharedElement` 或 `sharedBounds` 关联两个状态；视图切换用 `AnimatedContent`，列表项用 `Modifier.animateItem`。手势返回接入 Predictive Back，以手势进度驱动回程并支持取消。View 体系沿用共享元素转场，容器展开可用已有的 `MaterialContainerTransform`。

## Flutter

跨路由复用相同 tag 的 `Hero`。若已有 `animations` 包，卡片展开可用 `OpenContainer`。列表增删用 `AnimatedList`，其他重排按旧、新坐标组合隐式动画或现有位置插值；保留稳定 key 和跨行路径。

## 桌面应用

Electron 与 Tauri 按 Web 方案实现。Tauri 要在目标系统 WebView 实测 View Transitions 能力，并保留直接更新的降级路径。原生桌面应用按相同的端点测量、坐标换算与插值规则使用平台原生动画接口。只在受影响的面板或分栏内合成。