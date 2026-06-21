from mysql.connector import Error
from dao.DAOSession import DAOSession


class CollaborateurDAO:

    def insert_collaborateur(self, collabo):
        sql = "INSERT INTO collaborateur(nom,prenom,email,motDePasse) VALUES(%s,%s,%s,%s)"
        valeurs = (collabo.get_nom(), collabo.get_prenom(), collabo.get_email(), collabo.get_mdp())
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
            print("Collaborateur créée avec succès")
            return res
        except Error as e:
            print(f"Erreur lors de l'insertion du collaborateur: {e}")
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

    def delete_collaborateur(self, collabo):
        sql = "DELETE FROM collaborateur WHERE idCollaborateur = %s"
        valeurs = (collabo.get_idCollabo(),)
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
            print(f"Erreur lors de la suppression du collaborateur: {e}")
            print(sql)
            print("rollback")
            if connection:
                connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()

    def update_collaborateur(self, collabo):
        sql = "UPDATE collaborateur SET nom =%s, prenom=%s ,email=%s ,motDePasse=%s WHERE idCollaborateur=%s"
        valeurs = (
            collabo.get_nom(),
            collabo.get_prenom(),
            collabo.get_email(),
            collabo.get_mdp(),
            collabo.get_idCollabo(),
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
            print(f"Erreur lors de la modification du collaborateur{e}")
            print(sql)
            print(valeurs)
            print("rollback")
            if connection:
                connection.rollback()
            return None
        finally:
            if cursor:
                cursor.close()

    def find_collaborateur(self, idCollabo):
        sql = "SELECT * FROM Collaborateur WHERE idCollaborateur = %s"
        valeurs = (idCollabo,)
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
            print(f"Erreur lors de la recherche du collaborateur : {e}")
            print(sql)
            print(valeurs)
            return None
        finally:
            if cursor:
                cursor.close()

    def select_collaborateur(self, collabo):
        les_collaborateurs = []
        sql = "SELECT * FROM collaborateur WHERE "
        critere_id = collabo.get_idCollabo()
        critere_nom = collabo.get_nom()
        critere_prenom = collabo.get_prenom()
        critere_email = collabo.get_email()
        critere_mdp = collabo.get_mdp()
        valeurs = []

        if (critere_id is not None) and (critere_id != -1):
            sql += "idCollaborateur = %s"
            valeurs.append(critere_id)
        elif (
            critere_nom is None
            and critere_prenom is None
            and critere_email is None
            and critere_mdp is None
        ):
            sql = "SELECT * FROM collaborateur"
        else:
            conditions = []
            if critere_nom is not None:
                conditions.append("nom = %s")
                valeurs.append(critere_nom)
            if critere_prenom is not None:
                conditions.append("prenom = %s")
                valeurs.append(critere_prenom)
            if critere_email is not None:
                conditions.append("email = %s")
                valeurs.append(critere_email)
            if critere_mdp is not None:
                conditions.append("motDePasse = %s")
                valeurs.append(critere_mdp)
            if critere_id is not None:
                conditions.append("idCollaborateur = %s")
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
                les_collaborateurs.append(self.set_all_values(row))
        except Error as e:
            print("\n<--------------------------------------->")
            print(f"Erreur lors de la recherche du collaborateur : {e}")
            print(sql)
            print(valeurs)
        finally:
            if cursor:
                cursor.close()
        return les_collaborateurs

    def set_all_values(self, rs):
        from classes.Collaborateur import Collaborateur

        return Collaborateur(
            rs["nom"], rs["prenom"], rs["email"], rs["motDePasse"], rs["idCollaborateur"]
        )

    def authenticate(self, email, mdp):
        import hashlib

        mdp_hash = hashlib.sha256(mdp.encode("utf-8")).hexdigest()
        print(mdp_hash)
        sql = "SELECT * FROM Collaborateur WHERE email = %s AND motDePasse = %s"
        cursor = None
        connection = None
        try:
            connection = DAOSession.get_connexion()
            if connection is None:
                print("Pas de connexion à la base de données")
                return None
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (email, mdp_hash))
            rs = cursor.fetchone()
            if rs:
                return self.set_all_values(rs)
            return None
        except Error as e:
            print(f"Erreur authenticate : {e}")
            return None
        finally:
            if cursor:
                cursor.close()
