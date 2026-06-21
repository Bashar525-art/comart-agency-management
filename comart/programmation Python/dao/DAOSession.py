import mysql.connector
from mysql.connector import Error 
from dotenv import load_dotenv
import os
load_dotenv()
class DAOSession:
    # Propriétés statiques
    connection = None

    @staticmethod
    def creer_connection():
        try:
            DAOSession.connection = mysql.connector.connect(
                host=os.getenv("DB_HOST"),
                user=os.getenv("DB_LOGIN"), 
                password=os.getenv("DB_PASS"),
                database=os.getenv("DB_NAME"),
                port=os.getenv("DB_PORT")
            )
            if DAOSession.connection.is_connected():
                print("Connexion à la base de données réussie")
            else:
                print("Erreur de connexion à la base")
        except Error as e:
            print(f"Erreur durant la connexion à la base de données: {e}")

    @staticmethod
    def get_connexion():
        if DAOSession.connection is None:
            DAOSession.creer_connection()
        return DAOSession.connection
   
    @staticmethod
    def open():
        DAOSession.get_connexion().start_transaction()

    @staticmethod
    def close():
        DAOSession.get_connexion().commit()
        DAOSession.get_connexion().close()
        DAOSession.connection = None
        print("Fermeture de la connexion à la base de données")
    
