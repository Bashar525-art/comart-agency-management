"""
Tests unitaires pour les DAO (dao/)

Ce fichier teste les classes DAO du projet.
Remarque: Ces tests nécessitent une connexion à la base de données MySQL.
Pour les tests sans BDD, utiliser unittest.mock.
"""

import unittest
import sys
import os
from unittest.mock import Mock, patch, MagicMock

# Ajouter le chemin du projet
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestDAOSession(unittest.TestCase):
    """Tests pour DAOSession (sans connexion réelle)"""
    
    def test_classe_existe(self):
        """Vérifie que DAOSession existe"""
        try:
            from dao.DAOSession import DAOSession
            # La classe doit exister
            self.assertTrue(callable(DAOSession))
        except ImportError:
            self.skipTest("DAOSession non accessible")


class TestClientDAO(unittest.TestCase):
    """Tests pour ClientDAO avec mock"""
    
    def test_classe_existe(self):
        """Vérifie que ClientDAO existe"""
        try:
            from dao.ClientDAO import ClientDAO
            dao = ClientDAO()
            # Vérifie les méthodes attendues
            self.assertTrue(hasattr(dao, 'insert_client'))
            self.assertTrue(hasattr(dao, 'update_client'))
            self.assertTrue(hasattr(dao, 'delete_client'))
            self.assertTrue(hasattr(dao, 'select_client'))
            self.assertTrue(hasattr(dao, 'find_client'))
        except ImportError:
            self.skipTest("ClientDAO non accessible")


class TestContratDAO(unittest.TestCase):
    """Tests pour ContratDAO avec mock"""
    
    def test_classe_existe(self):
        """Vérifie que ContratDAO existe"""
        try:
            from dao.ContratDAO import ContratDAO
            dao = ContratDAO()
            # Vérifie les méthodes attendues
            self.assertTrue(hasattr(dao, 'insert_contrat'))
            self.assertTrue(hasattr(dao, 'update_contrat'))
            self.assertTrue(hasattr(dao, 'find_en_cours'))
            self.assertTrue(hasattr(dao, 'get_reste_du'))
        except ImportError:
            self.skipTest("ContratDAO non accessible")


class TestDevisDAO(unittest.TestCase):
    """Tests pour DevisDAO avec mock"""
    
    def test_classe_existe(self):
        """Vérifie que DevisDAO existe"""
        try:
            from dao.DevisDAO import DevisDAO
            dao = DevisDAO()
            # Vérifie les méthodes attendues
            self.assertTrue(hasattr(dao, 'insert_devis'))
            self.assertTrue(hasattr(dao, 'update_statut'))
            self.assertTrue(hasattr(dao, 'find_by_client'))
        except ImportError:
            self.skipTest("DevisDAO non accessible")


class TestFactureDAO(unittest.TestCase):
    """Tests pour FactureDAO avec mock"""
    
    def test_classe_existe(self):
        """Vérifie que FactureDAO existe"""
        try:
            from dao.FactureDAO import FactureDAO
            dao = FactureDAO()
            # Vérifie les méthodes attendues
            self.assertTrue(hasattr(dao, 'insert_facture'))
            self.assertTrue(hasattr(dao, 'select_factures_par_client'))
        except ImportError:
            self.skipTest("FactureDAO non accessible")


class TestPrestationDAO(unittest.TestCase):
    """Tests pour PrestationDAO avec mock"""
    
    def test_classe_existe(self):
        """Vérifie que PrestationDAO existe"""
        try:
            from dao.PrestationDAO import PrestationDAO
            dao = PrestationDAO()
            # Vérifie les méthodes attendues
            self.assertTrue(hasattr(dao, 'insert_prestation'))
            self.assertTrue(hasattr(dao, 'find_by_contrat_or_devis'))
        except ImportError:
            self.skipTest("PrestationDAO non accessible")


class TestActiviteDAO(unittest.TestCase):
    """Tests pour ActiviteDAO avec mock"""
    
    def test_classe_existe(self):
        """Vérifie que ActiviteDAO existe"""
        try:
            from dao.ActiviteDAO import ActiviteDAO
            dao = ActiviteDAO()
            # Vérifie les méthodes attendues
            self.assertTrue(hasattr(dao, 'insert_activite'))
            self.assertTrue(hasattr(dao, 'update_statut'))
        except ImportError:
            self.skipTest("ActiviteDAO non accessible")


class TestPaiementDAO(unittest.TestCase):
    """Tests pour PaiementDAO avec mock"""
    
    def test_classe_existe(self):
        """Vérifie que PaiementDAO existe"""
        try:
            from dao.PaiementDAO import PaiementDAO
            dao = PaiementDAO()
            # Vérifie les méthodes attendues
            self.assertTrue(hasattr(dao, 'insert_paiement'))
            self.assertTrue(hasattr(dao, 'find_by_facture'))
        except ImportError:
            self.skipTest("PaiementDAO non accessible")


class TestCollaborateurDAO(unittest.TestCase):
    """Tests pour CollaborateurDAO avec mock"""
    
    def test_classe_existe(self):
        """Vérifie que CollaborateurDAO existe"""
        try:
            from dao.CollaborateurDAO import CollaborateurDAO
            dao = CollaborateurDAO()
            # Vérifie les méthodes attendues
            self.assertTrue(hasattr(dao, 'insert_collaborateur'))
            self.assertTrue(hasattr(dao, 'authenticate'))
        except ImportError:
            self.skipTest("CollaborateurDAO non accessible")


if __name__ == "__main__":
    unittest.main()
