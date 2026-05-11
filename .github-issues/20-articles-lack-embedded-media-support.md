### 描述

原始 Guardian 网站在文章中大量使用富文本内容，包括嵌入的视频、推文、信息图表等。TARGET_SITE_SPEC 提到 "Article body with rich text, images, embedded content"，但 mock 站点没有对嵌入内容的支持。

### 复现步骤

1. 打开文章页面
2. 查找是否支持嵌入式内容（视频、社交媒体引用等）

### 期望行为

文章正文应该能够包含嵌入的 YouTube 视频、Twitter/X 引用、Instagram 帖子等多媒体内容，与真实新闻网站的内容丰富度一致。

### 实际行为

从 CSS 样式来看，文章正文只支持段落、标题、引用块和链接，没有任何嵌入式内容的样式或容器定义。
