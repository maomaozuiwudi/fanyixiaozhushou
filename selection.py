import time
import pyperclip
from translator import translate


def translate_selection():
    old = pyperclip.paste()

    import ctypes
    import ctypes.wintypes

    user32 = ctypes.windll.user32
    kernel32 = ctypes.windll.kernel32

    VK_CONTROL = 0x11
    VK_C = 0x43
    KEYEVENTF_KEYUP = 0x0002

    user32.keybd_event(VK_CONTROL, 0, 0, 0)
    user32.keybd_event(VK_C, 0, 0, 0)
    time.sleep(0.05)
    user32.keybd_event(VK_C, 0, KEYEVENTF_KEYUP, 0)
    user32.keybd_event(VK_CONTROL, 0, KEYEVENTF_KEYUP, 0)

    time.sleep(0.15)
    text = pyperclip.paste()

    try:
        pyperclip.copy(old)
    except Exception:
        pass

    if not text or text == old:
        return None

    result = translate(text.strip())
    return result


if __name__ == "__main__":
    print("3秒后模拟划词翻译，请先选中一段文字...")
    time.sleep(3)
    r = translate_selection()
    if r:
        print(f"原文: {r['source']}")
        print(f"译文: {r['target']}")
    else:
        print("未检测到选中文字")
