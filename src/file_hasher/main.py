import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
import threading
import time
from .utils import list_dir, compute_hashes
from .view import TopFrame, ListFrame, InfoFrame, ResultFrame

class FileHashApp:
    def __init__(self):
        self.win = tk.Tk()
        self.win.title("파일 해시 계산기")
        self.win.geometry("760x750")

        # 프레임 생성
        self.top = TopFrame(self.win, self.refresh_list)
        self.top.pack(fill="x")
        
        self.list = ListFrame(self.win, self.on_select, self.on_double_click)
        self.list.pack(fill="both", expand=True)
        
        self.info = InfoFrame(self.win)
        self.info.pack(fill="both")
        
        self.result = ResultFrame(self.win, self.copy_to_clipboard, self.compare_hash)
        self.result.pack(fill="both")

        self.status_var = tk.StringVar(value="대기중")
        ttk.Label(self.win, textvariable=self.status_var, relief="sunken", anchor="w").pack(fill="x", side="bottom", padx=8, pady=(0, 8))

        # 초기화
        self.top.set_path(Path.cwd())
        self.refresh_list()

        self.status_timer = None  # 타이머 ID를 저장할 변수 추가
    
    def set_status(self, message, timeout=3000):
        """상태 메시지를 설정하고 일정 시간 후 초기화하는 통합 함수"""
        # 1. 이미 돌아가는 타이머가 있다면 취소
        if self.status_timer:
            self.win.after_cancel(self.status_timer)
        
        self.status_var.set(message)
        
        # 2. 새로운 타이머 시작 (ID 저장)
        self.status_timer = self.win.after(timeout, self.reset_status)

    def reset_status(self):
        """상태를 대기중으로 복구"""
        self.status_var.set("대기중")
        self.status_timer = None  # 타이머 종료 후 초기화

    def refresh_list(self):
        path = Path(self.top.get_path()).resolve()
        items = list_dir(path)
        self.list.listbox.delete(0, tk.END)
        
        if items is None:
            self.info.display(f"유효하지 않은 경로: {path}")
            return
            
        if path.parent != path:
            self.list.listbox.insert(tk.END, " ..")
        for it in items:
            self.list.listbox.insert(tk.END, f" {it.name}{('/' if it.is_dir() else '')}")
        self.info.display(f"경로: {path}\n항목 수: {len(items)}")

    def on_select(self, event):
        sel = self.list.listbox.curselection()
        if not sel: return
        
        name = self.list.listbox.get(sel[0]).strip()
        path = Path(self.top.get_path()).resolve()
        target = path.parent if name == ".." else path / name.rstrip("/")
        
        info = f"이름: {target.name}\n전체경로: {target.resolve()}\n종류: {'디렉토리' if target.is_dir() else '파일'}\n"
        if target.is_file():
            info += f"크기: {target.stat().st_size} 바이트\n"
            info += f"수정시간: {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(target.stat().st_mtime))}\n"

        old_text = self.info.get_text()

        if(old_text.strip() != info.strip()): 
            algos = self.result.get_selected_algos()
            self.result.update_results({a: "-" for a in algos})        
        
        self.info.display(info)

    def on_double_click(self, event):
        sel = self.list.listbox.curselection()
        if not sel: return
        
        name = self.list.listbox.get(sel[0]).strip()
        path = Path(self.top.get_path()).resolve()
        target = path.parent if name == ".." else path / name.rstrip("/")

        if target.is_dir():
            self.top.set_path(target)
            self.refresh_list()
        elif target.is_file():
            self.start_hash_thread(target)

    def start_hash_thread(self, target):
        algos = self.result.get_selected_algos()
        if not algos:
            messagebox.showinfo("알림", "알고리즘을 선택하세요.")
            return

        self.status_var.set("계산 중...")
        self.result.update_results({a: "계산중..." for a in algos})

        def worker():
            try:
                res = compute_hashes(target, algos)
                self.win.after(0, lambda: self.finish_hash(res))
            except Exception as e:
                estr = str(e)
                self.win.after(0, lambda: messagebox.showerror("오류", estr))

        threading.Thread(target=worker, daemon=True).start()

    def finish_hash(self, results):
        self.result.update_results(results)
        self.set_status("완료", 2000)

    def copy_to_clipboard(self, value):
        if not value or value == "-": return
        self.win.clipboard_clear()
        self.win.clipboard_append(value)
        self.set_status("복사됨", 2000)

    def compare_hash(self, label):
        try:
            cb = self.win.clipboard_get().strip().lower()
            val = label.cget("text").strip().lower()
            if cb == val:
                self.set_status("OK", 2000)
            else:
                self.set_status(f"불일치(클립보드: {cb})", 5000)
        except:
            pass

    def run(self):
        self.win.mainloop()

def main():
    app = FileHashApp()
    app.run()

if __name__ == "__main__":
    main()