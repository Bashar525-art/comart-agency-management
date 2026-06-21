from dao.PrestationDAO import PrestationDAO
from datetime import date
from classes.enums import TypePrestation

class Prestation:
    leDAOPrestation = PrestationDAO()

    def __init__(self,datePrevue = None,dateEffective = None,lieu=None,typeprestation= None,nbPhotosPrevues= None,nbVideosPrevues=None,idContrat=None,idClient=None,idPrestation=None):
        self.idPrestation : int = idPrestation 
        self.datePrevue: date = datePrevue
        self.dateEffective : date = dateEffective
        self.lieu : str = lieu
        if typeprestation is None:
           self.typePrestation = None
        elif isinstance(typeprestation, TypePrestation):
           self.typePrestation = typeprestation
        else:
           self.typePrestation = TypePrestation(typeprestation)
        self.nbPhotosPrevues:int = nbPhotosPrevues
        self.nbVideosPrevues:int = nbVideosPrevues
        self.idContrat : int = idContrat
        self.idClient : int = idClient

    def get_idFacture(self):
        return self.idFacture
    
    def get_datePrevue(self):
        return self.datePrevue
    
    def get_dateEffective(self):
        return self.dateEffective
    
    def get_lieu(self):
        return self.lieu
    
    def get_typePrestation(self):
        return self.typePrestation
    
    def get_nbPhotosPrevues(self):
        return self.nbPhotosPrevues

    def get_nbVideosPrevues(self):
        return self.nbVideosPrevues
    
    def get_idContrat(self):
        return self.idContrat
    
    def get_idClient(self):
        return self.idClient
    
    def get_idPrestation(self):
        return self.idPrestation

    def ajouterPrestation(self):
        id = Prestation.leDAOPrestation.insert_prestation(self)
        self.idPrestation = id
        print(self.idPrestation)
    def get_typePrestation_valeur(self):
        return self.typePrestation.value
        
    
    #setteurs
    def set_idFacture(self,idFacture):
        self.idFacture = idFacture

    def set_datePrevue(self,datePrevue):
        self.datePrevue = datePrevue

    def set_dateEffective(self,dateEffective):
        self.dateEffective = dateEffective
 
    def set_lieu(self,lieu):
        self.lieu = lieu

    def set_typePrestation(self,typePrestation):
        self.typePrestation = typePrestation

    def set_nbPhotosPrevues(self,nbPhotosPrevues):
        self.nbPhotosPrevues = nbPhotosPrevues

    def set_nbVideosPrevues(self,nbVideosPrevues):
        self.nbVideosPrevues = nbVideosPrevues  

    def set_idContrat(self,idContrat):
        self.idContrat = idContrat

    def set_idClient(self,idClient):
        self.idClient = idClient
    
    def __str__(self):
        return f"Prestation(datePrevue={self.datePrevue},dateEffective={self.dateEffective},lieu={self.lieu},nbPhotosPreuvues={self.nbPhotosPrevues},nbVideosPrevues={self.nbVideosPrevues},idContrat={self.idContrat},idClient={self.idClient},idPrestation={self.idPrestation})"