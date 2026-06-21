from classes.enums import StatutDevis


class Devis:

    from dao.DevisDAO import DevisDAO
    leDAODevis = DevisDAO()

    def __init__(self, description, montantTotal, dateEmission, dateValidite,
                 idClient, idCollaborateur,
                 quantitePhotos=0, quantiteVideos=0,
                 statut=StatutDevis.EN_ATTENTE, idDevis=None):

        self.idDevis : int = idDevis
        self.description : str = description
        self.quantitePhotos: int= quantitePhotos
        self.quantiteVideos: int= quantiteVideos
        self.montantTotal: float= montantTotal
        self.dateEmission: str = dateEmission
        self.dateValidite: str= dateValidite
        self.statut : StatutDevis = statut if isinstance(statut, StatutDevis) \
                                              else StatutDevis(statut)
        self.idClient: int = idClient
        self.idCollaborateur : int = idCollaborateur

    
    def get_idDevis(self):
         return self.idDevis
    def get_description(self):
         return self.description
    def get_quantitePhotos(self):  
        return self.quantitePhotos
    def get_quantiteVideos(self):
        return self.quantiteVideos
    def get_montantTotal(self):
        return self.montantTotal
    def get_dateEmission(self):
        return self.dateEmission
    def get_dateValidite(self):
        return self.dateValidite
    def get_statut(self):
         return self.statut
    def get_statut_valeur(self):
        return self.statut.value
    def get_idClient(self):
         return self.idClient
    def get_idCollaborateur(self):
        return self.idCollaborateur

   
    def set_idDevis(self, idDevis):   
         self.idDevis = idDevis
    def set_description(self, description):
        self.description = description
    def set_quantitePhotos(self, q): 
         self.quantitePhotos = q
    def set_quantiteVideos(self, q):
         self.quantiteVideos = q
    def set_montantTotal(self, montant):
         self.montantTotal = montant
    def set_dateEmission(self, date):
         self.dateEmission = date
    def set_dateValidite(self, date):
         self.dateValidite = date
    def set_idClient(self, idClient):  
         self.idClient = idClient
    def set_idCollaborateur(self, idCollab):  
        self.idCollaborateur = idCollab

    def set_statut(self, statut):
        self.statut = statut if isinstance(statut, StatutDevis) \
                     else StatutDevis(statut)

    
    def ajouterDevis(self):
        """Insère le devis en base et récupère l'id généré."""
        id_genere = Devis.leDAODevis.insert_devis(self)
        self.idDevis = id_genere
        print(self.idDevis)

    def modifierDevis(self):
        return Devis.leDAODevis.update_devis(self)

    def supprimerDevis(self):
        return Devis.leDAODevis.delete_devis(self)

    def accepter(self):
        """Accepte le devis et met à jour le statut en base."""
        self.statut = StatutDevis.ACCEPTE
        return Devis.leDAODevis.update_statut(self.idDevis, StatutDevis.ACCEPTE)

    def refuser(self):
        self.statut = StatutDevis.REFUSE
        return Devis.leDAODevis.update_statut(self.idDevis, StatutDevis.REFUSE)

    def expirer(self):
        self.statut = StatutDevis.EXPIRE
        return Devis.leDAODevis.update_statut(self.idDevis, StatutDevis.EXPIRE)

    def est_acceptable(self):
        return self.statut == StatutDevis.EN_ATTENTE

    def __str__(self):
        return (f"Devis(idDevis={self.idDevis}, idClient={self.idClient}, "
                f"montantTotal={self.montantTotal}, statut={self.statut.value}, "
                f"dateEmission={self.dateEmission})")
