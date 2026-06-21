USE comart_db;

SELECT 
    ct.idContrat,
    COALESCE(c.raisonSociale, CONCAT(c.nom, ' ', c.prenom)) AS client,
    ct.montantGlobal,
    ct.montantGlobal - COALESCE(SUM(p.montant), 0) AS resteDu
FROM Contrat ct
INNER JOIN Devis d    ON ct.idDevis    = d.idDevis
INNER JOIN Client c   ON d.idClient    = c.idClient
LEFT JOIN  Facture f  ON f.idContrat   = ct.idContrat
LEFT JOIN  Paiement p ON p.idFacture   = f.idFacture
WHERE ct.statutContrat = 'en_cours'
GROUP BY ct.idContrat, client, ct.montantGlobal;

SELECT SUM(p.montant) AS chiffreAffaires
FROM Paiement p
WHERE YEAR(p.datePaiement) = ?
  AND MONTH(p.datePaiement) = ?;

SELECT SUM(p.montant) AS chiffreAffaires
FROM Paiement p
WHERE YEAR(p.datePaiement) = 2026
  AND MONTH(p.datePaiement) = 2;

SELECT SUM(p.montant) AS chiffreAffaires
FROM Paiement p
WHERE YEAR(p.datePaiement) = 2026
  AND MONTH(p.datePaiement) = 3;
SELECT 
    d.idDevis,
    d.description,
    d.montantTotal,
    d.dateEmission,
    d.statutDevis,
    COALESCE(c.raisonSociale, CONCAT(c.nom, ' ', c.prenom)) AS client
FROM Devis d
INNER JOIN Client c   ON d.idClient = c.idClient
LEFT JOIN  Contrat ct ON ct.idDevis = d.idDevis
WHERE ct.idContrat IS NULL
  AND d.statutDevis IN ('en_attente', 'accepte');
SELECT 
    a.idActivite,
    a.typeActivite,
    a.datePrevue,
    a.dureeEstimee,
    a.statutActivite,
    CONCAT(co.prenom, ' ', co.nom) AS responsable,
    p.lieu
FROM Activite a
INNER JOIN Collaborateur co ON a.idCollaborateur = co.idCollaborateur
INNER JOIN Prestation p     ON a.idPrestation    = p.idPrestation
WHERE a.datePrevue BETWEEN CURDATE() AND DATE_ADD(CURDATE(), INTERVAL 7 DAY)
  AND a.statutActivite != 'terminee'
ORDER BY a.datePrevue;