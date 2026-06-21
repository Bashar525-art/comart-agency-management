import tkinter as tk
from tkinter import ttk
from dao.FactureDAO import FactureDAO
from classes.Facture import Facture
from dao.PaiementDAO import PaiementDAO
from dao.ContratDAO import ContratDAO
from classes.enums import EtatFacture
from datetime import datetime
from decimal import Decimal
from classes.Paiement import Paiement
from classes.Client import Client
from dao.ClientDAO import ClientDAO
import tkinter.messagebox as mb
import csv


class FactureView(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.leDaoFacture = FactureDAO()
        self.leDAOPaiement = PaiementDAO()
        self.leDAOContrat = ContratDAO()
        self.leDAOClient = ClientDAO()

        self.liste_facture = self.leDaoFacture.select_facture(Facture(None, None, None, None, None, None))
        self.liste_contrat = self.leDAOContrat.find_all()

        self._build_ui()

    def get_attr(self, obj, name, default=None):
        if hasattr(obj, name):
            return getattr(obj, name)
        getter = f"get_{name}"
        if hasattr(obj, getter):
            try:
                return getattr(obj, getter)()
            except Exception:
                return default
        return default

    def _build_ui(self):
        # 30% partie gauche, 70% partie droite
        self.grid_columnconfigure(0, weight=3)
        self.grid_columnconfigure(1, weight=7)
        self.grid_rowconfigure(0, weight=1)

        self.frame_left = tk.Frame(self, bg="lightgray")
        self.frame_left.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)

        self.frame_left.grid_rowconfigure(0, weight=1)
        self.frame_left.grid_columnconfigure(0, weight=1)

        # Listbox Contrat
        self.listbox = tk.Listbox(self.frame_left, width=50, height=20)
        self.listbox.grid(row=0, column=0, sticky="nsew")
        for c in self.liste_contrat:
            self.listbox.insert(tk.END, f"Id Contrat : {c.idContrat}")

        # Scrollbar idContrat
        scrollbar_left = ttk.Scrollbar(self.frame_left, orient="vertical", command=self.listbox.yview)
        scrollbar_left.grid(row=0, column=1, sticky="nsew")
        self.listbox.configure(yscrollcommand=scrollbar_left.set)

        self.frame_right = tk.Frame(self)
        self.frame_right.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

        # Historique facture
        titre_facture = tk.Label(self.frame_right, text="Historique facture", font=("Arial", 14, "bold"))
        titre_facture.grid(row=0, column=0, pady=(0, 10))

        # Treeview factures
        self.frame_right.grid_rowconfigure(1, weight=1)
        self.frame_right.grid_columnconfigure(0, weight=1)

        self.tree_facture = ttk.Treeview(
            self.frame_right,
            columns=("idFacture", "numeroFacture", "dateEmission", "montantTotal", "etatFacture", "idContrat"),
            show="headings"
        )
        self.tree_facture.heading("idFacture", text="Id")
        self.tree_facture.heading("numeroFacture", text="Numero")
        self.tree_facture.heading("dateEmission", text="Date emission")
        self.tree_facture.heading("montantTotal", text="Montant total")
        self.tree_facture.heading("etatFacture", text="Etat Facture")
        self.tree_facture.heading("idContrat", text="Id contrat")
        self.tree_facture.grid(row=1, column=0, sticky="nsew")

        scrollbar_facture = ttk.Scrollbar(self.frame_right, orient="vertical", command=self.tree_facture.yview)
        scrollbar_facture.grid(row=1, column=1, sticky="ns")
        self.tree_facture.configure(yscrollcommand=scrollbar_facture.set)

        # Historique paiements
        titre_paiement = tk.Label(self.frame_right, text="Historique Paiement", font=("Arial", 14, "bold"))
        titre_paiement.grid(row=2, column=0, pady=(0, 10))

        # Treeview historique paiement
        self.tree_paiement = ttk.Treeview(
            self.frame_right,
            columns=("idPaiement", "datePaiement", "montant", "idFacture"),
            show="headings"
        )
        self.tree_paiement.heading("idPaiement", text="Id")
        self.tree_paiement.heading("datePaiement", text="datePaiement")
        self.tree_paiement.heading("montant", text="montant")
        self.tree_paiement.heading("idFacture", text="idFacture")
        self.tree_paiement.grid(row=3, column=0, sticky="nsew")

        scrollbar_paiement = ttk.Scrollbar(self.frame_right, orient="vertical", command=self.tree_paiement.yview)
        scrollbar_paiement.grid(row=3, column=1, sticky="ns")
        self.tree_paiement.configure(yscrollcommand=scrollbar_paiement.set)

        boutonf = ttk.Button(self, text="Nouvelle facture", command=self.ouvrir_formulairefacture, padding=(35, 20))
        boutonf.grid(row=1, column=0, sticky="nsew")

        boutonp = ttk.Button(self, text="Nouveau paiement", command=self.ouvrir_formulairepaiement, padding=(35, 20))
        boutonp.grid(row=2, column=0, sticky="nsew")

        boutoncsv = ttk.Button(self.frame_right, text="Exporter en csv", command=self.exporter_csv, padding=(55, 20))
        boutoncsv.grid(row=4, column=0, sticky="nsew", pady=15)

        self.listbox.bind("<<ListboxSelect>>", self.on_select)

    def exporter_csv(self):
        fenetre_csv = tk.Toplevel(self)
        fenetre_csv.title("Export factures CSV")
        fenetre_csv.geometry("290x200")
        clients = self.leDAOClient.select_client(Client(None, None, None, None, None, None, None))

        liste_client = [client.get_idClient() for client in clients]
        ttk.Label(fenetre_csv, text="Id utilisateur").grid(row=0, column=0, sticky="nsew")
        box_client = ttk.Combobox(fenetre_csv, values=liste_client, state="readonly")
        box_client.grid(row=1, column=0)
        ttk.Label(fenetre_csv, text="Sélection client").grid(row=2, column=0, sticky="nsew")

        def exporter():
            if not box_client.get():
                mb.showerror("Erreur", "Sélectionnez un client")
                return
            facturesclient = self.leDaoFacture.select_factures_par_client(int(box_client.get()))
            if facturesclient == []:
                mb.showerror("Erreur", "Le client n'est lié à aucune facture")
            else:
                with open("facture.csv", "w", newline="", encoding="utf-8") as fichier:
                    writer = csv.writer(fichier, delimiter=";")
                    writer.writerow(["ID", "Numéro", "Date émission", "Montant", "Etat", "ID Contrat"])
                    for f in facturesclient:
                        writer.writerow([
                            self.get_attr(f, "idFacture"),
                            self.get_attr(f, "numeroFacture"),
                            self.get_attr(f, "dateEmission"),
                            self.get_attr(f, "montantTotal"),
                            self.get_attr(f, "etatFacture"),
                            self.get_attr(f, "idContrat")
                        ])
                mb.showinfo("Succès", "Export CSV terminé : facture.csv")

        valider = ttk.Button(fenetre_csv, text="exporter", command=exporter)
        valider.grid(row=8, column=1, sticky="nsew")

    def ouvrir_formulairefacture(self):
        fenetre_ajout = tk.Toplevel(self)
        fenetre_ajout.title("Nouvelle facture")
        fenetre_ajout.geometry("290x200")
        contrats = self.leDAOContrat.find_all()
        liste_contrat = [contrat.get_idContrat() for contrat in contrats]

        ttk.Label(fenetre_ajout, text="idContrat:").grid(row=0, column=1, sticky="nsew")
        choix_contrat = ttk.Combobox(fenetre_ajout, values=liste_contrat, state="readonly")
        choix_contrat.grid(row=1, column=1)

        ttk.Label(fenetre_ajout, text="Numero Facture:").grid(row=0, column=0, sticky="nsew")
        numFacture = ttk.Entry(fenetre_ajout)
        numFacture.grid(row=1, column=0, sticky="nsew")
        ttk.Label(fenetre_ajout, text="Date emission :").grid(row=2, column=0, sticky="nsew")
        date = ttk.Entry(fenetre_ajout)
        date.grid(row=3, column=0, sticky="nsew")
        ttk.Label(fenetre_ajout, text="Montant total :").grid(row=4, column=0, sticky="nsew")
        montant = ttk.Entry(fenetre_ajout)
        montant.grid(row=5, column=0, sticky="nsew")
        ttk.Label(fenetre_ajout, text="Etat Facture:").grid(row=3, column=1, sticky="nsew")
        choix_statut = ttk.Combobox(fenetre_ajout, values=[etat.value for etat in EtatFacture], state="readonly")
        choix_statut.grid(row=4, column=1, sticky="nsew")

        anuler = ttk.Button(fenetre_ajout, text="Annuler", command=fenetre_ajout.destroy)
        anuler.grid(row=8, column=0, sticky="nsew")

        def valider():
            try:
                date_emission = datetime.strptime(date.get(), "%Y-%m-%d").date()
                montant_total = Decimal(montant.get())
                etat = EtatFacture(choix_statut.get())
                idcontrat = int(choix_contrat.get())
                nouvFacture = Facture(numFacture.get(), date_emission, montant_total, etat, idcontrat)
                self.leDaoFacture.insert_facture(nouvFacture)
                mb.showinfo("Succès", "Facture ajoutée")
                fenetre_ajout.destroy()
            except ValueError:
                mb.showerror("Erreur de saisie", "Veuillez remplier correctement tous les champs")
            except Exception as e:
                mb.showerror("Erreur", f"une erreur est survenue: {e}")

        valider_btn = ttk.Button(fenetre_ajout, text="Valider", command=valider)
        valider_btn.grid(row=8, column=1, sticky="nsew")

    def ouvrir_formulairepaiement(self):
        fenetre_ajoutf = tk.Toplevel(self)
        fenetre_ajoutf.title("Nouveau paiement")
        fenetre_ajoutf.geometry("290x200")

        ttk.Label(fenetre_ajoutf, text="Id Facture").grid(row=0, column=0, sticky="nsew")

        self.liste_facture = self.leDaoFacture.select_facture(Facture(None, None, None, None, None, None))
        listef = [facture.get_idFacture() for facture in self.liste_facture]
        choix_facture = ttk.Combobox(fenetre_ajoutf, values=listef, state="readonly")
        choix_facture.grid(row=1, column=0)

        ttk.Label(fenetre_ajoutf, text="date Paiement").grid(row=2, column=0, sticky="nsew")
        date = ttk.Entry(fenetre_ajoutf)
        date.grid(row=3, column=0, sticky="nsew")
        ttk.Label(fenetre_ajoutf, text="montant").grid(row=0, column=1, sticky="nsew")
        montant = ttk.Entry(fenetre_ajoutf)
        montant.grid(row=1, column=1, sticky="nsew")
        anuler = ttk.Button(fenetre_ajoutf, text="Annuler", command=fenetre_ajoutf.destroy)
        anuler.grid(row=4, column=0, sticky="nsew")

        def valider():
            try:
                date_Paiement = datetime.strptime(date.get(), "%Y-%m-%d").date()
                montant_total = Decimal(montant.get())
                idfacture = int(choix_facture.get())
                nouvPaiement = Paiement(date_Paiement, montant_total, idfacture)
                self.leDAOPaiement.insert_paiement(nouvPaiement)
                mb.showinfo("Succès", "Paiement ajouté")
                fenetre_ajoutf.destroy()
            except ValueError:
                mb.showerror("Erreur de saisie", "Veuillez remplier correctement tous les champs")
            except Exception as e:
                mb.showerror("Erreur", f"une erreur est survenue: {e}")

        valider_btn = ttk.Button(fenetre_ajoutf, text="Valider", command=valider)
        valider_btn.grid(row=4, column=1, sticky="nsew")

    def on_select(self, _event):
        index = self.listbox.curselection()
        if not index:
            return

        contrat_selection = self.liste_contrat[index[0]]
        resultats_facture = self.leDaoFacture.select_facture(
            Facture(None, None, None, None, contrat_selection.get_idContrat())
        )

        for item in self.tree_facture.get_children():
            self.tree_facture.delete(item)
        for item in self.tree_paiement.get_children():
            self.tree_paiement.delete(item)

        for f in resultats_facture:
            fid = self.get_attr(f, "idFacture")
            self.tree_facture.insert("", "end", values=(
                fid,
                self.get_attr(f, "numeroFacture"),
                self.get_attr(f, "dateEmission"),
                self.get_attr(f, "montantTotal"),
                self.get_attr(f, "etatFacture"),
                self.get_attr(f, "idContrat")
            ))
            resultats_paiement = self.leDAOPaiement.find_by_facture(fid)
            for p in resultats_paiement:
                self.tree_paiement.insert("", "end", values=(
                    self.get_attr(p, "idPaiement"),
                    self.get_attr(p, "datePaiement"),
                    self.get_attr(p, "montant"),
                    self.get_attr(p, "idFacture")
                ))


def facture_View():
    root = tk.Tk()
    root.title("Liste factures")
    root.geometry("1500x800")
    root.resizable(False, False)

    vue = FactureView(root)
    vue.pack(expand=True, fill="both")

    root.mainloop()
