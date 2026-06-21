from mysql.connector import Error
from dao.DAOSession import DAOSession


class PrestationDAO:

    def _type_to_db(self, type_prestation):
        return type_prestation.value if hasattr(type_prestation, "value") else type_prestation

    def insert_prestation(self, prestation):
        sql = "INSERT INTO prestation(datePrevue,dateEffective,lieu,typePrestation,nbPhotosPrevues,nbVideosPrevues,idContrat,idClient) VALUES(%s,%s,%s,%s,%s,%s,%s,%s)"
        valeurs = (
            prestation.get_datePrevue(),
            prestation.get_dateEffective(),
            prestation.get_lieu(),
            self._type_to_db(prestation.get_typePrestation()),
            prestation.get_nbPhotosPrevues(),
            prestation.get_nbVideosPrevues(),
            prestation.get_idContrat(),
            prestation.get_idClient(),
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
            print("prestation créée avec succès")
            return res
        except Error as e:
            print(f"Erreur lors de l'insertion de la prestation: {e}")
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

    def delete_prestation(self, prestation):
        sql = "DELETE FROM prestation WHERE idPrestation = %s"
        valeurs = (prestation.get_idPrestation(),)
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
            print(f"Erreur lors de la suppression de la prestation: {e}")
            print(sql)
            print("rollback")
            if connection:
                connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()

    def update_prestation(self, prestation):
        sql = "UPDATE prestation SET datePrevue =%s, dateEffective=%s ,lieu=%s,typePrestation=%s,nbPhotosPrevues=%s,nbVideosPrevues=%s,idContrat=%s,idClient=%s WHERE idPrestation=%s"
        valeurs = (
            prestation.get_datePrevue(),
            prestation.get_dateEffective(),
            prestation.get_lieu(),
            self._type_to_db(prestation.get_typePrestation()),
            prestation.get_nbPhotosPrevues(),
            prestation.get_nbVideosPrevues(),
            prestation.get_idContrat(),
            prestation.get_idClient(),
            prestation.get_idPrestation(),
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
            print(f"Erreur lors de la modification de la prestation{e}")
            print(sql)
            print(valeurs)
            print("rollback")
            if connection:
                connection.rollback()
            return None
        finally:
            if cursor:
                cursor.close()

    def find_prestation(self, idprestation):
        sql = "SELECT * FROM prestation WHERE idPrestation = %s"
        valeurs = (idprestation,)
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
            print(f"Erreur lors de la recherche de la prestation : {e}")
            print(sql)
            print(valeurs)
            return None
        finally:
            if cursor:
                cursor.close()

    def select_prestation(self, prestation):
        les_prestations = []
        sql = "SELECT * FROM prestation WHERE "
        critere_id = prestation.get_idPrestation()
        critere_datePrevue = prestation.get_datePrevue()
        critere_dateEffective = prestation.get_dateEffective()
        critere_lieu = prestation.get_lieu()
        critere_typePrestation = prestation.get_typePrestation()
        critere_nbPhotos = prestation.get_nbPhotosPrevues()
        critere_nbVideos = prestation.get_nbVideosPrevues()
        critere_idContrat = prestation.get_idContrat()
        critere_idClient = prestation.get_idClient()
        valeurs = []

        if (critere_id is not None) and (critere_id != -1):
            sql += "idPrestation = %s"
            valeurs.append(critere_id)
        elif (
            critere_datePrevue is None
            and critere_dateEffective is None
            and critere_lieu is None
            and critere_typePrestation is None
            and critere_nbPhotos is None
            and critere_nbVideos is None
            and critere_idContrat is None
            and critere_idClient is None
        ):
            sql = "SELECT * FROM prestation"
        else:
            conditions = []
            if critere_datePrevue is not None:
                conditions.append("datePrevue = %s")
                valeurs.append(critere_datePrevue)
            if critere_dateEffective is not None:
                conditions.append("dateEffective = %s")
                valeurs.append(critere_dateEffective)
            if critere_lieu is not None:
                conditions.append("lieu = %s")
                valeurs.append(critere_lieu)
            if critere_typePrestation is not None:
                conditions.append("typePrestation = %s")
                valeurs.append(self._type_to_db(critere_typePrestation))
            if critere_nbPhotos is not None:
                conditions.append("nbPhotosPrevues = %s")
                valeurs.append(critere_nbPhotos)
            if critere_nbVideos is not None:
                conditions.append("nbVideosPrevues = %s")
                valeurs.append(critere_nbVideos)
            if critere_idContrat is not None:
                conditions.append("idContrat = %s")
                valeurs.append(critere_idContrat)
            if critere_idClient is not None:
                conditions.append("idClient = %s")
                valeurs.append(critere_idClient)
            if critere_id is not None:
                conditions.append("idPrestation = %s")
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
                les_prestations.append(self.set_all_values(row))
        except Error as e:
            print("\n<--------------------------------------->")
            print(f"Erreur lors de la recherche de la prestation : {e}")
            print(sql)
            print(valeurs)
        finally:
            if cursor:
                cursor.close()
        return les_prestations

    def find_by_contrat_or_devis(self, id_contrat):
        sql = """
            SELECT p.*
            FROM prestation p
            LEFT JOIN contrat c ON c.idContrat = p.idContrat
            WHERE p.idContrat = %s OR c.idDevis = %s
        """
        cursor = None
        connection = None
        try:
            connection = DAOSession.get_connexion()
            if connection is None:
                print("Pas de connexion à la base de données")
                return []
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_contrat, id_contrat))
            rs = cursor.fetchall()
            return [self.set_all_values(row) for row in rs]
        except Error as e:
            print(f"Erreur find_by_contrat_or_devis : {e}")
            return []
        finally:
            if cursor:
                cursor.close()

    def set_all_values(self, rs):
        from classes.Prestation import Prestation

        return Prestation(
            rs["datePrevue"],
            rs["dateEffective"],
            rs["lieu"],
            rs["typePrestation"],
            rs["nbPhotosPrevues"],
            rs["nbVideosPrevues"],
            rs["idContrat"],
            rs["idClient"],
            rs["idPrestation"],
        )
