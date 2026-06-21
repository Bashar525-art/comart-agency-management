from tkinter import messagebox
from app.services.auth_service import AuthService


class LoginController:
    def __init__(self, on_login_success):
        self.on_login_success = on_login_success

    def login(self, email: str, password: str):
        user = AuthService.authenticate(email, password)
        if user:
            self.on_login_success(user)
            return True
        messagebox.showerror("Erreur", "Email ou mot de passe incorrect.")
        return False
