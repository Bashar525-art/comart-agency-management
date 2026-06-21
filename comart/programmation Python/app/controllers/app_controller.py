from app.controllers.login_controller import LoginController
from app.views.login_view import LoginView
from app.views.main_window import MainWindow


class AppController:
    def __init__(self, root):
        self.root = root
        self.root.title("Com'Art - Gestion d'Agence")
        self.root.geometry("1100x700")
        self.current_view = None
        self.current_user = None

        self.login_controller = LoginController(self._on_login_success)

    def start(self):
        self._show_login()

    def _clear_current_view(self):
        if self.current_view is not None:
            self.current_view.destroy()
            self.current_view = None

    def _show_login(self):
        self._clear_current_view()
        self.current_view = LoginView(
            self.root,
            on_login=self.login_controller.login
        )
        self.current_view.pack(expand=True, fill="both")

    def _on_login_success(self, user):
        self.current_user = user
        self._show_main_window()

    def _show_main_window(self):
        self._clear_current_view()
        self.current_view = MainWindow(
            self.root,
            user=self.current_user,
            on_logout=self._logout
        )
        self.current_view.pack(expand=True, fill="both")

    def _logout(self):
        self.current_user = None
        self._show_login()
