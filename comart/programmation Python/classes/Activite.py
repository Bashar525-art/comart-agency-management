from classes.enums import TypeActivite, StatutActivite


class Activite:
  
    from dao.ActiviteDAO import ActiviteDAO
    leDAOActivite = ActiviteDAO()

    def __init__(self, typeActivite, datePrevue, idPrestation, idCollaborateur,
                 dureeEstimee=None,
                 statut=StatutActivite.PREVUE,
                 idActivite=None):

        self.idActivite  : int = idActivite
        self.typeActivite: TypeActivite = typeActivite if isinstance(typeActivite, TypeActivite) \
            else TypeActivite(typeActivite)
        self.datePrevue : str = datePrevue
        self.dureeEstimee : float = dureeEstimee
        self.statut: StatutActivite = statut if isinstance(statut, StatutActivite) \
            else StatutActivite(statut)
        self.idPrestation : int= idPrestation
        self.idCollaborateur : int = idCollaborateur

    
    def get_idActivite(self):          
        return self.idActivite
    def get_typeActivite(self):      
        return self.typeActivite
    def get_typeActivite_valeur(self):
        return self.typeActivite.value
    def get_datePrevue(self):           
        return self.datePrevue
    def get_dureeEstimee(self):    
        return self.dureeEstimee
    def get_statut(self):        
        return self.statut
    def get_statut_valeur(self):  
        return self.statut.value
    def get_idPrestation(self):   
        return self.idPrestation
    def get_idCollaborateur(self):
        return self.idCollaborateur

    
    def set_idActivite(self, id):        
        self.idActivite = id
    def set_datePrevue(self, date):      
        self.datePrevue = date
    def set_dureeEstimee(self, duree):  
        self.dureeEstimee = duree
    def set_idPrestation(self, id):     
        self.idPrestation = id
    def set_idCollaborateur(self, id):  
        self.idCollaborateur = id

    def set_typeActivite(self, type_act):
        self.typeActivite = type_act if isinstance(type_act, TypeActivite) \
         else TypeActivite(type_act)

    def set_statut(self, statut):
        self.statut = statut if isinstance(statut, StatutActivite) \
         else StatutActivite(statut)

    
    def ajouterActivite(self):
        """Insère l'activité en base et récupère l'id généré."""
        id_genere = Activite.leDAOActivite.insert_activite(self)
        self.idActivite = id_genere
        print(self.idActivite)

    def modifierActivite(self):
        return Activite.leDAOActivite.update_activite(self)

    def supprimerActivite(self):
        return Activite.leDAOActivite.delete_activite(self)

    def demarrer(self):
        """Passe l'activité en statut EN_COURS."""
        if self.statut != StatutActivite.PREVUE:
            print(f"Impossible de démarrer : statut actuel = {self.statut.value}")
            return False
        self.statut = StatutActivite.EN_COURS
        return Activite.leDAOActivite.update_statut(self.idActivite, StatutActivite.EN_COURS)

    def terminer(self):
        """Passe l'activité en statut TERMINEE."""
        if self.statut == StatutActivite.TERMINEE:
            print("Activité déjà terminée.")
            return False
        self.statut = StatutActivite.TERMINEE
        return Activite.leDAOActivite.update_statut(self.idActivite, StatutActivite.TERMINEE)

    def est_terminee(self):
        return self.statut == StatutActivite.TERMINEE

    def est_en_cours(self):
        return self.statut == StatutActivite.EN_COURS

    def __str__(self):
        return (f"Activite(idActivite={self.idActivite}, "
                f"typeActivite={self.typeActivite.value}, "
                f"datePrevue={self.datePrevue}, dureeEstimee={self.dureeEstimee}, "
                f"statut={self.statut.value}, idPrestation={self.idPrestation})")
