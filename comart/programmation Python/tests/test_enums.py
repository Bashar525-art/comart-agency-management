"""
Tests unitaires pour les énumérations (classes/enums.py)

Ce fichier teste tous les enums du projet.
"""

import unittest
import sys
import os

# Ajouter le chemin du projet
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from classes.enums import (
    StatutClient,
    StatutDevis,
    StatutContrat,
    TypeContrat,
    Periodicite,
    TypePrestation,
    TypeActivite,
    StatutActivite,
   EtatFacture
)


class TestStatutClient(unittest.TestCase):
    """Tests pour StatutClient"""
    
    def test_valeurs(self):
        """Test que toutes les valeurs existent"""
        self.assertEqual(StatutClient.PROSPECT.value, "prospect")
        self.assertEqual(StatutClient.CLIENT.value, "client")
        self.assertEqual(StatutClient.ANCIEN.value, "ancien")
    
    def test_liste_valeurs(self):
        """Test la liste des valeurs"""
        valeurs = [e.value for e in StatutClient]
        self.assertIn("prospect", valeurs)
        self.assertIn("client", valeurs)
        self.assertIn("ancien", valeurs)


class TestStatutDevis(unittest.TestCase):
    """Tests pour StatutDevis"""
    
    def test_valeurs(self):
        """Test que toutes les valeurs existent"""
        self.assertEqual(StatutDevis.EN_ATTENTE.value, "en_attente")
        self.assertEqual(StatutDevis.ACCEPTE.value, "accepte")
        self.assertEqual(StatutDevis.REFUSE.value, "refuse")
        self.assertEqual(StatutDevis.EXPIRE.value, "expire")


class TestStatutContrat(unittest.TestCase):
    """Tests pour StatutContrat"""
    
    def test_valeurs(self):
        """Test que toutes les valeurs existent"""
        self.assertEqual(StatutContrat.EN_COURS.value, "en_cours")
        self.assertEqual(StatutContrat.TERMINE.value, "termine")
        self.assertEqual(StatutContrat.ANNULE.value, "annule")


class TestTypeContrat(unittest.TestCase):
    """Tests pour TypeContrat"""
    
    def test_valeurs(self):
        """Test que toutes les valeurs existent"""
        self.assertEqual(TypeContrat.COMMUNICATION_REGULIERE.value, "communication_reguliere")
        self.assertEqual(TypeContrat.MARIAGE.value, "mariage")
        self.assertEqual(TypeContrat.EVENEMENT_PRO.value, "evenement_pro")
        self.assertEqual(TypeContrat.AUTRE.value, "autre")


class TestPeriodicite(unittest.TestCase):
    """Tests pour Periodicite"""
    
    def test_valeurs(self):
        """Test que toutes les valeurs existent"""
        self.assertEqual(Periodicite.HEBDOMADAIRE.value, "hebdomadaire")
        self.assertEqual(Periodicite.MENSUELLE.value, "mensuelle")
        self.assertEqual(Periodicite.ANNUELLE.value, "annuelle")


class TestTypePrestation(unittest.TestCase):
    """Tests pour TypePrestation"""
    
    def test_valeurs(self):
        """Test que toutes les valeurs existent"""
        self.assertEqual(TypePrestation.COMMUNICATION_REGULIERE.value, "communication_reguliere")
        self.assertEqual(TypePrestation.MARIAGE.value, "mariage")
        self.assertEqual(TypePrestation.EVENEMENT_PRO.value, "evenement_pro")
        self.assertEqual(TypePrestation.AUTRE.value, "autre")


class TestTypeActivite(unittest.TestCase):
    """Tests pour TypeActivite"""
    
    def test_valeurs(self):
        """Test que toutes les valeurs existent"""
        self.assertEqual(TypeActivite.DEPLACEMENT.value, "deplacement")
        self.assertEqual(TypeActivite.PRISE_DE_VUE.value, "prise_de_vue")
        self.assertEqual(TypeActivite.RETOUCHE.value, "retouche")
        self.assertEqual(TypeActivite.MONTAGE.value, "montage")
        self.assertEqual(TypeActivite.PUBLICATION.value, "publication")


class TestStatutActivite(unittest.TestCase):
    """Tests pour StatutActivite"""
    
    def test_valeurs(self):
        """Test que toutes les valeurs existent"""
        self.assertEqual(StatutActivite.PREVUE.value, "prevue")
        self.assertEqual(StatutActivite.EN_COURS.value, "en_cours")
        self.assertEqual(StatutActivite.TERMINEE.value, "terminee")


class TestEtatFacture(unittest.TestCase):
    """Tests pour EtatFacture"""
    
    def test_valeurs(self):
        """Test que toutes les valeurs existent"""
        self.assertEqual(EtatFacture.EN_ATTENTE.value, "en_attente")
        self.assertEqual(EtatFacture.PAYEE.value, "payee")
        self.assertEqual(EtatFacture.PARTIELLEMENT_PAYEE.value, "partiellement_payee")


if __name__ == "__main__":
    unittest.main()
