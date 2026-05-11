### 描述

FEATURE_INVENTORY 中声称文章页面有 "Share buttons"（分享按钮），TARGET_SITE_SPEC 也提到分享功能（email、Facebook、Twitter），但 CSS 文件中没有任何分享按钮相关的样式定义，模板也不存在，说明这个功能完全缺失。

### 复现步骤

1. 打开任意文章页面
2. 在文章标题或正文附近查找分享按钮

### 期望行为

文章页面应该有社交媒体分享按钮（至少包含 Facebook、Twitter/X、Email），用户点击后可以分享当前文章。

### 实际行为

没有分享按钮显示在文章页面上。
