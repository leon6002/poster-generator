# 易拉宝/海报 PDF 生成

将 `poster.html` 渲染导出为 800mm × 2000mm 的无边距 PDF。

## 直接使用

如果只需要成品，直接用以下文件即可，无需运行脚本：

- `poster.html` —— 用浏览器打开预览
- `osyx_renesas_banner_80x200.pdf` / `osxy_renesas_rollup_banner_80x200.pdf` —— 已导出的成品 PDF

## 重新生成 PDF（需要运行脚本时）

### 1. 安装 Python 依赖

```bash
pip install -r requirements.txt
```

### 2. 下载 Playwright 浏览器内核（重要！只需执行一次）

`pip install` 之后还必须下载浏览器内核，否则脚本会报错：

```bash
playwright install chromium
```

### 3. 运行

```bash
python yilabao.py
```

导出的 PDF 文件名在 `yilabao.py` 顶部的 `OUTPUT_PDF` 变量中配置。
