from mysql.connector import Error
from dao.DAOSession import DAOSession


class PaiementDAO:

    
    def insert_paiement(self, paiement):
        """
        Insère un paiement et met à jour automatiquement l'état de la facture.
        """
        cursor = None
        try:
            connection = DAOSession.get_connexion()

           
            sql_insert = """INSERT INTO Paiement (datePaiement, montant, idFacture)
                            VALUES (%s, %s, %s)"""
            cursor = connection.cursor()
            cursor.execute(sql_insert, (
                paiement.get_datePaiement(),
                paiement.get_montant(),
                paiement.get_idFacture()
            ))
            id_genere = cursor.lastrowid
            cursor.close()
            cursor = None

           
            cursor = connection.cursor(dictionary=True)
            cursor.execute(
                """SELECT f.montantTotal,
                          COALESCE(SUM(p.montant), 0) AS totalPaye
                   FROM Facture f
                   LEFT JOIN Paiement p ON p.idFacture = f.idFacture
                   WHERE f.idFacture = %s
                   GROUP BY f.idFacture, f.montantTotal""",
                (paiement.get_idFacture(),)
            )
            rs = cursor.fetchone()
            cursor.close()
            cursor = None

            
            if rs:
                if rs["totalPaye"] >= rs["montantTotal"]:
                    nouvel_etat = "payee"
                elif rs["totalPaye"] > 0:
                    nouvel_etat = "partiellement_payee"
                else:
                    nouvel_etat = "en_attente"

                cursor = connection.cursor()
                cursor.execute(
                    "UPDATE Facture SET etatFacture = %s WHERE idFacture = %s",
                    (nouvel_etat, paiement.get_idFacture())
                )
                cursor.close()
                cursor = None

            connection.commit()
            print("Paiement enregistré avec succès")
            return id_genere

        except Error as e:
            print(f"Erreur insertion paiement : {e}")
            connection.rollback()
            return -1
        finally:
            if cursor:
                cursor.close()

    
    def delete_paiement(self, paiement):
        sql = "DELETE FROM Paiement WHERE idPaiement = %s"
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor()
            cursor.execute(sql, (paiement.get_idPaiement(),))
            connection.commit()
            return True
        except Error as e:
            print(f"Erreur suppression paiement : {e}")
            connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()

    
    def find_paiement(self, idPaiement):
        sql = "SELECT * FROM Paiement WHERE idPaiement = %s"
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (idPaiement,))
            rs = cursor.fetchone()
            return self._map(rs) if rs else None
        except Error as e:
            print(f"Erreur recherche paiement : {e}")
            return None
        finally:
            if cursor:
                cursor.close()

    def find_by_facture(self, idFacture):
        """Retourne tous les paiements d'une facture."""
        sql = """SELECT * FROM Paiement
                 WHERE idFacture = %s
                 ORDER BY datePaiement"""
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (idFacture,))
            return [self._map(row) for row in cursor.fetchall()]
        except Error as e:
            print(f"Erreur find_by_facture : {e}")
            return []
        finally:
            if cursor:
                cursor.close()

    def get_total_paye(self, idFacture):
        """Retourne le total des paiements pour une facture."""
        sql = """SELECT COALESCE(SUM(montant), 0) AS total
                 FROM Paiement WHERE idFacture = %s"""
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (idFacture,))
            rs = cursor.fetchone()
            return float(rs["total"]) if rs else 0.0
        except Error as e:
            print(f"Erreur get_total_paye : {e}")
            return 0.0
        finally:
            if cursor:
                cursor.close()

    def get_ca_mensuel(self, annee, mois):
        """Retourne le chiffre d'affaires d'un mois donné."""
        sql = """SELECT COALESCE(SUM(montant), 0) AS chiffreAffaires
                 FROM Paiement
                 WHERE YEAR(datePaiement)  = %s
                   AND MONTH(datePaiement) = %s"""
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (annee, mois))
            rs = cursor.fetchone()
            return float(rs["chiffreAffaires"]) if rs else 0.0
        except Error as e:
            print(f"Erreur get_ca_mensuel : {e}")
            return 0.0
        finally:
            if cursor:
                cursor.close()

    
    def _map(self, rs):
        from classes.Paiement import Paiement
        return Paiement(
            datePaiement = rs["datePaiement"],
            montant = rs["montant"],
            idFacture = rs["idFacture"],
            idPaiement = rs["idPaiement"]
        )
