import csv
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from classes.enums import TypePrestation


class ContratsPrestationsView(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.liste_contrats = []
        self._build()
        self.charger_contrats()

    def _build(self):
        frame_haut = tk.Frame(self)
        frame_haut.pack(fill="x", padx=10, pady=10)

        tk.Label(frame_haut, text="Contrats en cours", font=("Arial", 12, "bold")).pack(anchor="w")

        cols_contrats = ("ID", "Client", "Type", "Début", "Montant", "Statut")
        self.tree_contrats = ttk.Treeview(frame_haut, columns=cols_contrats, show="headings", height=6)
        for col in cols_contrats:
            self.tree_contrats.heading(col, text=col)
            self.tree_contrats.column(col, width=150)
        self.tree_contrats.pack(fill="x", pady=5)
        self.tree_contrats.bind("<<TreeviewSelect>>", self.afficher_prestations)

        frame_boutons = tk.Frame(self)
        frame_boutons.pack(anchor="w", padx=10, pady=5)

        ttk.Button(frame_boutons, text="Créer un contrat", command=self.ouvrir_formulaire_contrat).pack(side="left", padx=5)
        ttk.Button(
            frame_boutons,
            text="Exporter prestations CSV",
            command=self.exporter_prestations_csv
        ).pack(side="left", padx=5)

        frame_bas = tk.Frame(self)
        frame_bas.pack(fill="both", expand=True, padx=10, pady=10)

        tk.Label(frame_bas, text="Prestations du contrat sélectionné", font=("Arial", 12, "bold")).pack(anchor="w")

        cols_prest = ("ID", "Date prévue", "Lieu", "Type", "Photos", "Vidéos")
        self.tree_prestations = ttk.Treeview(frame_bas, columns=cols_prest, show="headings", height=8)
        for col in cols_prest:
            self.tree_prestations.heading(col, text=col)
            self.tree_prestations.column(col, width=150)
        self.tree_prestations.pack(fill="both", expand=True)

        frame_actions_prest = tk.Frame(self)
        frame_actions_prest.pack(fill="x", padx=10, pady=(0, 10))

        ttk.Button(frame_actions_prest, text="Nouvelle prestation", command=self.ouvrir_formulaire_prestation).pack(side="left", padx=5)
        ttk.Button(frame_actions_prest, text="Modifier prestation", command=self.modifier_prestation).pack(side="left", padx=5)
        ttk.Button(frame_actions_prest, text="Supprimer prestation", command=self.supprimer_prestation).pack(side="left", padx=5)

    def _to_int(self, value):
        try:
            txt = str(value).replace("€", "").strip()
            return int(float(txt))
        except Exception:
            return None

    def _safe_get(self, obj, attr_name, default=None):
        getter = f"get_{attr_name}"
        if hasattr(obj, getter):
            try:
                return getattr(obj, getter)()
            except Exception:
                pass
        if hasattr(obj, attr_name):
            return getattr(obj, attr_name)
        return default

    def _get_selected_contrat_id(self):
        selection = self.tree_contrats.selection()
        if not selection:
            return None
        valeurs = self.tree_contrats.item(selection[0], "values")
        return self._to_int(valeurs[0])

    def _get_selected_prestation_id(self):
        selection = self.tree_prestations.selection()
        if not selection:
            return None
        valeurs = self.tree_prestations.item(selection[0], "values")
        return self._to_int(valeurs[0])

    def charger_contrats(self):
        for row in self.tree_contrats.get_children():
            self.tree_contrats.delete(row)

        try:
            from classes.Contrat import Contrat
            contrats = Contrat.leDAOContrat.find_en_cours()
        except Exception:
            contrats = []

        self.liste_contrats = contrats

        for c in contrats:
            if isinstance(c, dict):
                cid = c.get("idContrat")
                client = c.get("client")
                tcontrat = c.get("typeContrat")
                ddeb = c.get("dateDebut")
                montant = c.get("montantGlobal")
                statut = c.get("statutContrat")
            else:
                cid = self._safe_get(c, "idContrat")
                client = self._safe_get(c, "client")
                tcontrat = self._safe_get(c, "typeContrat")
                ddeb = self._safe_get(c, "dateDebut")
                montant = self._safe_get(c, "montantGlobal")
                statut = self._safe_get(c, "statutContrat")

            self.tree_contrats.insert("", "end", values=(
                cid,
                client,
                tcontrat,
                ddeb,
                f"{montant} €" if montant is not None else "",
                statut
            ))

    def _charger_prestations_par_contrat(self, id_contrat):
        try:
            from classes.Prestation import Prestation
            return Prestation.leDAOPrestation.find_by_contrat_or_devis(id_contrat)
        except Exception:
            return []

    def _get_selected_contrat_client_id(self, id_contrat):
        try:
            from classes.Contrat import Contrat
            return Contrat.leDAOContrat.find_id_client_by_contrat_or_devis(id_contrat)
        except Exception:
            return None

    def afficher_prestations(self, _event=None):
        id_contrat = self._get_selected_contrat_id()
        if id_contrat is None:
            return

        for row in self.tree_prestations.get_children():
            self.tree_prestations.delete(row)

        prestations = self._charger_prestations_par_contrat(id_contrat)

        for p in prestations:
            type_p = p.get_typePrestation()
            type_val = type_p.value if hasattr(type_p, "value") else type_p
            self.tree_prestations.insert("", "end", values=(
                p.get_idPrestation(),
                p.get_datePrevue(),
                p.get_lieu(),
                type_val,
                p.get_nbPhotosPrevues(),
                p.get_nbVideosPrevues()
            ))

    def ouvrir_formulaire_prestation(self, prestation=None):
        id_contrat = self._get_selected_contrat_id()
        if id_contrat is None:
            messagebox.showwarning("Attention", "Sélectionnez d'abord un contrat.")
            return

        fenetre = tk.Toplevel(self)
        fenetre.title("Nouvelle prestation" if prestation is None else "Modifier prestation")
        fenetre.geometry("420x600")
        fenetre.resizable(False, True)
        def champ(label, valeur=""):
            tk.Label(fenetre, text=label).pack(pady=(6, 0))
            e = tk.Entry(fenetre, width=35)
            e.pack()
            if valeur is not None:
                e.insert(0, str(valeur))
            return e

        e_date_prevue = champ("Date prévue (AAAA-MM-JJ)", self._safe_get(prestation, "datePrevue", ""))
        e_date_effective = champ("Date effective (AAAA-MM-JJ)", self._safe_get(prestation, "dateEffective", ""))
        e_lieu = champ("Lieu", self._safe_get(prestation, "lieu", ""))
        e_nb_photos = champ("Nombre photos prévues", self._safe_get(prestation, "nbPhotosPrevues", "0"))
        e_nb_videos = champ("Nombre vidéos prévues", self._safe_get(prestation, "nbVideosPrevues", "0"))

        tk.Label(fenetre, text="Type prestation").pack(pady=(6, 0))
        valeurs_types = [t.value for t in TypePrestation]
        combo_type = ttk.Combobox(fenetre, values=valeurs_types, state="readonly", width=32)
        combo_type.pack()
        valeur_type_init = self._safe_get(prestation, "typePrestation", "")
        if hasattr(valeur_type_init, "value"):
            valeur_type_init = valeur_type_init.value
        if valeur_type_init in valeurs_types:
            combo_type.set(valeur_type_init)
        elif valeurs_types:
            combo_type.current(0)

        def sauvegarder():
            try:
                from classes.Prestation import Prestation

                type_val = combo_type.get()
                type_enum = TypePrestation(type_val)

                id_client_contrat = self._get_selected_contrat_client_id(id_contrat)
                if id_client_contrat is None:
                    messagebox.showerror("Erreur", "Impossible de déterminer le client du contrat sélectionné.")
                    return

                obj = Prestation(
                    e_date_prevue.get() or None,
                    e_date_effective.get() or None,
                    e_lieu.get() or None,
                    type_enum,
                    int(e_nb_photos.get() or 0),
                    int(e_nb_videos.get() or 0),
                    id_contrat,
                    id_client_contrat,
                    self._safe_get(prestation, "idPrestation", None)
                )

                if prestation is None:
                    Prestation.leDAOPrestation.insert_prestation(obj)
                    messagebox.showinfo("Succès", "Prestation créée.")
                else:
                    Prestation.leDAOPrestation.update_prestation(obj)
                    messagebox.showinfo("Succès", "Prestation modifiée.")

                fenetre.destroy()
                self.afficher_prestations()
            except Exception as ex:
                messagebox.showerror("Erreur", str(ex))

        ttk.Button(fenetre,text="Enregistrer",command=sauvegarder).pack(pady=12)

    def modifier_prestation(self):
        id_prestation = self._get_selected_prestation_id()
        if id_prestation is None:
            messagebox.showwarning("Attention", "Sélectionnez une prestation à modifier.")
            return
        try:
            from classes.Prestation import Prestation
            prestation = Prestation.leDAOPrestation.find_prestation(id_prestation)
            if prestation is None:
                messagebox.showerror("Erreur", "Prestation introuvable.")
                return
            self.ouvrir_formulaire_prestation(prestation=prestation)
        except Exception as ex:
            messagebox.showerror("Erreur", str(ex))

    def supprimer_prestation(self):
        id_prestation = self._get_selected_prestation_id()
        if id_prestation is None:
            messagebox.showwarning("Attention", "Sélectionnez une prestation à supprimer.")
            return

        if not messagebox.askyesno("Confirmation", "Supprimer cette prestation ?"):
            return

        try:
            from classes.Prestation import Prestation
            p = Prestation.leDAOPrestation.find_prestation(id_prestation)
            if p is None:
                messagebox.showerror("Erreur", "Prestation introuvable.")
                return
            Prestation.leDAOPrestation.delete_prestation(p)
            messagebox.showinfo("Succès", "Prestation supprimée.")
            self.afficher_prestations()
        except Exception as ex:
            messagebox.showerror("Erreur", str(ex))

    def ouvrir_formulaire_contrat(self):
        fenetre = tk.Toplevel(self)
        fenetre.title("Nouveau contrat")
        fenetre.geometry("400x760")

        tk.Label(fenetre, text="ID du devis accepté :").pack(pady=3)
        devis_combo = ttk.Combobox(fenetre, state="readonly", width=30)
        devis_combo.pack()

        devis_acceptes = self._charger_devis_acceptes_sans_contrat()
        devis_ids = [str(d.get_idDevis()) for d in devis_acceptes]
        devis_combo["values"] = devis_ids
        if devis_ids:
            devis_combo.current(0)

        tk.Label(fenetre, text="Date de début (AAAA-MM-JJ) :").pack(pady=3)
        entry_debut = tk.Entry(fenetre, width=30)
        entry_debut.pack()

        tk.Label(fenetre, text="Durée (mois) :").pack(pady=3)
        entry_duree = tk.Entry(fenetre, width=30)
        entry_duree.pack()

        tk.Label(fenetre, text="Nb publications prévues :").pack(pady=3)
        entry_nbpub = tk.Entry(fenetre, width=30)
        entry_nbpub.pack()

        tk.Label(fenetre, text="Montant global (€) :").pack(pady=3)
        entry_montant = tk.Entry(fenetre, width=30)
        entry_montant.pack()

        tk.Label(fenetre, text="Conditions de paiement :").pack(pady=3)
        entry_conditions = tk.Entry(fenetre, width=30)
        entry_conditions.pack()

        tk.Label(fenetre, text="Périodicité :").pack(pady=3)
        perio_var = tk.StringVar(value="mensuelle")
        for val in ["hebdomadaire", "mensuelle", "annuelle"]:
            tk.Radiobutton(fenetre, text=val.capitalize(), variable=perio_var, value=val).pack()

        tk.Label(fenetre, text="Type de contrat :").pack(pady=3)
        type_var = tk.StringVar(value="autre")
        for val, lbl in [
            ("communication_reguliere", "Comm. régulière"),
            ("mariage", "Mariage"),
            ("evenement_pro", "Évén. pro"),
            ("autre", "Autre")
        ]:
            tk.Radiobutton(fenetre, text=lbl, variable=type_var, value=val).pack()

        def valider():
            try:
                from classes.Contrat import Contrat
                from classes.enums import Periodicite, TypeContrat
                c = Contrat(
                    dateDebut=entry_debut.get(),
                    montantGlobal=float(entry_montant.get()),
                    idDevis=int(devis_combo.get()),
                    duree=int(entry_duree.get()),
                    nbPublicationsPrevues=int(entry_nbpub.get()),
                    periodicite=Periodicite(perio_var.get()),
                    typeContrat=TypeContrat(type_var.get()),
                    conditionsPaiement=entry_conditions.get()
                )
                c.ajouterContrat()
                messagebox.showinfo("Succès", "Contrat créé.")
                fenetre.destroy()
                self.charger_contrats()
            except Exception as ex:
                messagebox.showerror("Erreur", str(ex))

        tk.Label(fenetre, text="").pack(pady=10)

        ttk.Button(fenetre, text="Créer le contrat", command=valider).pack(pady=15)

    def _charger_devis_acceptes_sans_contrat(self):
        try:
            from classes.Devis import Devis
            if hasattr(Devis.leDAODevis, "find_sans_contrat"):
                return Devis.leDAODevis.find_sans_contrat()
            if hasattr(Devis.leDAODevis, "find_all"):
                devis = Devis.leDAODevis.find_all()
                return [d for d in devis if d.get_statut_valeur() == "accepte"]
            return []
        except Exception:
            return []

    def exporter_prestations_csv(self):
        selection = self.tree_contrats.selection()
        if not selection:
            messagebox.showwarning("Attention", "Sélectionnez un contrat.")
            return

        valeurs = self.tree_contrats.item(selection[0], "values")
        id_contrat = self._to_int(valeurs[0])
        if id_contrat is None:
            messagebox.showwarning("Attention", "Impossible de déterminer l'ID contrat sélectionné.")
            return
        client = valeurs[1]

        path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV", "*.csv")],
            initialfile=f"prestations_contrat_{id_contrat}.csv"
        )
        if not path:
            return

        try:
            prestations = self._charger_prestations_par_contrat(id_contrat)
            with open(path, "w", newline="", encoding="utf-8-sig") as f:
                w = csv.writer(f, delimiter=";")
                w.writerow(["ID", "Client", "Contrat ID", "Lieu", "Type", "Date Prévue", "Photos", "Vidéos"])
                for p in prestations:
                    type_p = p.get_typePrestation()
                    type_val = type_p.value if hasattr(type_p, "value") else type_p
                    w.writerow([
                        p.get_idPrestation(),
                        client,
                        id_contrat,
                        p.get_lieu(),
                        type_val,
                        p.get_datePrevue(),
                        p.get_nbPhotosPrevues(),
                        p.get_nbVideosPrevues()
                    ])
            messagebox.showinfo("Succès", f"Export réussi :\n{path}")
        except Exception as ex:
            messagebox.showerror("Erreur", str(ex))
