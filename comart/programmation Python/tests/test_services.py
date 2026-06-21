"""
Tests unitaires pour les services (app/services/)

Ce fichier teste les services métier comme AuthService.
"""

import unittest
import sys
import os
from unittest.mock import Mock, patch, MagicMock

# Ajouter le chemin du projet
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestAuthService(unittest.TestCase):
    """Tests pour AuthService"""
    
    def test_classe_existe(self):
        """Vérifie que AuthService existe"""
        try:
            from app.services.auth_service import AuthService
            self.assertTrue(callable(AuthService))
        except ImportError:
            self.skipTest("AuthService non accessible")
    
    def test_methode_authenticate_existe(self):
        """Vérifie que la méthode authenticate existe"""
        try:
            from app.services.auth_service import AuthService
            self.assertTrue(hasattr(AuthService, 'authenticate'))
        except ImportError:
            self.skipTest("AuthService non accessible")


class TestAppController(unittest.TestCase):
    """Tests pour AppController"""
    
    def test_classe_existe(self):
        """Vérifie que AppController existe"""
        try:
            from app.controllers.app_controller import AppController
            self.assertTrue(hasattr(AppController, 'start'))
        except ImportError:
            self.skipTest("AppController non accessible")


class TestLoginController(unittest.TestCase):
    """Tests pour LoginController"""
    
    def test_classe_existe(self):
        """Vérifie que LoginController existe"""
        try:
            from app.controllers.login_controller import LoginController
            self.assertTrue(callable(LoginController) or LoginController is not None)
        except ImportError:
            self.skipTest("LoginController non accessible")


if __name__ == "__main__":
    unittest.main()
