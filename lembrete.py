import json
import tkinter as tk
from tkinter import messagebox, ttk
import tkinter.font as tkfont
from pathlib import Path
from datetime import date

APP_DIR = Path(__file__).resolve().parent
TASKS_FILE = APP_DIR / "tasks.txt"
SCHEDULE_FILE = APP_DIR / "schedule.json"
STATE_FILE = APP_DIR / "state.json"

WIDTH_COMPACT = 320
HEIGHT_COMPACT = 96
WIDTH_EXPANDED = 400
HEIGHT_EXPANDED = 320


def load_tasks_file():
    if not TASKS_FILE.exists():
        TASKS_FILE.write_text("", encoding="utf-8")
        return []
    text = TASKS_FILE.read_text(encoding="utf-8")
    tasks = [line.strip() for line in text.splitlines() if line.strip()]
    return tasks


def save_tasks_file(tasks):
    TASKS_FILE.write_text("\n".join(tasks), encoding="utf-8")


def load_schedule():
    if not SCHEDULE_FILE.exists():
        return None
    try:
        return json.loads(SCHEDULE_FILE.read_text(encoding="utf-8"))
    except Exception:
        return None


def load_state():
    if not STATE_FILE.exists():
        state = {"removed": {}, "added": {}}
        STATE_FILE.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
        return state
    try:
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    except Exception:
        return {"removed": {}, "added": {}}


def save_state(state):
    STATE_FILE.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")


def get_today_key():
    return date.today().isoformat()


def get_today_tasks():
    today = get_today_key()
    schedule = load_schedule()
    state = load_state()
    if schedule:
        if today in schedule:
            base = schedule[today][:]
        else:
            base = []
    else:
        base = load_tasks_file()
    removed = set(state.get("removed", {}).get(today, []))
    added = state.get("added", {}).get(today, [])
    result = [t for t in base if t not in removed]
    result.extend(added)
    return result


