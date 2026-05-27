import subprocess
import sys
import os
import urllib.request
import tempfile


def install_deps():
    print("[1/3] 安装 Python 依赖...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])


def install_tesseract():
    print("[2/3] 检查 Tesseract OCR...")
    paths = [
        os.path.join(os.environ.get("ProgramFiles", "C:\\Program Files"), "Tesseract-OCR", "tesseract.exe"),
        os.path.join(os.environ.get("ProgramFiles(x86)", "C:\\Program Files (x86)"), "Tesseract-OCR", "tesseract.exe"),
    ]
    for p in paths:
        if os.path.exists(p):
            print(f"  Tesseract 已安装: {p}")
            return

    print("  Tesseract 未安装。请手动下载安装：")
    print("  https://github.com/UB-Mannheim/tesseract/wiki")
    print("  安装时勾选中文语言包 (Chinese Simplified)")
    print("  （翻译透镜功能需要 Tesseract，其他功能不受影响）")


def check_ocr_lang():
    print("[3/3] 检查 OCR 中文语言包...")
    tessdata = os.path.join(os.environ.get("ProgramFiles", "C:\\Program Files"), "Tesseract-OCR", "tessdata")
    if not os.path.exists(tessdata):
        tessdata = os.path.join(os.environ.get("ProgramFiles(x86)", "C:\\Program Files (x86)"), "Tesseract-OCR", "tessdata")
    if os.path.exists(tessdata):
        if os.path.exists(os.path.join(tessdata, "chi_sim.traineddata")):
            print("  中文语言包已安装 ✓")
        else:
            print("  警告: 未找到 chi_sim.traineddata，中文 OCR 不可用")
            print("  请重新运行 Tesseract 安装程序，勾选 Chinese Simplified")


if __name__ == "__main__":
    install_deps()
    install_tesseract()
    check_ocr_lang()
    print("\n安装完成！运行 python main.py 启动翻译小助手")
