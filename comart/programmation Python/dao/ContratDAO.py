from mysql.connector import Error
from dao.DAOSession import DAOSession
from classes.enums import StatutContrat


class ContratDAO:

    
    def insert_contrat(self, contrat):
        """
        Insère un contrat. Vérifie d'abord que le devis associé est accepté.
        """
        cursor = None
        try:
            connection = DAOSession.get_connexion()

            # ── Vérification : le devis doit être accepté
            cursor = connection.cursor(dictionary=True)
            cursor.execute(
                "SELECT statutDevis FROM Devis WHERE idDevis = %s",
                (contrat.get_idDevis(),)
            )
            devis_row = cursor.fetchone()
            cursor.close()
            cursor = None

            if not devis_row:
                print("Erreur : devis introuvable.")
                return -1
            if devis_row["statutDevis"] != "accepte":
                print(f"Erreur : le devis doit être accepté "
                      f"(statut actuel : {devis_row['statutDevis']}).")
                return -1

            # ── Insertion
            sql = """INSERT INTO Contrat
                        (dateDebut, duree, nbPublicationsPrevues, periodicite,
                         typeContrat, montantGlobal, conditionsPaiement,
                         statutContrat, idDevis)
                     VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"""
            valeurs = (
                contrat.get_dateDebut(),
                contrat.get_duree(),
                contrat.get_nbPublicationsPrevues(),
                contrat.get_periodicite_valeur(),
                contrat.get_typeContrat_valeur(),
                contrat.get_montantGlobal(),
                contrat.get_conditionsPaiement(),
                contrat.get_statut_valeur(),
                contrat.get_idDevis()
            )
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            connection.commit()
            print("Contrat créé avec succès")
            return cursor.lastrowid

        except Error as e:
            print(f"Erreur insertion contrat : {e}")
            connection.rollback()
            return -1
        finally:
            if cursor:
                cursor.close()

    
    def delete_contrat(self, contrat):
        sql = "DELETE FROM Contrat WHERE idContrat = %s"
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor()
            cursor.execute(sql, (contrat.get_idContrat(),))
            connection.commit()
            return True
        except Error as e:
            print(f"Erreur suppression contrat : {e}")
            connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()

    
    def update_contrat(self, contrat):
        sql = """UPDATE Contrat
                 SET dateDebut=%s, duree=%s, nbPublicationsPrevues=%s,
                     periodicite=%s, typeContrat=%s, montantGlobal=%s,
                     conditionsPaiement=%s
                 WHERE idContrat=%s"""
        valeurs = (
            contrat.get_dateDebut(),
            contrat.get_duree(),
            contrat.get_nbPublicationsPrevues(),
            contrat.get_periodicite_valeur(),
            contrat.get_typeContrat_valeur(),
            contrat.get_montantGlobal(),
            contrat.get_conditionsPaiement(),
            contrat.get_idContrat()
        )
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            connection.commit()
            return True
        except Error as e:
            print(f"Erreur modification contrat : {e}")
            connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()

    def update_statut(self, idContrat, statut):
        sql = "UPDATE Contrat SET statutContrat = %s WHERE idContrat = %s"
        valeur = statut.value if isinstance(statut, StatutContrat) else statut
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor()
            cursor.execute(sql, (valeur, idContrat))
            connection.commit()
            return True
        except Error as e:
            print(f"Erreur update statut contrat : {e}")
            connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()

    
    def find_contrat(self, idContrat):
        sql = "SELECT * FROM Contrat WHERE idContrat = %s"
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (idContrat,))
            rs = cursor.fetchone()
            return self._map(rs) if rs else None
        except Error as e:
            print(f"Erreur recherche contrat : {e}")
            return None
        finally:
            if cursor:
                cursor.close()

    def find_en_cours(self):
        """Retourne tous les contrats en cours avec montant restant dû."""
        sql = """SELECT ct.idContrat,
                        COALESCE(c.raisonSociale,
                                 CONCAT(c.nom,' ',c.prenom)) AS client,
                        ct.montantGlobal,
                        ct.montantGlobal - COALESCE(SUM(p.montant), 0) AS resteDu,
                        ct.dateDebut, ct.duree, ct.periodicite,
                        ct.typeContrat, ct.statutContrat, ct.idDevis
                 FROM Contrat ct
                 INNER JOIN Devis d    ON ct.idDevis  = d.idDevis
                 INNER JOIN Client c   ON d.idClient  = c.idClient
                 LEFT JOIN  Facture f  ON f.idContrat = ct.idContrat
                 LEFT JOIN  Paiement p ON p.idFacture = f.idFacture
                 WHERE ct.statutContrat = 'en_cours'
                 GROUP BY ct.idContrat, client, ct.montantGlobal,
                          ct.dateDebut, ct.duree, ct.periodicite,
                          ct.typeContrat, ct.statutContrat, ct.idDevis"""
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql)
            return cursor.fetchall()   # retourne des dicts avec resteDu inclus
        except Error as e:
            print(f"Erreur find_en_cours : {e}")
            return []
        finally:
            if cursor:
                cursor.close()

    def get_reste_du(self, idContrat):
        """Calcule le montant restant dû pour un contrat."""
        sql = """SELECT ct.montantGlobal - COALESCE(SUM(p.montant), 0) AS resteDu
                 FROM Contrat ct
                 LEFT JOIN Facture f  ON f.idContrat = ct.idContrat
                 LEFT JOIN Paiement p ON p.idFacture = f.idFacture
                 WHERE ct.idContrat = %s
                 GROUP BY ct.idContrat, ct.montantGlobal"""
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (idContrat,))
            rs = cursor.fetchone()
            return rs["resteDu"] if rs else 0.0
        except Error as e:
            print(f"Erreur get_reste_du : {e}")
            return 0.0
        finally:
            if cursor:
                cursor.close()

    def find_all(self):
        sql = "SELECT * FROM Contrat ORDER BY dateDebut DESC"
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql)
            return [self._map(row) for row in cursor.fetchall()]
        except Error as e:
            print(f"Erreur find_all contrats : {e}")
            return []
        finally:
            if cursor:
                cursor.close()

    def find_id_client_by_contrat_or_devis(self, id_contrat):
        sql = """
            SELECT d.idClient
            FROM contrat c
            INNER JOIN devis d ON d.idDevis = c.idDevis
            WHERE c.idContrat = %s OR c.idDevis = %s
            LIMIT 1
        """
        cursor = None
        try:
            connection = DAOSession.get_connexion()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_contrat, id_contrat))
            row = cursor.fetchone()
            return int(row["idClient"]) if row and row.get("idClient") is not None else None
        except Error as e:
            print(f"Erreur find_id_client_by_contrat_or_devis : {e}")
            return None
        finally:
            if cursor:
                cursor.close()

    
    def _map(self, rs):
        from classes.Contrat import Contrat
        return Contrat(
            dateDebut = rs["dateDebut"],
            montantGlobal = rs["montantGlobal"],
            idDevis = rs["idDevis"],
            duree = rs["duree"],
            nbPublicationsPrevues = rs["nbPublicationsPrevues"],
            periodicite = rs["periodicite"],
            typeContrat = rs["typeContrat"],
            conditionsPaiement = rs["conditionsPaiement"],
            statut = rs["statutContrat"],
            idContrat = rs["idContrat"]
        )
