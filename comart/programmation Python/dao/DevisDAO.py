from mysql.connector import Error
from dao.DAOSession import DAOSession
from classes.enums import StatutDevis


class DevisDAO:

    
    def insert_devis(self, devis):
        sql = """INSERT INTO Devis
                    (description, quantitePhotos, quantiteVideos, montantTotal,
                     dateEmission, dateValidite, statutDevis, idClient, idCollaborateur)
                 VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"""
        valeurs = (
            devis.get_description(),
            devis.get_quantitePhotos(),
            devis.get_quantiteVideos(),
            devis.get_montantTotal(),
            devis.get_dateEmission(),
            devis.get_dateValidite(),
            devis.get_statut_valeur(),
            devis.get_idClient(),
            devis.get_idCollaborateur()
        )
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            connection.commit()
            print("Devis créé avec succès")
            return cursor.lastrowid
        except Error as e:
            print(f"Erreur insertion devis : {e}")
            connection.rollback()
            return -1
        finally:
            if cursor:
                cursor.close()

    
    def delete_devis(self, devis):
        sql = "DELETE FROM Devis WHERE idDevis = %s"
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor()
            cursor.execute(sql, (devis.get_idDevis(),))
            connection.commit()
            return True
        except Error as e:
            print(f"Erreur suppression devis : {e}")
            connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()

    
    def update_devis(self, devis):
        sql = """UPDATE Devis
                 SET description=%s, quantitePhotos=%s, quantiteVideos=%s,
                     montantTotal=%s, dateEmission=%s, dateValidite=%s,
                     statutDevis=%s
                 WHERE idDevis=%s"""
        valeurs = (
            devis.get_description(),
            devis.get_quantitePhotos(),
            devis.get_quantiteVideos(),
            devis.get_montantTotal(),
            devis.get_dateEmission(),
            devis.get_dateValidite(),
            devis.get_statut_valeur(),
            devis.get_idDevis()
        )
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            connection.commit()
            return True
        except Error as e:
            print(f"Erreur modification devis : {e}")
            connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()

    def update_statut(self, idDevis, statut):
        #Met à jour uniquement le statut d'un devis
        sql = "UPDATE Devis SET statutDevis = %s WHERE idDevis = %s"
        valeur_statut = statut.value if isinstance(statut, StatutDevis) else statut
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor()
            cursor.execute(sql, (valeur_statut, idDevis))
            connection.commit()
            return True
        except Error as e:
            print(f"Erreur update statut devis : {e}")
            connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()

   
    def find_devis(self, idDevis):
        sql = "SELECT * FROM Devis WHERE idDevis = %s"
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (idDevis,))
            rs = cursor.fetchone()
            return self._map(rs) if rs else None
        except Error as e:
            print(f"Erreur recherche devis : {e}")
            return None
        finally:
            if cursor:
                cursor.close()

    def find_by_client(self, idClient):
    #"Retourne tous les devis d'un client.
        sql = "SELECT * FROM Devis WHERE idClient = %s ORDER BY dateEmission DESC"
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (idClient,))
            return [self._map(row) for row in cursor.fetchall()]
        except Error as e:
            print(f"Erreur find_by_client : {e}")
            return []
        finally:
            if cursor:
                cursor.close()

    def find_sans_contrat(self):
        # Retourne les devis acceptés sans contrat associé
        sql = """
       SELECT d.*
       FROM Devis d
       LEFT JOIN Contrat ct ON ct.idDevis = d.idDevis
       WHERE ct.idContrat IS NULL
       """

        cursor = None

        try:
          connection = DAOSession.get_connexion()
          cursor = connection.cursor(dictionary=True)
          cursor.execute(sql)
 
          devis = [self._map(row) for row in cursor.fetchall()]

        
          return [
            d for d in devis
            if str(d.get_statut_valeur()).lower() == "accepte"
        ]

        except Error as e:
          print(f"Erreur find_sans_contrat : {e}")
          return []

        finally:
         if cursor:
            cursor.close()
    
    def _map(self, rs):
        from classes.Devis import Devis
        return Devis(
            description= rs["description"],
            montantTotal = rs["montantTotal"],
            dateEmission = rs["dateEmission"],
            dateValidite = rs["dateValidite"],
            idClient = rs["idClient"],
            idCollaborateur = rs["idCollaborateur"],
            quantitePhotos = rs["quantitePhotos"],
            quantiteVideos = rs["quantiteVideos"],
            statut = rs["statutDevis"],
            idDevis = rs["idDevis"]
        )
