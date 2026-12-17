import re
import secrets
import string
import tkinter as tk
from tkinter import messagebox, ttk


def check_password_strength(password: str) -> dict:
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters (12+ recommended).")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Include at least one number (0-9).")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Include at least one special character (!@#$...).")

    if score <= 2:
        strength, color = "Weak", "#e74c3c"
    elif score <= 4:
        strength, color = "Moderate", "#f39c12"
    elif score == 5:
        strength, color = "Strong", "#2ecc71"
    else:
        strength, color = "Very Strong", "#1abc9c"

    return {
        "strength": strength,
        "score": score,
        "color": color,
        "feedback": feedback,
    }


def generate_strong_password(length: int = 16) -> str:
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
    while True:
        password = "".join(secrets.choice(alphabet) for _ in range(length))
        if (
            any(c.islower() for c in password)
            and any(c.isupper() for c in password)
            and any(c.isdigit() for c in password)
            and any(c in "!@#$%^&*()-_=+" for c in password)
        ):
            return password


class PasswordToolkitApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Password Strength Checker & Generator")
        self.root.geometry("460x520")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self.build_ui()

    def build_ui(self):
        # Title
        title = tk.Label(
            self.root,
            text="Password Toolkit",
            font=("Segoe UI", 18, "bold"),
            bg="#1e1e2e",
            fg="#cdd6f4",
        )
        title.pack(pady=(20, 5))

        subtitle = tk.Label(
            self.root,
            text="Check security or generate a strong password",
            font=("Segoe UI", 10),
            bg="#1e1e2e",
            fg="#a6adc8",
        )
        subtitle.pack(pady=(0, 20))

        # --- Password Check Section ---
        input_frame = tk.Frame(self.root, bg="#1e1e2e")
        input_frame.pack(fill="x", padx=30)

        tk.Label(
            input_frame,
            text="Enter or Generate Password:",
            font=("Segoe UI", 10, "bold"),
            bg="#1e1e2e",
            fg="#cdd6f4",
        ).pack(anchor="w")

        entry_row = tk.Frame(input_frame, bg="#1e1e2e")
        entry_row.pack(fill="x", pady=(6, 10))

        self.pwd_var = tk.StringVar()
        self.pwd_entry = tk.Entry(
            entry_row,
            textvariable=self.pwd_var,
            font=("Consolas", 12),
            bg="#313244",
            fg="#cdd6f4",
            insertbackground="#cdd6f4",
            relief="flat",
            show="*",
        )
        self.pwd_entry.pack(side="left", fill="x", expand=True, ipady=7, padx=(0, 8))

        self.show_var = tk.BooleanVar(value=False)
        show_btn = tk.Checkbutton(
            entry_row,
            text="Show",
            variable=self.show_var,
            command=self.toggle_password,
            bg="#1e1e2e",
            fg="#cdd6f4",
            selectcolor="#313244",
            activebackground="#1e1e2e",
            activeforeground="#cdd6f4",
        )
        show_btn.pack(side="right")

        btn_row = tk.Frame(input_frame, bg="#1e1e2e")
        btn_row.pack(fill="x", pady=(0, 15))

        check_btn = tk.Button(
            btn_row,
            text="Check Strength",
            command=self.on_check,
            font=("Segoe UI", 10, "bold"),
            bg="#89b4fa",
            fg="#11111b",
            relief="flat",
            cursor="hand2",
            pady=6,
        )
        check_btn.pack(side="left", fill="x", expand=True, padx=(0, 5))

        copy_btn = tk.Button(
            btn_row,
            text="Copy",
            command=self.on_copy,
            font=("Segoe UI", 10, "bold"),
            bg="#45475a",
            fg="#cdd6f4",
            relief="flat",
            cursor="hand2",
            pady=6,
            width=8,
        )
        copy_btn.pack(side="left", padx=(0, 5))

        reset_btn = tk.Button(
            btn_row,
            text="Reset",
            command=self.on_reset,
            font=("Segoe UI", 10, "bold"),
            bg="#f38ba8",
            fg="#11111b",
            relief="flat",
            cursor="hand2",
            pady=6,
            width=8,
        )
        reset_btn.pack(side="right")

        # Strength Meter
        self.result_label = tk.Label(
            input_frame,
            text="Strength: — (0/6)",
            font=("Segoe UI", 11, "bold"),
            bg="#1e1e2e",
            fg="#a6adc8",
        )
        self.result_label.pack(anchor="w")

        self.progress = ttk.Progressbar(input_frame, maximum=6, value=0)
        self.progress.pack(fill="x", pady=(6, 10))

        self.feedback_box = tk.Text(
            input_frame,
            height=6,
            font=("Segoe UI", 9),
            bg="#313244",
            fg="#cdd6f4",
            relief="flat",
            wrap="word",
            state="disabled",
            padx=8,
            pady=8,
        )
        self.feedback_box.pack(fill="x", pady=(0, 20))

        # --- Generator Section ---
        sep = tk.Frame(self.root, height=1, bg="#45475a")
        sep.pack(fill="x", padx=30, pady=(0, 15))

        gen_frame = tk.Frame(self.root, bg="#1e1e2e")
        gen_frame.pack(fill="x", padx=30)

        len_row = tk.Frame(gen_frame, bg="#1e1e2e")
        len_row.pack(fill="x", pady=(0, 10))

        tk.Label(
            len_row,
            text="Password Length:",
            font=("Segoe UI", 10),
            bg="#1e1e2e",
            fg="#cdd6f4",
        ).pack(side="left")

        self.length_var = tk.IntVar(value=16)
        length_slider = tk.Scale(
            len_row,
            from_=8,
            to=32,
            orient="horizontal",
            variable=self.length_var,
            bg="#1e1e2e",
            fg="#cdd6f4",
            highlightthickness=0,
            troughcolor="#313244",
        )
        length_slider.pack(side="right", fill="x", expand=True, padx=(10, 0))

        gen_btn = tk.Button(
            gen_frame,
            text="Generate Strong Password",
            command=self.on_generate,
            font=("Segoe UI", 10, "bold"),
            bg="#a6e3a1",
            fg="#11111b",
            relief="flat",
            cursor="hand2",
            pady=8,
        )
        gen_btn.pack(fill="x")

    def toggle_password(self):
        self.pwd_entry.config(show="" if self.show_var.get() else "*")

    def on_check(self):
        pwd = self.pwd_var.get()
        if not pwd:
            messagebox.showwarning("Empty Input", "Please enter a password first.")
            return

        res = check_password_strength(pwd)
        self.result_label.config(
            text=f"Strength: {res['strength']} ({res['score']}/6)",
            fg=res["color"],
        )
        self.progress["value"] = res["score"]

        self.feedback_box.config(state="normal")
        self.feedback_box.delete("1.0", tk.END)
        if res["feedback"]:
            self.feedback_box.insert(tk.END, "Suggestions:\n")
            for tip in res["feedback"]:
                self.feedback_box.insert(tk.END, f" • {tip}\n")
        else:
            self.feedback_box.insert(
                tk.END, "Great job! Your password meets all security criteria."
            )
        self.feedback_box.config(state="disabled")

    def on_generate(self):
        length = self.length_var.get()
        new_pwd = generate_strong_password(length)
        self.pwd_var.set(new_pwd)
        self.show_var.set(True)
        self.toggle_password()
        self.on_check()

    def on_copy(self):
        pwd = self.pwd_var.get()
        if not pwd:
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(pwd)
        messagebox.showinfo("Copied", "Password copied to clipboard!")

    def on_reset(self):
        self.pwd_var.set("")
        self.show_var.set(False)
        self.toggle_password()
        self.length_var.set(16)
        self.result_label.config(text="Strength: — (0/6)", fg="#a6adc8")
        self.progress["value"] = 0

        self.feedback_box.config(state="normal")
        self.feedback_box.delete("1.0", tk.END)
        self.feedback_box.config(state="disabled")
        self.pwd_entry.focus_set()


if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordToolkitApp(root)
    root.mainloop()
