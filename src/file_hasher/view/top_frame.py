import tkinter as tk
from tkinter import ttk, filedialog
from pathlib import Path

class TopFrame(ttk.Frame):
    def __init__(self, master, on_refresh):
        super().__init__(master, padding=8)
        self.on_refresh = on_refresh
        
        ttk.Label(self, text="디렉토리 경로").pack(side="left")
        self.entry_path = ttk.Entry(self)
        self.entry_path.pack(side="left", fill="x", expand=True, padx=6)
        self.entry_path.bind("<Return>", lambda e: self.on_refresh())

        ttk.Button(self, text="폴더 선택", command=self.choose_folder).pack(side="left", padx=4)
        ttk.Button(self, text="상위 폴더", command=self.go_up).pack(side="left", padx=4)
        ttk.Button(self, text="새로고침", command=lambda: self.on_refresh()).pack(side="left")

    def choose_folder(self):
        d = filedialog.askdirectory(initialdir=self.entry_path.get() or ".")
        if d:
            self.set_path(d)
            self.on_refresh()

    def go_up(self):
        current = Path(self.entry_path.get().strip() or ".").resolve()
        self.set_path(current.parent)
        self.on_refresh()

    def get_path(self):
        return self.entry_path.get().strip() or "."

    def set_path(self, path):
        self.entry_path.config(state="normal")
        self.entry_path.delete(0, tk.END)
        self.entry_path.insert(0, str(path))