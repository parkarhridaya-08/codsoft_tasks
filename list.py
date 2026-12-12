import json
import random
import tkinter as tk
from pathlib import Path
from tkinter import font as tkfont


BG = "#F8F4F1"
CARD = "#FFFEFC"
INK = "#423D50"
MUTED = "#918A9B"
PINK = "#F5DDE4"
LAVENDER = "#E8E1F4"
MINT = "#DCEFE4"
YELLOW = "#F7EDCF"
LINE = "#EEE9EF"
PALETTE = ["#EFAEC1", "#BCA9D7", "#A8D6B7", "#F0D57D", "#9BCEDB"]

DATA_FILE = Path(__file__).with_name("pastel_todo_data.json")


class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("A Little To Do")
        self.root.geometry("680x760")
        self.root.minsize(440, 540)
        self.root.configure(bg=BG)
        self.name = ""
        self.tasks = []
        self.vars = {}
        self.confetti = []
        self.confetti_job = None

        self.heading_font = tkfont.Font(family="Georgia", size=29, weight="bold")
        self.body_font = tkfont.Font(family="Helvetica", size=11)
        self.small_font = tkfont.Font(family="Helvetica", size=10)
        self.build_welcome()

    def make_card(self, parent):
        card = tk.Frame(parent, bg=CARD, highlightbackground="#FFFFFF", highlightthickness=2)
        card.pack(fill="both", expand=True, padx=30, pady=30)
        return card

    def build_welcome(self):
        self.clear_screen()
        card = self.make_card(self.root)
        self.add_copyright(self.root)
        content = tk.Frame(card, bg=CARD)
        content.place(relx=0.5, rely=0.48, anchor="center", relwidth=0.78)

        tk.Label(content, text="A LITTLE SPACE FOR YOUR PLANS", bg=CARD,
                 fg="#A18BB4", font=("Helvetica", 9, "bold")).pack(anchor="w")
        tk.Label(content, text="Make room for\nwhat matters.", bg=CARD, fg=INK,
                 font=self.heading_font, justify="left", wraplength=440).pack(anchor="w", pady=(12, 8))
        tk.Label(content, text="Let’s start a fresh list. What should we call you?",
                 bg=CARD, fg=MUTED, font=self.body_font, wraplength=420,
                 justify="left").pack(anchor="w", pady=(0, 24))
        tk.Label(content, text="YOUR NAME", bg=CARD, fg=INK,
                 font=("Helvetica", 10, "bold")).pack(anchor="w", pady=(0, 7))

        self.name_entry = tk.Entry(content, font=self.body_font, bg="#FFFFFF", fg=INK,
                                   relief="flat", highlightthickness=1,
                                   highlightbackground=LINE, highlightcolor="#BCA9D7")
        self.name_entry.pack(fill="x", ipady=12)
        self.name_entry.bind("<Return>", lambda _event: self.start_list())

        tk.Button(content, text="Create my to do list  →", command=self.start_list,
                  bg=LAVENDER, fg=INK, activebackground="#DCD1EE", relief="flat",
                  cursor="hand2", font=("Helvetica", 11, "bold"), pady=12).pack(
                      fill="x", pady=(14, 0))
        self.name_entry.focus_set()

    def build_list(self):
        self.clear_screen()
        page = tk.Frame(self.root, bg=BG)
        page.pack(fill="both", expand=True)
        card = self.make_card(page)
        self.card = card

        top = tk.Frame(card, bg=CARD)
        top.pack(fill="x", padx=32, pady=(28, 0))
        tk.Label(top, text="YOUR GENTLE LITTLE PLANNER", bg=CARD,
                 fg="#A18BB4", font=("Helvetica", 9, "bold")).pack(side="left")
        tk.Button(top, text="Create new list", command=self.new_list,
                  bg="#FFFFFF", fg=MUTED, activebackground=BG, relief="flat",
                  cursor="hand2", font=self.small_font).pack(side="right")

        tk.Label(card, text=f"{self.name}’s to do list", bg=CARD, fg=INK,
                 font=self.heading_font, anchor="w").pack(fill="x", padx=32, pady=(14, 0))
        date_text = __import__("datetime").date.today().strftime("%A, %B %-d")
        tk.Label(card, text=date_text, bg=CARD, fg=MUTED,
                 font=self.small_font, anchor="w").pack(fill="x", padx=34, pady=(4, 20))

        form = tk.Frame(card, bg=CARD)
        form.pack(fill="x", padx=32)
        self.task_entry = tk.Entry(form, font=self.body_font, bg="#FFFFFF", fg=INK,
                                   relief="flat", highlightthickness=1,
                                   highlightbackground=LINE, highlightcolor="#BCA9D7")
        self.task_entry.pack(side="left", fill="x", expand=True, ipady=11)
        self.task_entry.bind("<Return>", lambda _event: self.add_task())
        tk.Button(form, text="Add task", command=self.add_task, bg=MINT, fg=INK,
                  activebackground="#CBE5D5", relief="flat", cursor="hand2",
                  font=("Helvetica", 10, "bold"), padx=14, pady=9).pack(side="left", padx=(9, 0))

        self.list_area = tk.Frame(card, bg=CARD)
        self.list_area.pack(fill="both", expand=True, padx=32, pady=(8, 0))
        self.render_tasks()
        tk.Label(card, text="One little step at a time  ✿", bg=CARD, fg=MUTED,
                 font=("Georgia", 11)).pack(pady=(8, 22))
        self.add_copyright(page)
        self.task_entry.focus_set()

    def add_copyright(self, parent):
        copyright_label = tk.Label(
            parent,
            text="© Hridaya Paresh Parkar",
            bg=BG,
            fg="#918A9B",
            font=("Helvetica", 9)
        )
        copyright_label.place(relx=0.5, rely=0.985, anchor="s")

    def clear_screen(self):
        for child in self.root.winfo_children():
            child.destroy()

    def start_list(self):
        entered = self.name_entry.get().strip()
        if not entered:
            self.name_entry.focus_set()
            return
        self.name = entered
        try:
            saved = json.loads(DATA_FILE.read_text(encoding="utf-8"))
            self.tasks = saved.get(self.name.casefold(), [])
        except (OSError, json.JSONDecodeError, AttributeError):
            self.tasks = []
        self.build_list()

    def save(self):
        try:
            all_data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            all_data = {}
        all_data[self.name.casefold()] = self.tasks
        DATA_FILE.write_text(json.dumps(all_data, ensure_ascii=False, indent=2), encoding="utf-8")

    def add_task(self):
        text = self.task_entry.get().strip()
        if not text:
            self.task_entry.focus_set()
            return
        self.tasks.append({"text": text, "done": False})
        self.task_entry.delete(0, "end")
        self.save()
        self.render_tasks()
        self.task_entry.focus_set()

    def toggle_task(self, task):
        task["done"] = not task["done"]
        self.save()
        self.render_tasks()
        if task["done"]:
            self.show_confetti()

    def delete_task(self, task):
        self.tasks.remove(task)
        self.save()
        self.render_tasks()

    def render_tasks(self):
        for child in self.list_area.winfo_children():
            child.destroy()
        self.vars.clear()
        pending = [task for task in self.tasks if not task.get("done")]
        done = [task for task in self.tasks if task.get("done")]
        self.add_section("STILL TO DO", len(pending), YELLOW)
        if pending:
            for task in pending:
                self.add_task_row(task)
        else:
            self.empty_note("Nothing waiting for you right now  🌷")
        self.add_section("ALL DONE", len(done), MINT)
        if done:
            for task in done:
                self.add_task_row(task)
        else:
            self.empty_note("Finished tasks will bloom here.")

    def add_section(self, title, count, color):
        row = tk.Frame(self.list_area, bg=CARD)
        row.pack(fill="x", pady=(17, 8))
        tk.Label(row, text=title, bg=CARD, fg="#777386",
                 font=("Helvetica", 9, "bold")).pack(side="left")
        tk.Label(row, text=str(count), bg=color, fg=INK,
                 font=("Helvetica", 9, "bold"), padx=7, pady=2).pack(side="left", padx=8)

    def empty_note(self, text):
        tk.Label(self.list_area, text=text, bg="#FCFAFC", fg="#AAA5B1",
                 font=self.small_font, pady=12, relief="flat").pack(fill="x", pady=2)

    def add_task_row(self, task):
        row = tk.Frame(self.list_area, bg="#FCFAFC", highlightbackground=LINE,
                       highlightthickness=1)
        row.pack(fill="x", pady=3)
        variable = tk.BooleanVar(value=task.get("done", False))
        self.vars[id(task)] = variable
        check = tk.Checkbutton(row, variable=variable, command=lambda t=task: self.toggle_task(t),
                               bg="#FCFAFC", activebackground="#FCFAFC",
                               selectcolor=LAVENDER, highlightthickness=0)
        check.pack(side="left", padx=(7, 0), pady=4)
        task_font = tkfont.Font(family="Helvetica", size=10,
                                overstrike=bool(task.get("done")))
        tk.Label(row, text=task["text"], bg="#FCFAFC",
                 fg="#AAA5B1" if task.get("done") else INK,
                 font=task_font, anchor="w", justify="left", wraplength=400).pack(
                     side="left", fill="x", expand=True, pady=10)
        tk.Button(row, text="×", command=lambda t=task: self.delete_task(t),
                  bg="#FCFAFC", fg=MUTED, activebackground="#FCFAFC", relief="flat",
                  cursor="hand2", font=("Helvetica", 16)).pack(side="right", padx=8)

    def new_list(self):
        self.tasks = []
        self.save()
        self.render_tasks()
        self.task_entry.focus_set()

    def show_confetti(self):
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        if width < 100 or height < 100:
            return

        # Measure the card's center in window coordinates so the burst starts
        # in the middle of the page, not at the left edge.
        center_x = (
            self.card.winfo_rootx() - self.root.winfo_rootx()
            + self.card.winfo_width() // 2
        )
        center_y = (
            self.card.winfo_rooty() - self.root.winfo_rooty()
            + self.card.winfo_height() // 2
        )
        pieces = []
        for _ in range(90):
            x = center_x + random.randint(-18, 18)
            y = center_y + random.randint(-12, 12)
            color = random.choice(PALETTE)
            piece = tk.Label(self.root, text=random.choice(("✦", "✿", "•")),
                             bg=BG, fg=color, font=("Helvetica", random.randint(10, 17), "bold"))
            piece.place(x=x, y=y)
            pieces.append((piece, random.uniform(-7, 7), random.uniform(-8, 2)))

        def animate(frame=0):
            if frame >= 48:
                for piece, _drift, _speed in pieces:
                    piece.destroy()
                return
            for piece, drift, speed in pieces:
                if piece.winfo_exists():
                    piece.place(x=piece.winfo_x() + int(drift),
                                y=piece.winfo_y() + int(speed + frame * 0.45))
            self.confetti_job = self.root.after(25, lambda: animate(frame + 1))

        animate()


if __name__ == "__main__":
    window = tk.Tk()
    TodoApp(window)
    window.mainloop()
