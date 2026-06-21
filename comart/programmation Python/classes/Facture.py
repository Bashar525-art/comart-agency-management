from dao.FactureDAO import FactureDAO
from datetime import date
from decimal import Decimal
from classes.enums import EtatFacture

class Facture:
    leDAOFacture = FactureDAO()

    def __init__(self,numeroFacture,dateEmission,montantTotal,etat,idContrat,idFacture=None):
        self.idFacture : int = idFacture 
        self.numeroFacture : str = numeroFacture
        self.dateEmission : date = dateEmission
        self.montantTotal : Decimal = montantTotal
        self.etatFacture : EtatFacture = etat
        self.idContrat : int = idContrat
        

    def get_idFacture(self):
        return self.idFacture
    
    def get_numeroFacture(self):
        return self.numeroFacture
    
    def get_dateEmission(self):
        return self.dateEmission
    
    def get_montantTotal(self):
        return self.montantTotal
    
    def get_etatFacture(self):
        return self.etatFacture
    
    def get_idContrat(self):
        return self.idContrat

    def ajouterFacture(self):
        id = Facture.leDAOFacture.insert_facture(self)
        self.idFacture = id
        print(self.idFacture)
        
    
    #setteurs
    def set_idFacture(self,idFacture):
        self.idFacture = idFacture

    def set_numeroFacture(self,numFacture):
        self.numeroFacture = numFacture

    def set_dateEmission(self,dateEmission):
        self.dateEmission= dateEmission

    def set_montantTotal(self,montantTotal):
        self.montantTotal = montantTotal

    def set_etatFacture(self,etatFacture):
        self.etatFacture = etatFacture

    def set_idContrat(self,contrat):
        self.idContrat = contrat
    
    def __str__(self):
        return f"Facture(numeroFacture={self.numeroFacture},dateEmission={self.dateEmission},montantTotal={self.montantTotal},etatFacture={self.etatFacture},idFacture={self.idFacture},idContrat={self.idContrat})"