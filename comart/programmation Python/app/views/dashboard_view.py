from tkinter import ttk


class DashboardView(ttk.Frame):
    def __init__(self, master, user=None, on_logout=None):
        super().__init__(master)
        self.user = user
        self.on_logout = on_logout
        self._build()

    def _build(self):
        top_bar = ttk.Frame(self)
        top_bar.pack(fill="x", padx=10, pady=10)

        ttk.Button(
            top_bar,
            text="Déconnexion",
            command=self._handle_logout
        ).pack(side="right")

        content = ttk.Frame(self)
        content.pack(expand=True)

        ttk.Label(
            content,
            text="Tableau de bord",
            font=("Arial", 14, "bold")
        ).pack(pady=20)

        ttk.Label(
            content,
            text=self._welcome_text()
        ).pack()

    def _welcome_text(self):
        if self.user is None:
            return "Bienvenue"

        for getter in ("get_nom", "get_prenom"):
            if not hasattr(self.user, getter):
                continue

        nom = ""
        prenom = ""
        try:
            if hasattr(self.user, "get_nom"):
                nom = (self.user.get_nom() or "").strip()
            if hasattr(self.user, "get_prenom"):
                prenom = (self.user.get_prenom() or "").strip()
        except Exception:
            return "Bienvenue"

        full_name = f"{prenom} {nom}".strip()
        return f"Bienvenue {full_name}" if full_name else "Bienvenue"

    def _handle_logout(self):
        if callable(self.on_logout):
            self.on_logout()
