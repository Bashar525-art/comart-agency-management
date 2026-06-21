from dao.CollaborateurDAO import CollaborateurDAO

class Collaborateur:
    leDAOCollabo = CollaborateurDAO()

    def __init__(self, nom, prenom, email, motDePasse, idCollaborateur=None):
        self.idCollaborateur : int = idCollaborateur
        self.nom             : str = nom
        self.prenom          : str = prenom
        self.email           : str = email
        self.motDePasse      : str = motDePasse

    # ── Getters ──────────────────────────────────────────────────────────────
    def get_idCollabo(self): return self.idCollaborateur
    def get_nom(self):       return self.nom
    def get_prenom(self):    return self.prenom
    def get_email(self):     return self.email
    def get_mdp(self):       return self.motDePasse

    # ── Setters ──────────────────────────────────────────────────────────────
    def set_nom(self, nom):       self.nom = nom
    def set_prenom(self, prenom): self.prenom = prenom
    def set_email(self, email):   self.email = email
    def set_mdp(self, mdp):       self.motDePasse = mdp
    def set_id(self, id):         self.idCollaborateur = id

    # ── Méthodes métier ───────────────────────────────────────────────────────
    def ajouterCollabo(self):
        id_genere = Collaborateur.leDAOCollabo.insert_collaborateur(self)
        self.idCollaborateur = id_genere
        return id_genere

    def modifierCollabo(self):
        return Collaborateur.leDAOCollabo.update_collaborateur(self)

    def supprimerCollabo(self):
        return Collaborateur.leDAOCollabo.delete_collaborateur(self)

    def __str__(self):
        return (f"Collaborateur(id={self.idCollaborateur}, "
                f"nom={self.nom}, prenom={self.prenom}, email={self.email})")