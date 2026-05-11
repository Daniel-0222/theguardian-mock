### 描述

原始 Guardian 网站有 "Skip to main content" 和其他无障碍快捷链接，以及完善的 ARIA 标注。mock 站点的 CSS 和 HTML 结构中没有任何无障碍功能的体现。

### 复现步骤

1. 使用键盘 Tab 键浏览网站
2. 检查页面是否有跳转到主内容的快捷链接
3. 检查导航区域是否有正确的 ARIA landmark 标注

### 期望行为

页面应该包含：跳转到主内容的隐藏链接、正确的 ARIA landmark roles（navigation、main、complementary 等）、合理的焦点顺序，让使用辅助技术的用户也能正常浏览。

### 实际行为

没有 "Skip to content" 链接，没有 ARIA 标注相关的样式或结构设计（虽然模板不存在，从 CSS 和 app.py 的结构来看也没有考虑无障碍）。
