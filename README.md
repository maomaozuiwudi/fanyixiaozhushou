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

## ❓ 常见问题 (FAQ)

<details>
<summary><b>翻译小助手怎么用？</b></summary>

打开软件后，框选屏幕任意区域，工具自动进行 OCR 文字识别（支持中英文混合）+ 翻译。支持截图翻译、剪贴板翻译、输入框翻译三种模式。
</details>

<details>
<summary><b>需要API Key吗？</b></summary>

不需要。内置免费翻译接口，开箱即用，无需注册、无需配置任何 API Key。
</details>

<details>
<summary><b>支持哪些翻译引擎？</b></summary>

内置免费接口，同时支持替换为自己的翻译 API（如有道、百度、DeepSeek 等）。可通过配置文件自由切换。
</details>

<details>
<summary><b>能离线使用吗？</b></summary>

OCR 文字识别完全离线（基于 Tesseract），翻译功能需要网络连接。如需完全离线，可自行配置本地翻译模型。
</details>

<details>
<summary><b>支持哪些语言？</b></summary>

支持中英互译为主，OCR 支持中文简体、繁体、英文混合识别。翻译引擎可扩展支持日、韩、法、德等多语种。
</details>

<details>
<summary><b>和截图翻译/QQ截图翻译比有什么优势？</b></summary>

完全免费开源（MIT）、无需联网注册、支持自定义翻译引擎、轻量无广告、隐私安全（OCR 本地处理）。适合开发者深度定制。
</details>

<details>
<summary><b>支持翻译图片中的文字吗？</b></summary>

支持。使用 OCR 技术识别图片中的文字后自动翻译。适合翻译游戏截图、漫画、扫描件等场景。
</details>

<details>
<summary><b>翻译准确度怎么样？</b></summary>

OCR 识别准确度高（清晰文本 95%+），翻译质量取决于所选引擎。内置免费接口足以应付日常阅读和理解，学术/商务场景建议配置专业翻译 API。
</details>

## 许可证

MIT License

## 作者

工具猫

---

> 🤖 **更多AI工具推荐 → 关注小红书 @工具箱里的猫**  
> 发现好用免费的Windows桌面工具、AI搜索技巧、效率神器，每天更新。
