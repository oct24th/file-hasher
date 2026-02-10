import tkinter as tk
from tkinter import ttk

class InfoFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master, padding=8)
        ttk.Label(self, text="선택한 항목 정보").pack(anchor="w")
        self.info_text = tk.Text(self, height=6, wrap="word")
        self.info_text.pack(fill="both", expand=True)

    def display(self, text):
        self.info_text.delete("1.0", tk.END)
        self.info_text.insert(tk.END, text)

    def get_text(self):
        return self.info_text.get("1.0", tk.END)