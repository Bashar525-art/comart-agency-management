from mysql.connector import Error
from dao.DAOSession import DAOSession


class FactureDAO:

    def _etat_to_db(self, etat):
        return etat.value if hasattr(etat, "value") else etat

    def insert_facture(self, facture):
        sql = "INSERT INTO Facture(numeroFacture,dateEmission,montantTotal,etatFacture,idContrat) VALUES(%s,%s,%s,%s,%s)"
        valeurs = (
            facture.get_numeroFacture(),
            facture.get_dateEmission(),
            facture.get_montantTotal(),
            self._etat_to_db(facture.get_etatFacture()),
            facture.get_idContrat(),
        )
        cursor = None
        connection = None
        try:
            connection = DAOSession.get_connexion()
            if connection is None:
                print("Pas de connexion à la base de données")
                return None
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            res = cursor.lastrowid
            connection.commit()
            print("Facture créée avec succès")
            return res
        except Error as e:
            print(f"Erreur lors de l'insertion de la facture: {e}")
            print(sql)
            print(valeurs)
            print("rollback")
            if connection:
                connection.rollback()
            return -1
        finally:
            try:
                if cursor:
                    cursor.close()
            except Exception:
                pass

    def delete_facture(self, facture):
        sql = "DELETE FROM facture WHERE idFacture = %s"
        valeurs = (facture.get_idFacture(),)
        cursor = None
        connection = None
        try:
            connection = DAOSession.get_connexion()
            if connection is None:
                print("Pas de connexion à la base de données")
                return None
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            connection.commit()
            print("supression réussie")
            return True
        except Error as e:
            print("\n<--------------------------------------->")
            print(f"Erreur lors de la suppression de la facture: {e}")
            print(sql)
            print("rollback")
            if connection:
                connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()

    def update_facture(self, facture):
        sql = "UPDATE facture SET numeroFacture =%s, dateEmission=%s ,montantTotal=%s,etatFacture=%s,idContrat=%s WHERE idFacture=%s"
        valeurs = (
            facture.get_numeroFacture(),
            facture.get_dateEmission(),
            facture.get_montantTotal(),
            self._etat_to_db(facture.get_etatFacture()),
            facture.get_idContrat(),
            facture.get_idFacture(),
        )
        cursor = None
        connection = None
        try:
            connection = DAOSession.get_connexion()
            if connection is None:
                print("Pas de connexion à la base de données")
                return None
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            connection.commit()
            return True
        except Error as e:
            print(f"Erreur lors de la modification de la facture{e}")
            print(sql)
            print(valeurs)
            print("rollback")
            if connection:
                connection.rollback()
            return None
        finally:
            if cursor:
                cursor.close()

    def find_facture(self, idFacture):
        sql = "SELECT * FROM facture WHERE idFacture = %s"
        valeurs = (idFacture,)
        cursor = None
        connection = None
        try:
            connection = DAOSession.get_connexion()
            if connection is None:
                print("Pas de connexion à la base de données")
                return None
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, valeurs)
            rs = cursor.fetchone()
            if rs:
                return self.set_all_values(rs)
            return None
        except Error as e:
            print("\n<--------------------------------------->")
            print(f"Erreur lors de la recherche de la facture : {e}")
            print(sql)
            print(valeurs)
            return None
        finally:
            if cursor:
                cursor.close()

    def select_facture(self, facture):
        les_factures = []
        sql = "SELECT * FROM facture WHERE "
        critere_id = facture.get_idFacture()
        critere_numeroFacture = facture.get_numeroFacture()
        critere_dateEmission = facture.get_dateEmission()
        critere_montantTotal = facture.get_montantTotal()
        critere_etatFacture = facture.get_etatFacture()
        critere_idContrat = facture.get_idContrat()
        valeurs = []

        if (critere_id is not None) and (critere_id != -1):
            conditions.append("idContrat=%s")
            valeurs.append(critere_idContrat)
        elif (
            critere_numeroFacture is None
            and critere_dateEmission is None
            and critere_montantTotal is None
            and critere_etatFacture is None
            and critere_idContrat is None
        ):
            sql = "SELECT * FROM facture"
        else:
            conditions = []
            if critere_numeroFacture is not None:
                conditions.append("numeroFacture = %s")
                valeurs.append(critere_numeroFacture)
            if critere_dateEmission is not None:
                conditions.append("dateEmission = %s")
                valeurs.append(critere_dateEmission)
            if critere_montantTotal is not None:
                conditions.append("montantTotal = %s")
                valeurs.append(critere_montantTotal)
            if critere_etatFacture is not None:
                conditions.append("etatFacture = %s")
                valeurs.append(self._etat_to_db(critere_etatFacture))
            if critere_idContrat is not None:
                conditions.append("idContrat = %s")
                valeurs.append(critere_idContrat)
            if critere_id is not None:
                conditions.append("idFacture = %s")
                valeurs.append(critere_id)
            sql += " AND ".join(conditions)

        cursor = None
        connection = None
        try:
            connection = DAOSession.get_connexion()
            if connection is None:
                print("Pas de connexion à la base de données")
                return None
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, tuple(valeurs))
            rs = cursor.fetchall()
            for row in rs:
                les_factures.append(self.set_all_values(row))
        except Error as e:
            print("\n<--------------------------------------->")
            print(f"Erreur lors de la recherche de la facture : {e}")
            print(sql)
            print(valeurs)
        finally:
            if cursor:
                cursor.close()
        return les_factures

    def set_all_values(self, rs):
        from classes.Facture import Facture

        return Facture(
            rs["numeroFacture"],
            rs["dateEmission"],
            rs["montantTotal"],
            rs["etatFacture"],
            rs["idContrat"],
            rs["idFacture"],
        )
    
    def select_factures_par_client(self, idClient):
        cursor = None
        connection = None
        sql = "SELECT f.* FROM Facture f JOIN Contrat c ON f.idContrat = c.idContrat JOIN Devis d ON c.idDevis = d.idDevis WHERE d.idClient = %s"
        valeurs = (idClient,)
        les_factures = []
        try:
            connection = DAOSession.get_connexion()
            if connection is None:
                print("Pas de connexion à la base de données")
                return None
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, valeurs)
            rs = cursor.fetchall()
            for row in rs:
                les_factures.append(self.set_all_values(row))
            return les_factures
        except Error as e:
            print(f"Erreur lors de la recherche de la facture{e}")
            print(sql)
            print(valeurs)
            print("rollback")
            connection.rollback() 
            return None
        finally:
            if cursor:
                cursor.close()
