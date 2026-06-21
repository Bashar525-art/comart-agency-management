from dao.ClientDAO import ClientDAO
from classes.enums import StatutClient


class Client:
    leDAOClient = ClientDAO()

    def __init__(self, nom=None, prenom=None, raisonSociale=None,
                 adressePostale=None, telephone=None, email=None,
                 statut=None, idClient=None):

        self.idClient       : int = idClient
        self.nom            : str = nom
        self.prenom         : str = prenom
        self.raisonSociale  : str = raisonSociale
        self.adressePostale : str = adressePostale
        self.telephone      : str = telephone
        self.email          : str = email

        # statut peut arriver en str (depuis la BDD) ou en StatutClient (enum)
        if statut is None:
            self.statutClient = None
        elif isinstance(statut, StatutClient):
            self.statutClient = statut
        else:
            self.statutClient = StatutClient(statut)

    # ── Getters ───────────────────────────────────────────────────────────────
    def get_idClient(self):       return self.idClient
    def get_nom(self):            return self.nom
    def get_prenom(self):         return self.prenom
    def get_raisonSociale(self):  return self.raisonSociale
    def get_adressePostale(self): return self.adressePostale
    def get_telephone(self):      return self.telephone
    def get_email(self):          return self.email
    def get_statutClient(self):   return self.statutClient

    # ── Setters ───────────────────────────────────────────────────────────────
    def set_idClient(self, id):             self.idClient = id
    def set_nom(self, nom):                 self.nom = nom
    def set_prenom(self, prenom):           self.prenom = prenom
    def set_raisonSociale(self, rs):        self.raisonSociale = rs
    def set_adressePostale(self, adresse):  self.adressePostale = adresse
    def set_telephone(self, tel):           self.telephone = tel
    def set_email(self, email):             self.email = email

    def set_statutClient(self, statut):
        if isinstance(statut, StatutClient):
            self.statutClient = statut
        else:
            self.statutClient = StatutClient(statut)

    # ── Méthodes métier ───────────────────────────────────────────────────────
    def ajouterClient(self):
        id_genere = Client.leDAOClient.insert_client(self)
        self.idClient = id_genere
        return id_genere

    def modifierClient(self):
        return Client.leDAOClient.update_client(self)

    def supprimerClient(self):
        return Client.leDAOClient.delete_client(self)

    def __str__(self):
        if self.raisonSociale:
            nom_affiche = self.raisonSociale
        else:
            nom_affiche = f"{self.prenom} {self.nom}"
        return (f"Client(id={self.idClient}, nom={nom_affiche}, "
                f"email={self.email}, statut={self.statutClient})")