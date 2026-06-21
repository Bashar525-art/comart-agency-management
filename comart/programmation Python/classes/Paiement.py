class Paiement:

    from dao.PaiementDAO import PaiementDAO
    leDAOPaiement = PaiementDAO()

    def __init__(self, datePaiement, montant, idFacture, idPaiement=None):

        self.idPaiement  : int = idPaiement
        self.datePaiement : str = datePaiement
        self.montant : float = montant
        self.idFacture : int = idFacture

   
    def get_idPaiement(self):  
        return self.idPaiement
    def get_datePaiement(self):
        return self.datePaiement
    def get_montant(self): 
         return self.montant
    def get_idFacture(self):
         return self.idFacture

   
    def set_idPaiement(self, id):
         self.idPaiement = id
    def set_datePaiement(self, date): 
        self.datePaiement = date
    def set_montant(self, montant): 
         self.montant = montant
    def set_idFacture(self, id):
         self.idFacture = id

   
    def ajouterPaiement(self):
        #Enregistre le paiement et met à jour l'état de la facture
        id_genere = Paiement.leDAOPaiement.insert_paiement(self)
        self.idPaiement = id_genere
        print(self.idPaiement)

    def supprimerPaiement(self):
        return Paiement.leDAOPaiement.delete_paiement(self)

    def est_valide(self):
        #Retourne True si le montant est positif
        return self.montant is not None and self.montant > 0

    def __str__(self):
        return (f"Paiement(idPaiement={self.idPaiement}, "
                f"idFacture={self.idFacture}, "
                f"montant={self.montant}, datePaiement={self.datePaiement})")
