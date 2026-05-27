import tkinter as tk
from tkinter import ttk
from translator import translate


class InputWindow:
    def __init__(self):
        self.win = tk.Toplevel()
        self.win.title("翻译小助手 - 输入翻译")
        self.win.geometry("480x380")
        self.win.attributes("-topmost", True)
        self.win.protocol("WM_DELETE_WINDOW", self.hide)
        self.win.withdraw()

        self._build_ui()

    def _build_ui(self):
        frame = ttk.Frame(self.win, padding=10)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="输入要翻译的文字：").pack(anchor="w")

        self.input_text = tk.Text(frame, height=6, font=("Microsoft YaHei", 11), wrap="word")
        self.input_text.pack(fill="x", pady=(5, 10))
        self.input_text.bind("<Control-Return>", lambda e: self._do_translate())

        btn_frame = ttk.Frame(frame)
        btn_frame.pack(fill="x")
        ttk.Button(btn_frame, text="翻译 (Ctrl+Enter)", command=self._do_translate).pack(side="left")
        ttk.Button(btn_frame, text="清空", command=self._clear).pack(side="left", padx=5)

        ttk.Label(frame, text="翻译结果：").pack(anchor="w", pady=(10, 0))

        self.result_text = tk.Text(frame, height=8, font=("Microsoft YaHei", 11), wrap="word")
        self.result_text.pack(fill="both", expand=True, pady=(5, 0))

    def _do_translate(self):
        text = self.input_text.get("1.0", "end-1c").strip()
        if not text:
            return
        result = translate(text)
        self.result_text.delete("1.0", "end")
        self.result_text.insert("1.0", result["target"])

    def _clear(self):
        self.input_text.delete("1.0", "end")
        self.result_text.delete("1.0", "end")

    def show(self):
        self.win.deiconify()
        self.win.lift()
        self.input_text.focus_set()

    def hide(self):
        self.win.withdraw()


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    app = InputWindow()
    app.show()
    root.mainloop()
