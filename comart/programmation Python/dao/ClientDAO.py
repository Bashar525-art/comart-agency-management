from mysql.connector import Error
from dao.DAOSession import DAOSession

class ClientDAO:

    def insert_client(self,client):
        sql = "INSERT INTO client(nom,prenom,raisonSociale,adressePostale,telephone,email,statutClient) VALUES(%s,%s,%s,%s,%s,%s,%s)"
        valeurs = (client.get_nom(),client.get_prenom(),client.get_raisonSociale(),client.get_adressePostale(),client.get_telephone(),client.get_email(),client.get_statutClient().value)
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
            print("Client créée avec succès")
            return res
        except Error as e:
            print(f"Erreur lors de l'insertion du client: {e}")
            print(sql)
            print(valeurs)
            print("rollback")
            connection.rollback()  
            return -1
        finally:
            try:
                if cursor:
                    cursor.close()
            except:
                pass    
    

    def delete_client(self,client):
        sql = "DELETE FROM client WHERE idClient = %s"
        valeurs=(client.get_idClient(),)
        cursor = None
        connection = None
        try:
            connection = DAOSession.get_connexion()
            if connection is None:
                print("Pas de connexion à la base de données")
                return None
            cursor = connection.cursor()
            cursor.execute(sql,valeurs)
            connection.commit()
            print("supression réussie")
            return True
        except Error as e:
            print("\n<--------------------------------------->")
            print(f"Erreur lors de la suppression du client: {e}")
            print(sql)
            print("rollback")
            connection.rollback() 
            return False
        finally:
            if cursor:
                cursor.close()

    def update_client(self,client):
        sql = "UPDATE Client SET nom =%s, prenom=%s ,raisonSociale=%s,adressePostale=%s,telephone=%s,email=%s ,statutClient=%s WHERE idClient=%s"
        valeurs = (client.get_nom(),client.get_prenom(),client.get_raisonSociale(),client.get_adressePostale(),client.get_telephone(),client.get_email(),client.get_statutClient().value,client.get_idClient())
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
            print(f"Erreur lors de la modification du client{e}")
            print(sql)
            print(valeurs)
            print("rollback")
            connection.rollback() 
            return None
        finally:
            if cursor:
                cursor.close()

    def find_client(self,idClient):
        sql = "SELECT * FROM client WHERE idClient = %s"
        valeurs = (idClient,)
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
            else:
                return None
        except Error as e:
            print("\n<--------------------------------------->")
            print(f"Erreur lors de la recherche du client : {e}")
            print(sql)
            print(valeurs)
            return None
        finally:
            if cursor:
                cursor.close()

    def select_client(self, client):
        les_clients = []
        sql = "SELECT * FROM client WHERE "
        critere_id = client.get_idClient()
        critere_nom = client.get_nom()
        critere_prenom = client.get_prenom()
        critere_raisonSociale = client.get_raisonSociale()
        critere_adressePostale = client.get_adressePostale()
        critere_telephone = client.get_telephone()
        critere_email = client.get_email()
        critere_statutClient = client.get_statutClient()
        valeurs = []
        
        cursor = None
        connection = None
        
        if (critere_id is not None) and (critere_id!=-1):
            sql += "idClient = %s"
            valeurs.append(critere_id)
        elif critere_nom is None and critere_prenom is None and critere_raisonSociale is None and critere_adressePostale is None and critere_telephone is None and critere_email is None and critere_statutClient is None:
            sql = "SELECT * FROM client"
        else:
            conditions = []
            if critere_nom is not None:
                conditions.append("nom = %s")
                valeurs.append(critere_nom)
            if critere_prenom is not None:
                conditions.append("prenom = %s")
                valeurs.append(critere_prenom)
            if critere_raisonSociale is not None:
                conditions.append("raisonSociale = %s")
                valeurs.append(critere_raisonSociale)
            if critere_adressePostale is not None:
                conditions.append("adressePostale = %s")
                valeurs.append(critere_adressePostale)
            if critere_telephone is not None:
                conditions.append("telephone =%s")
            if critere_email is not None:
                conditions.append("email = %s")
            if critere_statutClient is not None :
                conditions.append("statutClient=%s")
            if critere_id is not None:
                conditions.append("idClient = %s")
                valeurs.append(critere_id)
            sql += " AND ".join(conditions)

        
        try:
            connection = DAOSession.get_connexion()
            if connection is None:
                print("Pas de connexion à la base de données")
                return None
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, tuple(valeurs))
            rs = cursor.fetchall()
            for row in rs:
                les_clients.append(self.set_all_values(row))
        except Error as e:
            print("\n<--------------------------------------->")
            print(f"Erreur lors de la recherche du client : {e}")
            print(sql)
            print(valeurs)
        finally:
            if cursor:
                cursor.close()
        return les_clients
    def set_all_values(self, rs):
        from classes.Client import Client
        un_client = Client(rs["nom"], rs["prenom"], rs["raisonSociale"], rs["adressePostale"],rs["telephone"],rs["email"],rs["statutClient"],rs["idClient"])
        return un_client
