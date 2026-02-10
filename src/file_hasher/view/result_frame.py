import tkinter as tk
from tkinter import ttk

class ResultFrame(ttk.Frame):
    def __init__(self, master, copy_func, compare_func):
        super().__init__(master, padding=8)
        self.vars = {
            'crc': tk.BooleanVar(value=True),
            'md5': tk.BooleanVar(value=True),
            'sha1': tk.BooleanVar(value=False),
            'sha256': tk.BooleanVar(value=False)
        }
        self.labels = {}
        
        for i, (algo, var) in enumerate(self.vars.items()):
            ttk.Checkbutton(self, variable=var, takefocus=False).grid(row=i, column=0, sticky="w", padx=4)
            ttk.Label(self, text=f"{algo.upper()}:").grid(row=i, column=1, sticky="w", padx=2)
            lbl = ttk.Label(self, text="-", anchor="w", cursor="hand2")
            lbl.grid(row=i, column=2, sticky="w", padx=4)
            self.labels[algo] = lbl
            
            # 바인딩
            lbl.bind("<Button-1>", lambda e, l=lbl: copy_func(l.cget("text")))
            lbl.bind("<Button-3>", lambda e, l=lbl: compare_func(l))

    def get_selected_algos(self):
        return [k for k, v in self.vars.items() if v.get()]

    def update_results(self, results):
        for k, lbl in self.labels.items():
            lbl.config(text=results.get(k, "-"))