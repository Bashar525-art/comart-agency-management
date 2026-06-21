"""
Tests unitaires pour les classes du modèle (classes/)

Ce fichier teste les Classes :
- Client
- Collaborateur
- Devis
- Contrat
- Prestation
- Activite
- Facture
- Paiement
"""

import unittest
import sys
import os

# Ajouter le chemin du projet
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from classes.Client import Client
from classes.Collaborateur import Collaborateur
from classes.Devis import Devis
from classes.Contrat import Contrat
from classes.Prestation import Prestation
from classes.Activite import Activite
from classes.Facture import Facture
from classes.Paiement import Paiement
from classes.enums import (
    StatutClient, StatutDevis, StatutContrat, TypeContrat, 
    Periodicite, TypePrestation, TypeActivite, StatutActivite, 
   EtatFacture
)


class TestClient(unittest.TestCase):
    """Tests pour la classe Client"""
    
    def test_creation_client_minimal(self):
        """Test la création d'un client avec valeurs minimales"""
        client = Client(nom="Dupont", prenom="Jean")
        self.assertEqual(client.get_nom(), "Dupont")
        self.assertEqual(client.get_prenom(), "Jean")
    
    def test_creation_client_complet(self):
        """Test la création d'un client avec toutes les infos"""
        client = Client(
            nom="Martin",
            prenom="Sophie",
            raisonSociale="SARL Martin",
            adressePostale="10 rue de Paris, 75001 Paris",
            telephone="0123456789",
            email="sophie.martin@email.fr",
            statut=StatutClient.CLIENT
        )
        self.assertEqual(client.get_nom(), "Martin")
        self.assertEqual(client.get_raisonSociale(), "SARL Martin")
        self.assertEqual(client.get_statutClient(), StatutClient.CLIENT)
    
    def test_getters_setters(self):
        """Test les getters et setters"""
        client = Client()
        client.set_nom("Test")
        client.set_prenom("User")
        client.set_email("test@email.fr")
        
        self.assertEqual(client.get_nom(), "Test")
        self.assertEqual(client.get_prenom(), "User")
        self.assertEqual(client.get_email(), "test@email.fr")
    
    def test_str_client(self):
        """Test la méthode __str__"""
        client = Client(nom="Dupont", prenom="Jean", email="jd@email.fr")
        result = str(client)
        self.assertIn("Dupont", result)
        self.assertIn("jd@email.fr", result)


class TestCollaborateur(unittest.TestCase):
    """Tests pour la classe Collaborateur"""
    
    def test_creation_collaborateur(self):
        """Test la création d'un collaborateur"""
        collab = Collaborateur(
            nom="Admin",
            prenom="Super",
            email="admin@comart.fr",
            motDePasse="password123"
        )
        self.assertEqual(collab.get_nom(), "Admin")
        self.assertEqual(collab.get_email(), "admin@comart.fr")
    
    def test_mdp(self):
        """Test le getter du mot de passe"""
        collab = Collaborateur(nom="Test", prenom="User", email="test@email.fr", motDePasse="mdp")
        self.assertEqual(collab.get_mdp(), "mdp")


class TestDevis(unittest.TestCase):
    """Tests pour la classe Devis"""
    
    def test_creation_devis(self):
        """Test la création d'un devis"""
        devis = Devis(
            description="Mariage photo + vidéo",
            montantTotal=1500.00,
            dateEmission="2024-01-15",
            dateValidite="2024-02-15",
            idClient=1,
            idCollaborateur=1
        )
        self.assertEqual(devis.get_description(), "Mariage photo + vidéo")
        self.assertEqual(devis.get_montantTotal(), 1500.00)
        self.assertEqual(devis.get_statut(), StatutDevis.EN_ATTENTE)
    
    def test_creation_devis_avec_quantites(self):
        """Test la création avec photos et vidéos"""
        devis = Devis(
            description="Event",
            montantTotal=2000.00,
            dateEmission="2024-01-01",
            dateValidite="2024-12-31",
            idClient=1,
            idCollaborateur=1,
            quantitePhotos=100,
            quantiteVideos=2
        )
        self.assertEqual(devis.get_quantitePhotos(), 100)
        self.assertEqual(devis.get_quantiteVideos(), 2)
    
    def test_statut_par_defaut(self):
        """Test que le statut par défaut est EN_ATTENTE"""
        devis = Devis(
            description="Test",
            montantTotal=100.00,
            dateEmission="2024-01-01",
            dateValidite="2024-02-01",
            idClient=1,
            idCollaborateur=1
        )
        self.assertEqual(devis.get_statut(), StatutDevis.EN_ATTENTE)


