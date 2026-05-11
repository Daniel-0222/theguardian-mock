### 描述

所有页面均无法渲染，因为项目中缺少整个 `templates/` 目录。app.py 中引用了至少 10 个 HTML 模板文件，但没有一个存在。

### 复现步骤

1. 假设 data.py 问题已修复，启动应用
2. 在浏览器中访问 `http://localhost:5000/`

### 期望行为

应该看到完整的 Guardian 风格首页，包含头条新闻、分区内容块、最热文章列表等。

### 实际行为

Flask 抛出 `TemplateNotFound` 错误。缺失的模板包括：homepage.html、search.html、article.html、live_blog.html、author.html、topic.html、section.html、subsection.html、404.html、500.html。

### 补充信息

这意味着即使修复了 data.py 问题，网站仍然无法显示任何内容。
