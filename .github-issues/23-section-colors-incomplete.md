### 描述

原始 Guardian 网站各分区使用不同的强调色（红色代表新闻、蓝色代表体育、棕色代表文化等），CSS 中虽然定义了一些分区颜色，但缺少了几个重要分区的颜色区分。

### 复现步骤

1. 打开 environment、science、technology 等分区页面
2. 观察页面的强调色

### 期望行为

每个分区页面的 section header 边框颜色应该与该分区的主题色一致。例如 environment 页面使用绿色、science 使用蓝色等。

### 实际行为

CSS 只定义了 news/world（红色）、sport（蓝色）、opinion（灰蓝色）、culture（棕色）、lifestyle（粉色）的颜色。其他分区（environment、science、technology、politics 等）都使用默认的红色（#c70000），没有自己的主题色。