class ReminderWidget(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Lembrete")
        self.overrideredirect(True)
        self.attributes("-alpha", 0.98)
        self.geometry(f"{WIDTH_COMPACT}x{HEIGHT_COMPACT}+50+50")
        self.update_idletasks()
        self.attributes("-topmost", True)
        self.lift()
        self.after(200, lambda: self.attributes("-topmost", False))

        self.is_expanded = False
        self._drag_data = {"x": 0, "y": 0}

        # Theme
        self.bg_color = "#0d47a1"
        self.accent_color = "#1e88e5"
        self.text_color = "#ffffff"
        self.bg_transparent = "#1a1a1a"
        
        available_fonts = list(tkfont.families())
        self.font_family = "Segoe UI" if "Segoe UI" in available_fonts else (available_fonts[0] if available_fonts else "Helvetica")
        self.font_title = tkfont.Font(family=self.font_family, size=11, weight="bold")
        self.font_body = tkfont.Font(family=self.font_family, size=10)

        self.style = ttk.Style(self)
        try:
            self.style.theme_use('clam')
        except Exception:
            pass
        self.style.configure('Accent.TButton', background=self.accent_color, foreground=self.bg_color, borderwidth=0, focusthickness=0, padding=(6, 2))
        self.style.map('Accent.TButton', background=[('active', '#1976d2'), ('pressed', '#1565c0')])
        self.style.configure('Flat.TEntry', fieldbackground='#0a3a7a', foreground=self.text_color, bordercolor='#0d47a1')
        self.style.configure('Custom.Horizontal.TProgressbar', troughcolor='#0a3a7a', background=self.accent_color, bordercolor=self.bg_color, lightcolor=self.accent_color, darkcolor='#1565c0')

        # Transparent background
        try:
            self.config(bg=self.bg_transparent)
            self.wm_attributes('-transparentcolor', self.bg_transparent)
        except Exception:
            self.config(bg='#08172a')

        self._build_ui()
        self.refresh()

    def _build_ui(self):
        # Main container
        self.main_frame = tk.Frame(self, bg=self.bg_color, bd=0, relief=tk.FLAT)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.main_frame.bind('<ButtonPress-1>', self._on_start_move)
        self.main_frame.bind('<B1-Motion>', self._on_move)

        # Header
        self.header = tk.Frame(self.main_frame, bg=self.bg_color)
        self.header.pack(fill=tk.X, padx=12, pady=(12, 6))
        self.header.bind('<ButtonPress-1>', self._on_start_move)
        self.header.bind('<B1-Motion>', self._on_move)

        self.lbl_date = tk.Label(self.header, text=self._date_text(), font=self.font_title, bg=self.bg_color, fg=self.text_color)
        self.lbl_date.pack(side=tk.LEFT)
        self.lbl_date.bind('<ButtonPress-1>', self._on_start_move)
        self.lbl_date.bind('<B1-Motion>', self._on_move)

        btn_toggle = ttk.Button(self.header, text="☰", width=3, command=self.toggle, style='Accent.TButton')
        btn_toggle.pack(side=tk.RIGHT, padx=(4, 0))

        btn_close = ttk.Button(self.header, text="✕", width=3, command=self.destroy, style='Accent.TButton')
        btn_close.pack(side=tk.RIGHT)

        # Separator
        separator = tk.Frame(self.main_frame, height=1, bg='#1b5e8c')
        separator.pack(fill=tk.X, padx=12, pady=(0, 10))

        # Body (task display)
        self.body = tk.Frame(self.main_frame, bg=self.bg_color)
        self.body.pack(fill=tk.BOTH, expand=True, padx=12)

        self.lbl_task = tk.Label(self.body, text="", font=self.font_body, bg=self.bg_color, fg=self.text_color, wraplength=WIDTH_COMPACT - 40, justify=tk.LEFT)
        self.lbl_task.pack(anchor=tk.W)

        # Expanded area (hidden by default)
        self.expanded_frame = tk.Frame(self.main_frame, bg=self.bg_color)

        self.listbox = tk.Listbox(self.expanded_frame, width=52, height=8, bd=0, bg="#0f3f7a", fg=self.text_color, highlightthickness=0, activestyle="none", font=self.font_body, selectmode=tk.SINGLE)
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.listbox.bind('<Double-Button-1>', self._on_remove_double_click)

        scrollbar = ttk.Scrollbar(self.expanded_frame, orient=tk.VERTICAL, command=self.listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.listbox.config(yscrollcommand=scrollbar.set)

        entry_frame = tk.Frame(self.expanded_frame, bg=self.bg_color)
        entry_frame.pack(fill=tk.X, padx=0, pady=(10, 0))
        self.entry = ttk.Entry(entry_frame, style='Flat.TEntry')
        self.entry.config(font=self.font_body)
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        btn_add = ttk.Button(entry_frame, text="Adicionar", command=self._add, style='Accent.TButton')
        btn_add.pack(side=tk.LEFT, padx=(8, 0))

        # Footer
        self.footer = tk.Frame(self.main_frame, bg=self.bg_color)
        self.footer.pack(fill=tk.X, padx=12, pady=(10, 12))
        
        tip = tk.Label(self.footer, text="Duplo-clique para remover", font=(self.font_body.cget('family'), 8), bg=self.bg_color, fg=self.text_color)
        tip.pack(side=tk.LEFT)

        self.progress_var = tk.DoubleVar(value=0.0)
        self.progress = ttk.Progressbar(self.footer, orient='horizontal', mode='determinate', variable=self.progress_var, length=120, style='Custom.Horizontal.TProgressbar')
        self.progress.pack(side=tk.RIGHT, padx=(6, 0))
        
        self.progress_label = tk.Label(self.footer, text="0%", font=(self.font_body.cget('family'), 9), bg=self.bg_color, fg=self.text_color)
        self.progress_label.pack(side=tk.RIGHT)
    def _date_text(self):
        return date.today().strftime("%a %d/%m/%Y")

    def _on_start_move(self, event):
        self._drag_data['x'] = event.x_root - self.winfo_x()
        self._drag_data['y'] = event.y_root - self.winfo_y()

    def _on_move(self, event):
        x = event.x_root - self._drag_data['x']
        y = event.y_root - self._drag_data['y']
        self.geometry(f"+{x}+{y}")

    def _adjust_compact_height(self):
        self.update_idletasks()
        label_h = self.lbl_task.winfo_reqheight()
        header_h = self.header.winfo_reqheight()
        footer_h = self.footer.winfo_reqheight()
        extra = 40
        desired_h = header_h + label_h + footer_h + extra
        max_h = 180
        new_h = max(HEIGHT_COMPACT, min(desired_h, max_h))
        self.geometry(f"{WIDTH_COMPACT}x{new_h}")

    def toggle(self):
        if self.is_expanded:
            self.is_expanded = False
            self.expanded_frame.pack_forget()
            self.geometry(f"{WIDTH_COMPACT}x{HEIGHT_COMPACT}")
        else:
            self.is_expanded = True
            self.expanded_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(6, 10))
            self.geometry(f"{WIDTH_EXPANDED}x{HEIGHT_EXPANDED}")

    def refresh(self):
        tasks = get_today_tasks()
        if not tasks:
            self.lbl_task.config(text="Sem tarefas para hoje.")
            self.listbox.delete(0, tk.END)
            self._update_progress(0, 0)
            if not self.is_expanded:
                self._adjust_compact_height()
            return
        
        self.lbl_task.config(text=tasks[0])
        self.listbox.delete(0, tk.END)
        for t in tasks:
            self.listbox.insert(tk.END, t)
        
        self._recalculate_progress()
        if not self.is_expanded:
            self._adjust_compact_height()

    def _add(self):
        text = self.entry.get().strip()
        if not text:
            return
        today = get_today_key()
        schedule = load_schedule()
        if schedule and today in schedule:
            state = load_state()
            state.setdefault('added', {}).setdefault(today, []).append(text)
            save_state(state)
        else:
            tasks = load_tasks_file()
            tasks.append(text)
            save_tasks_file(tasks)
        self.entry.delete(0, tk.END)
        self.refresh()

    def _on_remove_double_click(self, event):
        sel = self.listbox.curselection()
        if not sel:
            return
        idx = sel[0]
        task = self.listbox.get(idx)
        if not messagebox.askyesno('Confirmar', f'Remover tarefa: {task}?'):
            return
        today = get_today_key()
        schedule = load_schedule()
        if schedule and today in schedule:
            state = load_state()
            state.setdefault('removed', {}).setdefault(today, []).append(task)
            added = state.get('added', {}).get(today, [])
            if task in added:
                added.remove(task)
            save_state(state)
        else:
            tasks = load_tasks_file()
            if task in tasks:
                tasks.remove(task)
                save_tasks_file(tasks)
        self.refresh()

    def _recalculate_progress(self):
        today = get_today_key()
        schedule = load_schedule()
        state = load_state()
        if schedule and today in schedule:
            base = schedule[today]
        else:
            base = load_tasks_file()
        total = len(base) if base else 0
        removed = len(state.get('removed', {}).get(today, []))
        if total == 0:
            pct = 0
        else:
            pct = int((removed / total) * 100)
        self._update_progress(removed, pct)

    def _update_progress(self, removed_count, pct):
        try:
            self.progress_var.set(pct)
            self.progress['maximum'] = 100
            self.progress_label.config(text=f"{pct}%")
        except Exception:
            pass


if __name__ == '__main__':
    app = ReminderWidget()
    app.mainloop()
