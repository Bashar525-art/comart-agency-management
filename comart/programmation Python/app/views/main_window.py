from tkinter import ttk
from app.views.dashboard_view import DashboardView
from app.views.clients_devis_view import ClientsDevisView
from app.views.contrats_prestations_view import ContratsPrestationsView
from app.views.facture_view import FactureView


class MainWindow(ttk.Frame):
    def __init__(self, master, user=None, on_logout=None):
        super().__init__(master)
        self.user = user
        self.on_logout = on_logout
        self._build()

    def _build(self):
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(expand=True, fill="both")

        self.tab_dashboard = DashboardView(
            self.notebook,
            user=self.user,
            on_logout=self.on_logout
        )
        self.tab_clients = ClientsDevisView(self.notebook, user=self.user)
        self.tab_contrats = ContratsPrestationsView(self.notebook)
        self.tab_facture = FactureView(self.notebook)

        self.notebook.add(self.tab_dashboard, text="Dashboard")
        self.notebook.add(self.tab_clients, text="Clients & Devis")
        self.notebook.add(self.tab_contrats, text="Contrats & Prestations")
        self.notebook.add(self.tab_facture, text="Factures")
