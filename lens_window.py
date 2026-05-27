import tkinter as tk
from tkinter import ttk
import threading
import time
import json
import os
from PIL import ImageGrab
from translator import translate
from ocr import recognize

THRU_COLOR = "#010203"

def _get_cache_path():
    if getattr(sys, 'frozen', False):
        import sys
        base = os.path.join(os.environ.get("APPDATA", os.path.expanduser("~")), "TransLens")
    else:
        base = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(base, exist_ok=True)
    return os.path.join(base, "trans_cache.json")

CACHE_FILE = _get_cache_path()


class LensWindow:
    def __init__(self):
        self.frame_win = tk.Toplevel()
        self.frame_win.title("")
        self.frame_win.geometry("400x100")
        self.frame_win.attributes("-topmost", True)
        self.frame_win.attributes("-alpha", 0.7)
        self.frame_win.attributes("-transparentcolor", THRU_COLOR)
        self.frame_win.overrideredirect(True)
        self.frame_win.configure(bg=THRU_COLOR)
        self.frame_win.withdraw()

        self.result_win = tk.Toplevel()
        self.result_win.title("")
        self.result_win.geometry("400x120")
        self.result_win.attributes("-topmost", True)
        self.result_win.attributes("-alpha", 0.92)
        self.result_win.overrideredirect(True)
        self.result_win.configure(bg="#2d2d2d")
        self.result_win.withdraw()

        self.auto_mode = False
        self._cache = self._load_cache()
        self._drag_x = 0
        self._drag_y = 0

        self._build_frame_ui()
        self._build_result_ui()

    def _build_frame_ui(self):
        # 标题栏 — 唯一可点击的区域
        title_bar = tk.Frame(self.frame_win, bg="#1565C0", height=26, cursor="fleur")
        title_bar.pack(fill="x")
        title_bar.bind("<Button-1>", lambda e: self._start_drag("frame"))
        title_bar.bind("<B1-Motion>", lambda e: self._do_drag("frame"))

        tk.Label(title_bar, text="识别区", bg="#1565C0", fg="#fff",
                 font=("Microsoft YaHei", 9)).pack(side="left", padx=6, pady=2)

        btn_f = tk.Frame(title_bar, bg="#1565C0")
        btn_f.pack(side="right", padx=2)

        self.auto_btn = tk.Label(btn_f, text="▶", bg="#1565C0", fg="#90CAF9",
                                 font=("Segoe UI", 11), cursor="hand2")
        self.auto_btn.pack(side="left", padx=3)
        self.auto_btn.bind("<Button-1>", lambda e: self._toggle_auto())

        tk.Label(btn_f, text="✕", bg="#1565C0", fg="#ff8a80",
                 font=("Segoe UI", 11), cursor="hand2").pack(side="left", padx=3)
        btn_f.winfo_children()[-1].bind("<Button-1>", lambda e: self.hide())

        # 透明穿透区
        inner = tk.Frame(self.frame_win, bg=THRU_COLOR)
        inner.pack(fill="both", expand=True, padx=3, pady=3)

        self.frame_hint = tk.Label(inner, text="", bg=THRU_COLOR, fg="#64B5F6",
                                   font=("Microsoft YaHei", 10), wraplength=380)
        self.frame_hint.pack(padx=6, pady=4, anchor="w")

        # 底部控制栏
        ctrl_bar = tk.Frame(self.frame_win, bg="#1565C0", height=26)
        ctrl_bar.pack(fill="x")
        tk.Label(ctrl_bar, text="透明", bg="#1565C0", fg="#90CAF9",
                 font=("Microsoft YaHei", 8)).pack(side="left", padx=6)
        self.frame_alpha = ttk.Scale(ctrl_bar, from_=20, to=90, value=70, length=100,
                                     command=lambda v: self.frame_win.attributes("-alpha", float(v)/100))
        self.frame_alpha.pack(side="left", padx=2)

        # 右下角缩放把手
        grip = tk.Label(self.frame_win, text="◢", bg="#1565C0", fg="#64B5F6",
                        font=("Segoe UI", 8), cursor="bottom_right_corner")
        grip.place(relx=1.0, rely=1.0, anchor="se")
        grip.bind("<B1-Motion>", self._resize)

        # 底部边框 — 用于拖动和调整大小
        border_bottom = tk.Frame(self.frame_win, bg="#1565C0", height=2, cursor="fleur")
        border_bottom.pack(fill="x", side="bottom")
        border_bottom.bind("<Button-1>", lambda e: self._start_drag("frame"))
        border_bottom.bind("<B1-Motion>", lambda e: self._do_drag("frame"))

    def _build_result_ui(self):
        title_bar = tk.Frame(self.result_win, bg="#1a1a1a", height=24, cursor="fleur")
        title_bar.pack(fill="x")
        title_bar.bind("<Button-1>", lambda e: self._start_drag("result"))
        title_bar.bind("<B1-Motion>", lambda e: self._do_drag("result"))

        tk.Label(title_bar, text="翻译结果", bg="#1a1a1a", fg="#aaa",
                 font=("Microsoft YaHei", 9)).pack(side="left", padx=6, pady=2)

        btn_f = tk.Frame(title_bar, bg="#1a1a1a")
        btn_f.pack(side="right", padx=2)
        tk.Label(btn_f, text="✕", bg="#1a1a1a", fg="#ff5c5c",
                 font=("Segoe UI", 11), cursor="hand2").pack(side="left", padx=2)
        btn_f.winfo_children()[-1].bind("<Button-1>", lambda e: self.hide())

        content = tk.Frame(self.result_win, bg="#2d2d2d")
        content.pack(fill="both", expand=True, padx=3, pady=3)

        self.trans_text = tk.Text(content, bg="#2d2d2d", fg="#e0e0e0", wrap="word",
                                  font=("Microsoft YaHei", 11), relief="flat", border=0,
                                  padx=6, pady=6, undo=False)
        self.trans_text.pack(fill="both", expand=True)
        self.trans_text.configure(state="disabled")

        for w in [content, self.trans_text]:
            w.bind("<Button-1>", lambda e: self._start_drag("result"))
            w.bind("<B1-Motion>", lambda e: self._do_drag("result"))

        ctrl_bar = tk.Frame(self.result_win, bg="#1a1a1a", height=26)
        ctrl_bar.pack(fill="x")
        tk.Label(ctrl_bar, text="透明", bg="#1a1a1a", fg="#888",
                 font=("Microsoft YaHei", 8)).pack(side="left", padx=6)
        self.result_alpha = ttk.Scale(ctrl_bar, from_=30, to=100, value=92, length=100,
                                      command=lambda v: self.result_win.attributes("-alpha", float(v)/100))
        self.result_alpha.pack(side="left", padx=2)

        grip = tk.Label(self.result_win, text="◢", bg="#1a1a1a", fg="#555",
                        font=("Segoe UI", 8), cursor="bottom_right_corner")
        grip.place(relx=1.0, rely=1.0, anchor="se")
        grip.bind("<B1-Motion>", self._resize_result)

    def _start_drag(self, which):
        win = self.frame_win if which == "frame" else self.result_win
        self._drag_x = win.winfo_pointerx() - win.winfo_x()
        self._drag_y = win.winfo_pointery() - win.winfo_y()

    def _do_drag(self, which):
        win = self.frame_win if which == "frame" else self.result_win
        x = win.winfo_pointerx() - self._drag_x
        y = win.winfo_pointery() - self._drag_y
        win.geometry(f"+{x}+{y}")

    def _resize(self, event):
        w = max(200, event.x_root - self.frame_win.winfo_x())
        h = max(60, event.y_root - self.frame_win.winfo_y())
        self.frame_win.geometry(f"{w}x{h}")

    def _resize_result(self, event):
        w = max(200, event.x_root - self.result_win.winfo_x())
        h = max(50, event.y_root - self.result_win.winfo_y())
        self.result_win.geometry(f"{w}x{h}")

    def _toggle_auto(self):
        self.auto_mode = not self.auto_mode
        if self.auto_mode:
            self.auto_btn.configure(fg="#4CAF50", text="⏸")
            self.frame_hint.configure(text="实时扫描中...")
            self._auto_loop()
        else:
            self.auto_btn.configure(fg="#90CAF9", text="▶")
            self.frame_hint.configure(text="")

    def _auto_loop(self):
        if not self.auto_mode:
            return
        threading.Thread(target=self._do_scan, daemon=True).start()
        # 等OCR完成后再排下一次，不重叠
        self.frame_win.after(800, self._auto_loop)

    def _do_scan(self):
        x = self.frame_win.winfo_x()
        y = self.frame_win.winfo_y() + 26
        w = self.frame_win.winfo_width()
        h = self.frame_win.winfo_height() - 52

        if w < 10 or h < 10:
            return

        self.frame_win.attributes("-alpha", 0.01)
        time.sleep(0.06)

        try:
            img = ImageGrab.grab(bbox=(x, y, x + w, y + h))
        finally:
            self.frame_win.attributes("-alpha", float(self.frame_alpha.get()) / 100)

        text = recognize(img)
        if not text:
            self.frame_win.after(0, self._show_result, "未识别到文字")
            return

        # 检查缓存
        cache_key = text.strip()
        if cache_key in self._cache:
            tgt = self._cache[cache_key]
            lines = [l for l in text.split('\n') if l.strip()]
            hint = lines[0][:30] if lines else ""
            self.frame_win.after(0, self._show_result, tgt)
            self.frame_win.after(0, self.frame_hint.configure, {"text": hint})
            return

        # 新文本：翻译并缓存
        lines = [l for l in text.split('\n')]
        non_empty = [l for l in lines if l.strip()]
        if non_empty:
            head = non_empty[0][:30]
            tail = non_empty[-1][:30] if len(non_empty) > 1 else ""
            hint = head + ("..." + tail if tail else "")
        else:
            hint = ""

        try:
            translated_lines = []
            for line in lines:
                stripped = line.strip()
                if stripped:
                    # 每行也查缓存
                    if stripped in self._cache:
                        translated_lines.append(self._cache[stripped])
                    else:
                        r = translate(stripped)
                        t = r.get("target", stripped)
                        self._cache[stripped] = t
                        self._save_cache()
                        translated_lines.append(t)
                else:
                    translated_lines.append("")
            tgt = '\n'.join(translated_lines)
            self._cache[cache_key] = tgt
            self._save_cache()
        except Exception:
            tgt = "[翻译出错]"

        self.frame_win.after(0, self._show_result, tgt)
        if hint:
            self.frame_win.after(0, self.frame_hint.configure, {"text": hint})

    def _show_result(self, text):
        self.trans_text.configure(state="normal")
        self.trans_text.delete("1.0", "end")
        self.trans_text.insert("1.0", text)
        self.trans_text.configure(state="disabled")

    def _load_cache(self):
        try:
            with open(CACHE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}

    def _save_cache(self):
        try:
            with open(CACHE_FILE, "w", encoding="utf-8") as f:
                json.dump(self._cache, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

    def show(self):
        self.frame_win.deiconify()
        self.result_win.deiconify()
        self.frame_win.lift()
        self.result_win.lift()

    def hide(self):
        self.auto_mode = False
        self._cache = self._load_cache()
        self.auto_btn.configure(fg="#90CAF9", text="▶")
        self.frame_hint.configure(text="")
        self.frame_win.withdraw()
        self.result_win.withdraw()

    def toggle(self):
        if self.frame_win.state() == "withdrawn":
            self.show()
        else:
            self.hide()


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    lens = LensWindow()
    lens.show()
    root.mainloop()
