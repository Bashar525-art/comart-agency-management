import tkinter as tk
from tkinter import ttk, messagebox


class ClientsDevisView(ttk.Frame):
    def __init__(self, master, user=None):
        super().__init__(master)
        self.user = user
        self.liste_clients = []
        self._build()
        self.charger_clients()

    def _build(self):
        frame_gauche = tk.Frame(self)
        frame_gauche.pack(side="left", fill="y", padx=10, pady=10)

        tk.Label(frame_gauche, text="Clients", font=("Arial", 12, "bold")).pack()

        self.listbox_clients = tk.Listbox(frame_gauche, width=30, height=20)
        self.listbox_clients.pack(pady=5)
        self.listbox_clients.bind("<<ListboxSelect>>", self.afficher_devis_client)

        frame_btn_clients = tk.Frame(frame_gauche)
        frame_btn_clients.pack(pady=5)

        ttk.Button(frame_btn_clients, text="Supprimer client", command=self.supprimer_client).pack(side="left", padx=3)
        ttk.Button(frame_btn_clients, text="Nouveau client", command=self.ouvrir_formulaire_client).pack(side="left", padx=3)
        ttk.Button(frame_btn_clients, text="Modifier client", command=self.ouvrir_formulaire_modifier_client).pack(side="left", padx=3)

        frame_droite = tk.Frame(self)
        frame_droite.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        tk.Label(frame_droite, text="Devis du client sélectionné", font=("Arial", 12, "bold")).pack()

        cols = ("ID", "Description", "Montant", "Émission", "Validité", "Statut", "Collaborateur")
        self.tree_devis = ttk.Treeview(frame_droite, columns=cols, show="headings", height=10)
        for col in cols:
            self.tree_devis.heading(col, text=col)
            self.tree_devis.column(col, width=100)
        self.tree_devis.pack(pady=5, fill="both", expand=True)

        ttk.Button(frame_droite, text="Nouveau devis", command=self.ouvrir_formulaire_devis).pack(pady=5)

        frame_btn_devis = tk.Frame(frame_droite)
        frame_btn_devis.pack(pady=5)

        ttk.Button(frame_btn_devis, text="Modifier le devis", command=self.ouvrir_formulaire_modifier_devis).pack(side="left", padx=3)
        ttk.Button(
            frame_btn_devis,
            text="Accepter le devis",
            command=self.accepter_devis
        ).pack(side="left", padx=3)
        ttk.Button(
            frame_btn_devis,
            text="Refuser le devis",
            command=self.refuser_devis
        ).pack(side="left", padx=3)
        ttk.Button(
           frame_droite,
           text="Supprimer le devis",
           command=self.supprimer_devis
           ).pack(pady=5)
  
    def charger_clients(self):
        self.listbox_clients.delete(0, "end")
        self.liste_clients = []

        try:
            from classes.Client import Client
            clients = Client.leDAOClient.select_client(Client())
        except Exception:
            clients = []

        for c in clients:
            if c.get_raisonSociale():
                label = f"{c.get_raisonSociale()} — {c.get_statutClient()}"
            else:
                label = f"{c.get_prenom()} {c.get_nom()} — {c.get_statutClient()}"
            self.listbox_clients.insert("end", label)
            self.liste_clients.append(c)

    def afficher_devis_client(self, _event):
        selection = self.listbox_clients.curselection()
        if not selection:
            return

        client = self.liste_clients[selection[0]]
        self._rafraichir_devis(client.get_idClient())

    def _rafraichir_devis(self, id_client):
        for row in self.tree_devis.get_children():
            self.tree_devis.delete(row)

        devis_list = []
        try:
            from classes.Devis import Devis
            if hasattr(Devis.leDAODevis, "find_by_client"):
                devis_list = Devis.leDAODevis.find_by_client(id_client)
            else:
                devis_list = Devis.leDAODevis.select_devis(
                    Devis("", 0, "", "", id_client, 0)
                )
        except Exception:
            devis_list = []

        for d in devis_list:
            nom_collaborateur = self._get_collaborateur_display(d.get_idCollaborateur())
            self.tree_devis.insert("", "end", values=(
                d.get_idDevis(),
                d.get_description(),
                f"{d.get_montantTotal()} €",
                d.get_dateEmission(),
                d.get_dateValidite(),
                d.get_statut_valeur(),
                nom_collaborateur
            ))

    def accepter_devis(self):
        selection = self.tree_devis.selection()
        if not selection:
            messagebox.showwarning("Attention", "Sélectionnez un devis.")
            return

        valeurs = self.tree_devis.item(selection[0], "values")
        id_devis = int(valeurs[0])
        statut = valeurs[5]

        if statut != "en_attente":
            messagebox.showwarning("Attention", "Seul un devis 'en_attente' peut être accepté.")
            return

        try:
            from classes.Devis import Devis
            d = Devis.leDAODevis.find_devis(id_devis)
            d.accepter()
            messagebox.showinfo("Succès", f"Devis #{id_devis} accepté.")
            self.afficher_devis_client(None)
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    def supprimer_client(self):
        selection = self.listbox_clients.curselection()
        if not selection:
            messagebox.showwarning("Attention", "Sélectionnez un client.")
            return

        client = self.liste_clients[selection[0]]
        nom_client = client.get_raisonSociale() or f"{client.get_prenom()} {client.get_nom()}"

        confirmation = messagebox.askyesno(
            "Confirmation",
            f"Supprimer le client '{nom_client}' ?"
        )
        if not confirmation:
            return

        try:
            from classes.Client import Client
            ok = Client.leDAOClient.delete_client(client)
            if ok:
                messagebox.showinfo("Succès", "Client supprimé.")
                self.charger_clients()
                for row in self.tree_devis.get_children():
                    self.tree_devis.delete(row)
            else:
                messagebox.showerror("Erreur", "Suppression impossible.")
        except Exception as ex:
            messagebox.showerror("Erreur", str(ex))

    def ouvrir_formulaire_modifier_client(self):
        selection = self.listbox_clients.curselection()
        if not selection:
            messagebox.showwarning("Attention", "Sélectionnez un client à modifier.")
            return

        client = self.liste_clients[selection[0]]

        fenetre = tk.Toplevel(self)
        fenetre.title("Modifier client")
        fenetre.geometry("420x420")

        champs = ["Nom", "Prénom", "Raison sociale", "Adresse", "Téléphone", "Email"]
        valeurs = {
            "Nom": client.get_nom() or "",
            "Prénom": client.get_prenom() or "",
            "Raison sociale": client.get_raisonSociale() or "",
            "Adresse": client.get_adressePostale() or "",
            "Téléphone": client.get_telephone() or "",
            "Email": client.get_email() or ""
        }
        entries = {}

        for champ in champs:
            tk.Label(fenetre, text=f"{champ} :").pack(pady=3)
            e = tk.Entry(fenetre, width=32)
            e.insert(0, valeurs[champ])
            e.pack()
            entries[champ] = e

        tk.Label(fenetre, text="Statut :").pack(pady=3)
        statut_combo = ttk.Combobox(fenetre, values=["prospect", "client", "ancien"], state="readonly", width=29)
        statut_actuel = client.get_statutClient().value if client.get_statutClient() else "prospect"
        statut_combo.set(statut_actuel)
        statut_combo.pack()

        def valider():
            try:
                client.set_nom(entries["Nom"].get())
                client.set_prenom(entries["Prénom"].get())
                client.set_raisonSociale(entries["Raison sociale"].get())
                client.set_adressePostale(entries["Adresse"].get())
                client.set_telephone(entries["Téléphone"].get())
                client.set_email(entries["Email"].get())
                client.set_statutClient(statut_combo.get())

                ok = client.modifierClient()
                if ok:
                    messagebox.showinfo("Succès", "Client modifié.")
                    fenetre.destroy()
                    self.charger_clients()
                else:
                    messagebox.showerror("Erreur", "Modification impossible.")
            except Exception as ex:
                messagebox.showerror("Erreur", str(ex))

        ttk.Button(fenetre, text="Enregistrer", command=valider).pack(pady=15)

    def ouvrir_formulaire_client(self):
        fenetre = tk.Toplevel(self)
        fenetre.title("Nouveau client")
        fenetre.geometry("400x500")

        champs = ["Nom", "Prénom", "Raison sociale", "Adresse", "Téléphone", "Email"]
        entries = {}

        for champ in champs:
            tk.Label(fenetre, text=f"{champ} :").pack(pady=3)
            e = tk.Entry(fenetre, width=30)
            e.pack()
            entries[champ] = e

        tk.Label(fenetre, text="Statut :").pack(pady=3)
        statut_var = tk.StringVar(value="prospect")
        for val in ["prospect", "client", "ancien"]:
            tk.Radiobutton(fenetre, text=val.capitalize(), variable=statut_var, value=val).pack()

        def valider():
            try:
                from classes.Client import Client
                c = Client(
                    nom=entries["Nom"].get(),
                    prenom=entries["Prénom"].get(),
                    raisonSociale=entries["Raison sociale"].get(),
                    adressePostale=entries["Adresse"].get(),
                    telephone=entries["Téléphone"].get(),
                    email=entries["Email"].get(),
                    statut=statut_var.get()
                )
                c.ajouterClient()
                messagebox.showinfo("Succès", "Client ajouté.")
                fenetre.destroy()
                self.charger_clients()
            except Exception as ex:
                messagebox.showerror("Erreur", str(ex))

        ttk.Button(fenetre, text="Enregistrer", command=valider).pack(pady=15)

    def refuser_devis(self):
        selection = self.tree_devis.selection()
        if not selection:
            messagebox.showwarning("Attention", "Sélectionnez un devis.")
            return

        valeurs = self.tree_devis.item(selection[0], "values")
        id_devis = int(valeurs[0])
        statut = valeurs[5]

        if statut != "en_attente":
            messagebox.showwarning("Attention", "Seul un devis 'en_attente' peut être refusé.")
            return

        try:
            from classes.Devis import Devis
            d = Devis.leDAODevis.find_devis(id_devis)
            d.refuser()
            messagebox.showinfo("Succès", f"Devis #{id_devis} refusé.")
            self.afficher_devis_client(None)
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    def ouvrir_formulaire_modifier_devis(self):
        selection = self.tree_devis.selection()
        if not selection:
            messagebox.showwarning("Attention", "Sélectionnez un devis à modifier.")
            return

        valeurs = self.tree_devis.item(selection[0], "values")
        id_devis = int(valeurs[0])

        try:
            from classes.Devis import Devis
            d = Devis.leDAODevis.find_devis(id_devis)
        except Exception as ex:
            messagebox.showerror("Erreur", str(ex))
            return

        fenetre = tk.Toplevel(self)
        fenetre.title("Modifier devis")
        fenetre.geometry("420x420")

        champs = {
            "Description": tk.StringVar(value=d.get_description() or ""),
            "Nb photos": tk.StringVar(value=str(d.get_quantitePhotos() or 0)),
            "Nb vidéos": tk.StringVar(value=str(d.get_quantiteVideos() or 0)),
            "Montant total (€)": tk.StringVar(value=str(d.get_montantTotal() or "")),
            "Date émission": tk.StringVar(value=d.get_dateEmission() or ""),
            "Date validité": tk.StringVar(value=d.get_dateValidite() or ""),
        }

        for label, var in champs.items():
            tk.Label(fenetre, text=f"{label} :").pack(pady=2)
            tk.Entry(fenetre, textvariable=var, width=32).pack()

        def valider():
            try:
                d.set_description(champs["Description"].get())
                d.set_quantitePhotos(int(champs["Nb photos"].get() or 0))
                d.set_quantiteVideos(int(champs["Nb vidéos"].get() or 0))
                d.set_montantTotal(float(champs["Montant total (€)"].get()))
                d.set_dateEmission(champs["Date émission"].get())
                d.set_dateValidite(champs["Date validité"].get())

                ok = d.modifierDevis()
                if ok:
                    messagebox.showinfo("Succès", "Devis modifié.")
                    fenetre.destroy()
                    self.afficher_devis_client(None)
                else:
                    messagebox.showerror("Erreur", "Modification impossible.")
            except Exception as ex:
                messagebox.showerror("Erreur", str(ex))

        ttk.Button(fenetre, text="Enregistrer", command=valider).pack(pady=15)

    def ouvrir_formulaire_devis(self):
        selection = self.listbox_clients.curselection()
        if not selection:
            messagebox.showwarning("Attention", "Sélectionnez d'abord un client.")
            return

        client = self.liste_clients[selection[0]]

        fenetre = tk.Toplevel(self)
        fenetre.title("Nouveau devis")
        fenetre.geometry("400x420")

        champs = {
            "Description": tk.StringVar(),
            "Nb photos": tk.StringVar(),
            "Nb vidéos": tk.StringVar(),
            "Montant total (€)": tk.StringVar(),
            "Date émission": tk.StringVar(),
            "Date validité": tk.StringVar(),
        }

        for label, var in champs.items():
            tk.Label(fenetre, text=f"{label} :").pack(pady=2)
            tk.Entry(fenetre, textvariable=var, width=30).pack()

        def valider():
            try:
                from classes.Devis import Devis
                d = Devis(
                    description=champs["Description"].get(),
                    quantitePhotos=int(champs["Nb photos"].get() or 0),
                    quantiteVideos=int(champs["Nb vidéos"].get() or 0),
                    montantTotal=float(champs["Montant total (€)"].get()),
                    dateEmission=champs["Date émission"].get(),
                    dateValidite=champs["Date validité"].get(),
                    idClient=client.get_idClient(),
                    idCollaborateur=self._get_current_collaborateur_id()
                )
                d.ajouterDevis()
                messagebox.showinfo("Succès", "Devis créé.")
                fenetre.destroy()
                self.afficher_devis_client(None)
            except Exception as ex:
                messagebox.showerror("Erreur", str(ex))

        ttk.Button(fenetre, text="Créer le devis", command=valider).pack(pady=15)

    def _get_current_collaborateur_id(self):
        if self.user is None:
            return 1
        if hasattr(self.user, "get_idCollabo"):
            return self.user.get_idCollabo()
        if hasattr(self.user, "get_idCollaborateur"):
            return self.user.get_idCollaborateur()
        return 1

    def _get_collaborateur_display(self, id_collaborateur):
        if id_collaborateur is None:
            return ""
        try:
            from classes.Collaborateur import Collaborateur
            collab = Collaborateur.leDAOCollabo.find_collaborateur(id_collaborateur)
            if not collab:
                return f"ID {id_collaborateur}"
            nom = collab.get_nom() or ""
            prenom = collab.get_prenom() or ""
            full = f"{prenom} {nom}".strip()
            return full if full else f"ID {id_collaborateur}"
        except Exception:
            return f"ID {id_collaborateur}"


    def supprimer_devis(self):

      selection = self.tree_devis.selection()
 
      if not selection:
            messagebox.showwarning(
            "Attention",
            "Sélectionnez un devis."
        )
            return

      valeurs = self.tree_devis.item(selection[0], "values")
      id_devis = int(valeurs[0])

      confirmation = messagebox.askyesno(
        "Confirmation",
        f"Supprimer le devis #{id_devis} ?"
    )

      if not confirmation:
        return

      try:
         from classes.Devis import Devis

         devis = Devis.leDAODevis.find_devis(id_devis)

         if devis:
            devis.supprimerDevis()

         messagebox.showinfo(
            "Succès",
            "Devis supprimé."
        )

         self.afficher_devis_client(None)

      except Exception as e:
        messagebox.showerror(
            "Erreur",
            str(e)
        )
