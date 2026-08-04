import tkinter as tk
from tkinter import ttk

from password_checker import check_password_strength

STRENGTH_COLORS = {
    "Very Weak 🚨": "#d64545",
    "Weak ❌": "#e08e2b",
    "Medium ⚠️": "#e0c72b",
    "Strong ✅": "#7cb342",
    "Very Strong 💪": "#2e7d32",
}


class PasswordCheckerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Strength Checker")
        self.root.geometry("440x520")
        self.root.resizable(False, False)
        self.root.configure(bg="#f4f4f4")

        self.show_password = tk.BooleanVar(value=False)

        self._build_ui()

    def _build_ui(self):
        pad = {"padx": 16, "pady": 6}

        title = tk.Label(
            self.root,
            text="Password Strength Checker",
            font=("Segoe UI", 16, "bold"),
            bg="#f4f4f4",
        )
        title.pack(pady=(20, 10))

        entry_frame = tk.Frame(self.root, bg="#f4f4f4")
        entry_frame.pack(fill="x", **pad)

        self.password_entry = tk.Entry(
            entry_frame, show="*", font=("Segoe UI", 12), relief="solid", bd=1
        )
        self.password_entry.pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 8))
        self.password_entry.bind("<KeyRelease>", self._on_password_change)

        show_check = tk.Checkbutton(
            entry_frame,
            text="Show",
            variable=self.show_password,
            command=self._toggle_visibility,
            bg="#f4f4f4",
        )
        show_check.pack(side="left")

        self.strength_bar = ttk.Progressbar(
            self.root, orient="horizontal", length=380, mode="determinate", maximum=6
        )
        self.strength_bar.pack(pady=(14, 4))

        self.strength_label = tk.Label(
            self.root, text="Strength: —", font=("Segoe UI", 12, "bold"), bg="#f4f4f4"
        )
        self.strength_label.pack(pady=(0, 14))

        checklist_frame = tk.LabelFrame(
            self.root, text="Criteria", font=("Segoe UI", 10, "bold"), bg="#f4f4f4", padx=10, pady=8
        )
        checklist_frame.pack(fill="x", **pad)

        self.criteria_labels = {}
        criteria_names = [
            ("length", "At least 12 characters"),
            ("uppercase", "Uppercase letters"),
            ("lowercase", "Lowercase letters"),
            ("digits", "Numbers"),
            ("special", "Special characters"),
            ("not_common", "Not a common password"),
            ("not_sequential", "No sequential patterns"),
            ("not_repeated", "No repeated characters"),
        ]
        for key, text in criteria_names:
            row = tk.Label(
                checklist_frame, text=f"○  {text}", anchor="w", font=("Segoe UI", 10), bg="#f4f4f4"
            )
            row.pack(fill="x", pady=1)
            self.criteria_labels[key] = row

        suggestions_frame = tk.LabelFrame(
            self.root, text="Suggestions", font=("Segoe UI", 10, "bold"), bg="#f4f4f4", padx=10, pady=8
        )
        suggestions_frame.pack(fill="both", expand=True, **pad)

        self.suggestions_text = tk.Text(
            suggestions_frame, height=6, wrap="word", font=("Segoe UI", 10),
            relief="flat", bg="#f4f4f4", state="disabled",
        )
        self.suggestions_text.pack(fill="both", expand=True)

        self._on_password_change()

    def _toggle_visibility(self):
        self.password_entry.config(show="" if self.show_password.get() else "*")

    def _on_password_change(self, event=None):
        password = self.password_entry.get()
        result = check_password_strength(password)

        self.strength_bar["value"] = result["score"]
        color = STRENGTH_COLORS.get(result["strength"], "#888888")
        self.strength_label.config(text=f"Strength: {result['strength']}", fg=color)
        style = ttk.Style()
        style.configure("TProgressbar", troughcolor="#e0e0e0", background=color)
        self.strength_bar.configure(style="TProgressbar")

        checks = {
            "length": result["length"] >= 12,
            "uppercase": result["uppercase"],
            "lowercase": result["lowercase"],
            "digits": result["digits"],
            "special": result["special"],
            "not_common": not result["common"],
            "not_sequential": not result["sequential"],
            "not_repeated": not result["repeated"],
        }
        for key, passed in checks.items():
            label = self.criteria_labels[key]
            symbol = "●" if passed else "○"
            color = "#2e7d32" if passed else "#888888"
            current_text = label.cget("text").split("  ", 1)[1]
            label.config(text=f"{symbol}  {current_text}", fg=color)

        self.suggestions_text.config(state="normal")
        self.suggestions_text.delete("1.0", tk.END)
        if result["suggestions"]:
            for item in result["suggestions"]:
                self.suggestions_text.insert(tk.END, f"•  {item}\n")
        else:
            self.suggestions_text.insert(tk.END, "Excellent! Your password meets all criteria.")
        self.suggestions_text.config(state="disabled")


def main():
    root = tk.Tk()
    app = PasswordCheckerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()