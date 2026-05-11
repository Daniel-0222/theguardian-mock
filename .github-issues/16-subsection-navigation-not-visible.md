### 描述

原始 Guardian 网站在各分区页面有子导航栏（如 Sport 下有 Football、Cricket、Tennis 等），虽然 app.py 中有 `subsection_page` 路由，但没有模板将子分区链接渲染在页面上供用户点击。

### 复现步骤

1. 进入某个分区页面（如 /sport）
2. 查找子分区导航链接

### 期望行为

分区页面顶部应该有一排子分区链接（如 Sport 页面显示 Football、Cricket、Rugby、Tennis、F1 等），用户可以点击进入更细分的内容。

### 实际行为

虽然后端支持子分区路由（`/<section>/<subsection>`），但前端没有任何地方展示子分区导航链接，用户无法发现或使用这些子分区。
