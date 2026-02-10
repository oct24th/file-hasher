import tkinter as tk
from tkinter import ttk

class ListFrame(ttk.Frame):
    def __init__(self, master, on_select, on_double_click):
        super().__init__(master, padding=8)
        self.listbox = tk.Listbox(
            self, 
            selectmode="browse", 
            activestyle="none",
            selectbackground="#0078d7",  # 선택된 항목의 배경색 (Windows 스타일 파란색)
            selectforeground="white",    # 선택된 항목의 글자색
            font=("Malgun Gothic", 10)   # 가독성 좋은 폰트 설정
        )
        self.listbox.pack(side="left", fill="both", expand=True)
        
        scroll = ttk.Scrollbar(self, orient="vertical", command=self.listbox.yview)
        scroll.pack(side="left", fill="y")
        self.listbox.config(yscrollcommand=scroll.set)
        
        self.listbox.bind("<<ListboxSelect>>", on_select)
        self.listbox.bind("<Double-Button-1>", on_double_click)