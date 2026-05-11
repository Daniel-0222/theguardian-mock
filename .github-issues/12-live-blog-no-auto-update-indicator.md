### 描述

原始 Guardian 网站的 Live Blog 有一个自动更新指示器，让读者知道内容正在实时更新中，TARGET_SITE_SPEC 也提到 "Auto-updating content indicator"，但 mock 站点的直播博客没有这个功能。

### 复现步骤

1. 打开一篇 Live Blog 文章
2. 观察页面是否有实时更新的视觉提示

### 期望行为

Live Blog 页面顶部应该有一个明显的 "LIVE" 标记或脉冲动画指示器，告诉用户内容正在实时更新。可能还有 "Last updated X minutes ago" 的时间提示。

### 实际行为

Live Blog 页面是静态的，没有任何实时更新的视觉指示器或动画效果。
