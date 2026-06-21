class AuthService:
    @staticmethod
    def authenticate(email: str, password: str):
        try:
            from classes.Collaborateur import Collaborateur
            return Collaborateur.leDAOCollabo.authenticate(email.strip(), password.strip())
        except Exception:
            return None
