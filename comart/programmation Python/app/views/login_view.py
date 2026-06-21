import tkinter as tk
from tkinter import ttk


class LoginView(ttk.Frame):
    def __init__(self, master, on_login):
        super().__init__(master)
        self.on_login = on_login
        self._build()

    def _build(self):
        container = ttk.Frame(self)
        container.pack(expand=True)

        ttk.Label(
            container,
            text="Authentification Collaborateur",
            font=("Arial", 14, "bold")
        ).pack(pady=20)

        ttk.Label(container, text="Courriel professionnel :").pack(pady=5)
        self.entry_email = ttk.Entry(container, width=35)
        self.entry_email.pack()

        ttk.Label(container, text="Mot de passe :").pack(pady=5)
        self.entry_password = ttk.Entry(container, width=35, show="*")
        self.entry_password.pack()

        btn = ttk.Button(container, text="Se connecter", command=self._submit)
        btn.pack(pady=20)

        self.entry_password.bind("<Return>", lambda _e: self._submit())

    def _submit(self):
        self.on_login(self.entry_email.get(), self.entry_password.get())
