# TransLens 翻译小助手

Windows 桌面翻译工具，支持翻译透镜（屏幕区域 OCR + 翻译）、划词翻译、输入翻译三种模式，系统托盘常驻，即用即走。

## 功能

- **翻译透镜**：框选屏幕任意区域，实时 OCR 识别 + 自动翻译，结果浮窗显示
- **划词翻译**：选中任意文本，一键翻译（模拟 Ctrl+C 读取选中文字）
- **输入翻译**：手动输入或粘贴文字，回车翻译
- **系统托盘常驻**：最小化到托盘，后台待命，随叫随到
- **713 条双语术语库**：内置常用开发术语、VS Code 命令、UI 控件的英中对照翻译

## 安装

### 1. 安装 Python 依赖

```bash
pip install -r requirements.txt
```

### 2. 安装 Tesseract OCR（翻译透镜需要）

下载安装 [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki)，安装时勾选中文语言包（Chinese Simplified）。

如果不使用翻译透镜功能，可以跳过此步骤。

### 3. 运行

```bash
python 启动器.py
```

## 依赖

- requests — 调用翻译 API
- Pillow — 截图与图像处理
- pyperclip — 读取剪贴板
- pystray — 系统托盘图标
- Tesseract OCR — 屏幕文字识别（可选，翻译透镜功能需要）

## 许可证

MIT License

## 作者

工具猫
