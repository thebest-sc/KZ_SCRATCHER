import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
from core.ai_brain import AIBrain
from core.planner import Planner
from core.task_manager import TaskManager
from config import APP_NAME

class KZScratcherApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title(APP_NAME)
        self.root.geometry("760x520")
        self.root.minsize(620, 420)
        self.planner = Planner(AIBrain())
        self.tasks = TaskManager()
        self._build()

    def _build(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        outer = ttk.Frame(self.root, padding=20)
        outer.pack(fill="both", expand=True)
        ttk.Label(outer, text="KZ_SCRATCHER", font=("Segoe UI", 23, "bold")).pack(anchor="w")
        ttk.Label(outer, text="Scratch oyun fikrini .sb3 projesine dönüştür.",
                  font=("Segoe UI", 10)).pack(anchor="w", pady=(3, 18))
        ttk.Label(outer, text="Nasıl bir oyun oluşturmak istiyorsun?").pack(anchor="w")
        self.prompt = tk.Text(outer, height=8, wrap="word", font=("Segoe UI", 11))
        self.prompt.pack(fill="x", pady=8)
        self.prompt.insert("1.0", "Ok tuşlarıyla hareket eden bir karakter oyunu yap.")
        ttk.Button(outer, text="Scratch projesi oluştur", command=self.generate).pack(anchor="e", pady=8)
        self.status = tk.StringVar(value="Hazır. Ollama yerel AI desteği isteğe bağlıdır.")
        ttk.Label(outer, textvariable=self.status, wraplength=700).pack(anchor="w", pady=10)
        ttk.Label(outer, text="İlk sürüm: bir oyuncu karakteri ve ok tuşlarıyla hareket üretir.",
                  foreground="#777777").pack(anchor="w")

    def generate(self):
        prompt = self.prompt.get("1.0", "end").strip()
        if not prompt:
            messagebox.showwarning(APP_NAME, "Önce oyun fikrini yaz.")
            return
        try:
            self.status.set("Oyun planlanıyor...")
            self.root.update_idletasks()
            spec = self.planner.create_plan(prompt)
            safe_name = "".join(c for c in spec.title if c.isalnum() or c in " _-").strip()
            output = filedialog.asksaveasfilename(
                title="Scratch projesini kaydet", defaultextension=".sb3",
                initialfile=(safe_name or "KZ_Game").replace(" ", "_") + ".sb3",
                filetypes=[("Scratch project", "*.sb3")]
            )
            if not output:
                self.status.set("İşlem iptal edildi.")
                return
            result = self.tasks.create_game(spec, output)
            self.status.set(f"Oluşturuldu: {output} | Sprite: {result['sprites']}")
            messagebox.showinfo(APP_NAME, "Scratch projesi oluşturuldu!\n\n" + output)
        except Exception as exc:
            self.status.set("Oluşturma başarısız.")
            messagebox.showerror(APP_NAME, str(exc))

    def run(self):
        self.root.mainloop()
