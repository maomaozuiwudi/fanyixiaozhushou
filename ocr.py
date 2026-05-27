import os
import sys
import subprocess
import tempfile
from PIL import Image

CREATE_NO_WINDOW = 0x08000000
_cached_path = None


def _find_tesseract():
    global _cached_path
    if _cached_path:
        return _cached_path

    candidates = []

    # 1. 打包内置版（和 EXE 同目录或 _internal 内）
    if getattr(sys, 'frozen', False):
        exe_dir = os.path.dirname(sys.executable)
        candidates.append(os.path.join(exe_dir, "tesseract_portable", "tesseract.exe"))
        candidates.append(os.path.join(sys._MEIPASS, "tesseract_portable", "tesseract.exe"))

    # 2. 源码运行时的项目便携版
    proj = os.path.dirname(os.path.abspath(__file__))
    candidates.append(os.path.join(proj, "tesseract_portable", "tesseract.exe"))

    # 3. 系统安装版
    for prog in [os.environ.get("ProgramFiles", "C:\\Program Files"),
                 os.environ.get("ProgramFiles(x86)", "C:\\Program Files (x86)")]:
        candidates.append(os.path.join(prog, "Tesseract-OCR", "tesseract.exe"))
    candidates.append(os.path.join(os.environ.get("LOCALAPPDATA", ""), "Tesseract-OCR", "tesseract.exe"))

    for p in candidates:
        if os.path.exists(p):
            _cached_path = p
            return p
    return None


def recognize(pil_image):
    tesseract = _find_tesseract()
    if not tesseract:
        return ""

    fd, path = tempfile.mkstemp(suffix=".png")
    os.close(fd)
    pil_image.save(path, format="PNG")

    out_base = path.replace(".png", "")

    tessdata = os.path.join(os.path.dirname(tesseract), "tessdata")
    env = os.environ.copy()
    if os.path.exists(tessdata):
        env["TESSDATA_PREFIX"] = tessdata

    try:
        subprocess.run(
            [tesseract, path, out_base, "-l", "chi_sim+eng", "--psm", "6"],
            timeout=15, capture_output=True, check=True, env=env,
            creationflags=CREATE_NO_WINDOW,
        )
        with open(out_base + ".txt", "r", encoding="utf-8") as f:
            text = f.read().strip()
    except Exception:
        text = ""
    finally:
        for ext in [".png", ".txt"]:
            f = path.replace(".png", ext)
            if os.path.exists(f):
                os.remove(f)
        if os.path.exists(out_base + ".txt"):
            os.remove(out_base + ".txt")

    return text


if __name__ == "__main__":
    print(f"Tesseract: {_find_tesseract() or '未安装'}")
