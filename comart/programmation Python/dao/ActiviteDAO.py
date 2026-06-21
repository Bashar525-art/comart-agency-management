from mysql.connector import Error
from dao.DAOSession import DAOSession
from classes.enums import StatutActivite


class ActiviteDAO:

   
    def insert_activite(self, activite):
        sql = """INSERT INTO Activite
                    (typeActivite, datePrevue, dureeEstimee,
                     statutActivite, idPrestation, idCollaborateur)
                 VALUES (%s, %s, %s, %s, %s, %s)"""
        valeurs = (
            activite.get_typeActivite_valeur(),
            activite.get_datePrevue(),
            activite.get_dureeEstimee(),
            activite.get_statut_valeur(),
            activite.get_idPrestation(),
            activite.get_idCollaborateur()
        )
        cursor = None
        connection = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            connection.commit()
            print("Activité créée avec succès")
            return cursor.lastrowid
        except Error as e:
            print(f"Erreur insertion activité : {e}")
            if connection:
             connection.rollback()
            return -1
        finally:
            if cursor:
                cursor.close()

    
    def delete_activite(self, activite):
        sql = "DELETE FROM Activite WHERE idActivite = %s"
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor()
            cursor.execute(sql, (activite.get_idActivite(),))
            connection.commit()
            return True
        except Error as e:
            print(f"Erreur suppression activité : {e}")
            connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()

    
    def update_activite(self, activite):
        sql = """UPDATE Activite
                 SET typeActivite=%s, datePrevue=%s, dureeEstimee=%s,
                     statutActivite=%s, idCollaborateur=%s
                 WHERE idActivite=%s"""
        valeurs = (
            activite.get_typeActivite_valeur(),
            activite.get_datePrevue(),
            activite.get_dureeEstimee(),
            activite.get_statut_valeur(),
            activite.get_idCollaborateur(),
            activite.get_idActivite()
        )
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            connection.commit()
            return True
        except Error as e:
            print(f"Erreur modification activité : {e}")
            connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()

    def update_statut(self, idActivite, statut):
        """Met à jour uniquement le statut d'une activité."""
        sql = "UPDATE Activite SET statutActivite = %s WHERE idActivite = %s"
        valeur = statut.value if isinstance(statut, StatutActivite) else statut
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor()
            cursor.execute(sql, (valeur, idActivite))
            connection.commit()
            return True
        except Error as e:
            print(f"Erreur update statut activité : {e}")
            connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()

   
    def find_activite(self, idActivite):
        sql = "SELECT * FROM Activite WHERE idActivite = %s"
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (idActivite,))
            rs = cursor.fetchone()
            return self._map(rs) if rs else None
        except Error as e:
            print(f"Erreur recherche activité : {e}")
            return None
        finally:
            if cursor:
                cursor.close()

    def find_by_prestation(self, idPrestation):
        """Retourne toutes les activités d'une prestation."""
        sql = """SELECT * FROM Activite
                 WHERE idPrestation = %s
                 ORDER BY datePrevue"""
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (idPrestation,))
            return [self._map(row) for row in cursor.fetchall()]
        except Error as e:
            print(f"Erreur find_by_prestation : {e}")
            return []
        finally:
            if cursor:
                cursor.close()

    def find_semaine(self):
        """Retourne les activités à réaliser cette semaine avec leurs responsables."""
        sql = """SELECT a.idActivite, a.typeActivite, a.datePrevue, a.dureeEstimee, a.statutActivite,
                        CONCAT(co.prenom,' ',co.nom) AS responsable,p.lieu
                 FROM Activite a
                 INNER JOIN Collaborateur co ON a.idCollaborateur = co.idCollaborateur
                 INNER JOIN Prestation p ON a.idPrestation    = p.idPrestation
                 WHERE a.datePrevue BETWEEN CURDATE()
                 AND DATE_ADD(CURDATE(), INTERVAL 7 DAY)
                 AND a.statutActivite != 'terminee'
                 ORDER BY a.datePrevue"""
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql)
            return cursor.fetchall()
        except Error as e:
            print(f"Erreur find_semaine : {e}")
            return []
        finally:
            if cursor:
                cursor.close()

    def find_all(self):
        sql = "SELECT * FROM Activite ORDER BY datePrevue"
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql)
            return [self._map(row) for row in cursor.fetchall()]
        except Error as e:
            print(f"Erreur find_all activités : {e}")
            return []
        finally:
            if cursor:
                cursor.close()

    
    def _map(self, rs):
        from classes.Activite import Activite
        return Activite(
            typeActivite = rs["typeActivite"],
            datePrevue  = rs["datePrevue"],
            idPrestation = rs["idPrestation"],
            idCollaborateur = rs["idCollaborateur"],
            dureeEstimee = rs["dureeEstimee"],
            statut = rs["statutActivite"],
            idActivite = rs["idActivite"]
        )
