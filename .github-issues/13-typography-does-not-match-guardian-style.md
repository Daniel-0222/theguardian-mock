### 描述

原始 Guardian 网站使用专属的 Guardian Egyptian 和 Guardian Text 字体，具有强烈的品牌辨识度。mock 站点使用通用的系统字体（-apple-system, Segoe UI 等），只有标题使用了 Georgia 作为替代。

### 复现步骤

1. 打开 mock 站点首页
2. 对比原始 Guardian 网站的文字排版风格

### 期望行为

网站应该使用与 Guardian 品牌更接近的字体（可以使用 web font 或至少选择视觉上更相似的字体），使得整体排版风格与原始网站一致。

### 实际行为

正文使用通用无衬线系统字体，标题使用 Georgia。虽然 Georgia 是一个合理的衬线替代，但正文字体与 Guardian 的编辑风格差异明显。
