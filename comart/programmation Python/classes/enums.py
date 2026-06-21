from enum import Enum

class StatutClient(Enum):
    PROSPECT = "prospect"
    CLIENT = "client"
    ANCIEN= "ancien"

class StatutDevis(Enum):
    EN_ATTENTE = "en_attente"
    ACCEPTE = "accepte"
    REFUSE = "refuse"
    EXPIRE = "expire"

class StatutContrat(Enum):
    EN_COURS = "en_cours"
    TERMINE = "termine"
    ANNULE = "annule"

class TypeContrat(Enum):
    COMMUNICATION_REGULIERE = "communication_reguliere"
    MARIAGE= "mariage"
    EVENEMENT_PRO  = "evenement_pro"
    AUTRE = "autre"

class Periodicite(Enum):
    HEBDOMADAIRE = "hebdomadaire"
    MENSUELLE = "mensuelle"
    ANNUELLE = "annuelle"

class TypePrestation(Enum):
    COMMUNICATION_REGULIERE = "communication_reguliere"
    MARIAGE = "mariage"
    EVENEMENT_PRO = "evenement_pro"
    AUTRE = "autre"

class TypeActivite(Enum):
    DEPLACEMENT  = "deplacement"
    PRISE_DE_VUE = "prise_de_vue"
    RETOUCHE = "retouche"
    MONTAGE = "montage"
    PUBLICATION  = "publication"

class StatutActivite(Enum):
    PREVUE = "prevue"
    EN_COURS = "en_cours"
    TERMINEE = "terminee"

class EtatFacture(Enum):
    EN_ATTENTE = "en_attente"
    PAYEE = "payee"
    PARTIELLEMENT_PAYEE = "partiellement_payee"
