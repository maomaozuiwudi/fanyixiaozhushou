import tkinter as tk
from tkinter import ttk
import threading
import os


class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("翻译小助手")
        self.root.geometry("260x200")
        self.root.resizable(False, False)
        self.root.protocol("WM_DELETE_WINDOW", self._hide)

        from input_window import InputWindow
        from lens_window import LensWindow
        self.input_win = InputWindow()
        self.lens_win = LensWindow()

        self._build_ui()
        self._setup_tray()

    def _build_ui(self):
        frame = ttk.Frame(self.root, padding=15)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="翻译小助手", font=("Microsoft YaHei", 14, "bold")).pack(pady=(0, 10))

        ttk.Button(frame, text="翻译透镜", command=self.lens_win.show, width=20).pack(pady=3)
        ttk.Button(frame, text="划词翻译", command=self._do_selection, width=20).pack(pady=3)
        ttk.Button(frame, text="输入翻译", command=self.input_win.show, width=20).pack(pady=3)

        ttk.Separator(frame).pack(fill="x", pady=8)
        ttk.Button(frame, text="退出", command=self._quit, width=10).pack(pady=(6, 0))

    def _setup_tray(self):
        try:
            import pystray
            from PIL import Image, ImageDraw

            img = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
            draw = ImageDraw.Draw(img)
            draw.ellipse([4, 2, 28, 26], fill="#2196F3")
            draw.text((11, 6), "T", fill="white")

            menu = pystray.Menu(
                pystray.MenuItem("显示主窗口", lambda: self._show()),
                pystray.Menu.SEPARATOR,
                pystray.MenuItem("翻译透镜", lambda: self.lens_win.show()),
                pystray.MenuItem("划词翻译", lambda: self._do_selection()),
                pystray.MenuItem("输入翻译", lambda: self.input_win.show()),
                pystray.Menu.SEPARATOR,
                pystray.MenuItem("退出", lambda: self._quit()),
            )
            self.tray = pystray.Icon("trans", img, "翻译小助手", menu)
            threading.Thread(target=self.tray.run, daemon=True).start()
        except Exception as e:
            print(f"托盘: {e}")

    def _do_selection(self):
        from selection import translate_selection
        import tkinter.messagebox as mb

        result = translate_selection()
        if result:
            mb.showinfo("翻译结果", result["target"], parent=self.root)
        else:
            mb.showwarning("提示", "未检测到选中文字，请先选中文字再点划词翻译", parent=self.root)

    def _hide(self):
        self.root.withdraw()

    def _show(self):
        self.root.deiconify()
        self.root.lift()

    def _quit(self):
        if hasattr(self, "tray"):
            self.tray.stop()
        self.root.destroy()
        os._exit(0)

    def run(self):
        self.root.mainloop()


def main():
    app = App()
    app.run()


if __name__ == "__main__":
    main()
