from classes.enums import StatutContrat, TypeContrat, Periodicite


class Contrat:
   
    from dao.ContratDAO import ContratDAO
    leDAOContrat = ContratDAO()

    def __init__(self, dateDebut, montantGlobal, idDevis,
                 duree=None, nbPublicationsPrevues=None,
                 periodicite=Periodicite.MENSUELLE,
                 typeContrat=TypeContrat.AUTRE,
                 conditionsPaiement=None,
                 statut=StatutContrat.EN_COURS,
                 idContrat=None):

        self.idContrat : int = idContrat
        self.dateDebut : str  = dateDebut
        self.duree : int = duree
        self.nbPublicationsPrevues : int   = nbPublicationsPrevues
        self.periodicite : Periodicite = periodicite if isinstance(periodicite, Periodicite) \
                                                     else Periodicite(periodicite)
        self.typeContrat : TypeContrat = typeContrat if isinstance(typeContrat, TypeContrat) \
                                                     else TypeContrat(typeContrat)
        self.montantGlobal : float = montantGlobal
        self.conditionsPaiement : str= conditionsPaiement
        self.statut : StatutContrat = statut if isinstance(statut, StatutContrat) \
                                                     else StatutContrat(statut)
        self.idDevis: int= idDevis

    
    def get_idContrat(self): 
         return self.idContrat
    def get_dateDebut(self):
         return self.dateDebut
    def get_duree(self):
         return self.duree
    def get_nbPublicationsPrevues(self):
        return self.nbPublicationsPrevues
    def get_periodicite(self):
         return self.periodicite
    def get_periodicite_valeur(self):
         return self.periodicite.value
    def get_typeContrat(self):
         return self.typeContrat
    def get_typeContrat_valeur(self):
         return self.typeContrat.value
    def get_montantGlobal(self):
         return self.montantGlobal
    def get_conditionsPaiement(self):
         return self.conditionsPaiement
    def get_statut(self):
         return self.statut
    def get_statut_valeur(self):
         return self.statut.value
    def get_idDevis(self):
         return self.idDevis

    
    def set_idContrat(self, id): 
         self.idContrat = id
    def set_dateDebut(self, date): 
         self.dateDebut = date
    def set_duree(self, duree):
         self.duree = duree
    def set_nbPublicationsPrevues(self, nb):
         self.nbPublicationsPrevues = nb
    def set_montantGlobal(self, montant):
         self.montantGlobal = montant
    def set_conditionsPaiement(self, conditions):
         self.conditionsPaiement = conditions
    def set_idDevis(self, idDevis):
         self.idDevis = idDevis

    def set_periodicite(self, periodicite):
        self.periodicite = periodicite if isinstance(periodicite, Periodicite) \
                          else Periodicite(periodicite)

    def set_typeContrat(self, type_contrat):
        self.typeContrat = type_contrat if isinstance(type_contrat, TypeContrat) \
                          else TypeContrat(type_contrat)

    def set_statut(self, statut):
        self.statut = statut if isinstance(statut, StatutContrat) \
                     else StatutContrat(statut)

    # méthodes métier
    def ajouterContrat(self):
        """Insère le contrat en base (vérifie que le devis est accepté)."""
        id_genere = Contrat.leDAOContrat.insert_contrat(self)
        self.idContrat = id_genere
        print(self.idContrat)

    def modifierContrat(self):
        return Contrat.leDAOContrat.update_contrat(self)

    def supprimerContrat(self):
        return Contrat.leDAOContrat.delete_contrat(self)

    def terminer(self):
        """Clôture le contrat."""
        self.statut = StatutContrat.TERMINE
        return Contrat.leDAOContrat.update_statut(self.idContrat, StatutContrat.TERMINE)

    def annuler(self):
        """Annule le contrat."""
        self.statut = StatutContrat.ANNULE
        return Contrat.leDAOContrat.update_statut(self.idContrat, StatutContrat.ANNULE)

    def est_en_cours(self):
        return self.statut == StatutContrat.EN_COURS

    def calculer_reste_du(self):
        """Calcule le montant restant dû via le DAO."""
        return Contrat.leDAOContrat.get_reste_du(self.idContrat)

    def __str__(self):
        return (f"Contrat(idContrat={self.idContrat}, typeContrat={self.typeContrat.value}, "
                f"montantGlobal={self.montantGlobal}, statut={self.statut.value}, "
                f"dateDebut={self.dateDebut}, idDevis={self.idDevis})")