class TestContrat(unittest.TestCase):
    """Tests pour la classe Contrat"""
    
    def test_creation_contrat(self):
        """Test la création d'un contrat"""
        contrat = Contrat(
            dateDebut="2024-01-01",
            montantGlobal=5000.00,
            idDevis=1
        )
        self.assertEqual(contrat.get_montantGlobal(), 5000.00)
        self.assertEqual(contrat.get_statut(), StatutContrat.EN_COURS)
    
    def test_creation_contrat_options(self):
        """Test la création avec toutes les options"""
        contrat = Contrat(
            dateDebut="2024-01-01",
            montantGlobal=3000.00,
            idDevis=1,
            duree=12,
            nbPublicationsPrevues=10,
            periodicite=Periodicite.MENSUELLE,
            typeContrat=TypeContrat.MARIAGE,
            conditionsPaiement="50% à la commande"
        )
        self.assertEqual(contrat.get_duree(), 12)
        self.assertEqual(contrat.get_periodicite(), Periodicite.MENSUELLE)
        self.assertEqual(contrat.get_typeContrat(), TypeContrat.MARIAGE)
    
    def test_est_en_cours(self):
        """Test la méthode est_en_cours"""
        contrat = Contrat(
            dateDebut="2024-01-01",
            montantGlobal=1000.00,
            idDevis=1
        )
        self.assertTrue(contrat.est_en_cours())


class TestPrestation(unittest.TestCase):
    """Tests pour la classe Prestation"""
    
    def test_creation_prestation(self):
        """Test la création d'une prestation"""
        prest = Prestation(
            datePrevue="2024-06-15",
            lieu="Studio Photo",
            typeprestation=TypePrestation.MARIAGE,
            idContrat=1,
            idClient=1
        )
        self.assertEqual(prest.get_lieu(), "Studio Photo")
        self.assertEqual(prest.get_typePrestation(), TypePrestation.MARIAGE)
    
    def test_creation_prestation_avec_photos_videos(self):
        """Test avec nombres de photos et vidéos"""
        prest = Prestation(
            datePrevue="2024-07-01",
            lieu="Salle des fêtes",
            typeprestation=TypePrestation.MARIAGE,
            nbPhotosPrevues=200,
            nbVideosPrevues=2,
            idContrat=1,
            idClient=1
        )
        self.assertEqual(prest.get_nbPhotosPrevues(), 200)
        self.assertEqual(prest.get_nbVideosPrevues(), 2)


class TestActivite(unittest.TestCase):
    """Tests pour la classe Activite"""
    
    def test_creation_activite(self):
        """Test la création d'une activité"""
        activite = Activite(
            typeActivite=TypeActivite.PRISE_DE_VUE,
            datePrevue="2024-06-15",
            idPrestation=1,
            idCollaborateur=1
        )
        self.assertEqual(activite.get_typeActivite(), TypeActivite.PRISE_DE_VUE)
        self.assertEqual(activite.get_statut(), StatutActivite.PREVUE)
    
    def test_statuts_activite(self):
        """Test les différents statuts"""
        activite = Activite(
            typeActivite=TypeActivite.RETOUCHE,
            datePrevue="2024-06-15",
            idPrestation=1,
            idCollaborateur=1
        )
        self.assertTrue(activite.est_terminee() is False)
        self.assertTrue(activite.est_en_cours() is False)


class TestFacture(unittest.TestCase):
    """Tests pour la classe Facture"""
    
    def test_creation_facture(self):
        """Test la création d'une facture"""
        facture = Facture(
            numeroFacture="FAC-2024-001",
            dateEmission="2024-01-15",
            montantTotal=1500.00,
            etat=EtatFacture.EN_ATTENTE,
            idContrat=1
        )
        self.assertEqual(facture.get_numeroFacture(), "FAC-2024-001")
        self.assertEqual(facture.get_montantTotal(), 1500.00)
        self.assertEqual(facture.get_etatFacture(),EtatFacture.EN_ATTENTE)


class TestPaiement(unittest.TestCase):
    """Tests pour la classe Paiement"""
    
    def test_creation_paiement(self):
        """Test la création d'un paiement"""
        paiement = Paiement(
            datePaiement="2024-02-15",
            montant=750.00,
            idFacture=1
        )
        self.assertEqual(paiement.get_montant(), 750.00)
        self.assertEqual(paiement.get_idFacture(), 1)
    
    def test_est_valide(self):
        """Test la validation du montant"""
        paiement = Paiement(datePaiement="2024-02-15", montant=100.00, idFacture=1)
        self.assertTrue(paiement.est_valide())
    
    def test_est_valide_negatif(self):
        """Test avec montant négatif"""
        paiement = Paiement(datePaiement="2024-02-15", montant=-100.00, idFacture=1)
        self.assertFalse(paiement.est_valide())


if __name__ == "__main__":
    unittest.main()
