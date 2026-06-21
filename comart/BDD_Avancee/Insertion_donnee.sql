USE comart_db;
SELECT DATABASE();
INSERT INTO Collaborateur(nom, prenom, email, motDePasse) VALUES
('Dupont',  'Alice',  'alice.dupont@comart.fr',  '4e40e8ffe0ee32fa53e139147ed559229a5930f89c2204706fc174beb36210b3'),
('Martin',  'Bruno',  'bruno.martin@comart.fr',  '6c2bac3db32cdaaae2c06ca98c9f477f34b879ea9773c9b81a4d0b5e3c04a5d9'),
('Leroy',   'Claire', 'claire.leroy@comart.fr',  '8534c8c14f2bd51842ce3fa3e4f858c8043a4255d45d4e5683fdc2f4fdb0e45b'),
('Bernard', 'David',  'david.bernard@comart.fr', 'b8c436be978b410efc45730fcb72a5620ff28cddcf4ef42162c75d2e5b999c51');
('Martin', 'Jean',  'test@comart.fr', 'cd6eec64a404c8bb0ef3ac0c8883c2d3eaa503a7b01047f5b578d78c2dba64e6');
SELECT * FROM Collaborateur;
INSERT INTO Client(nom, prenom, raisonSociale, adressePostale, telephone, email, statutClient) VALUES
(NULL, NULL, 'Boulangerie Lefevre',  '12 rue des Lilas, 54000 Nancy',    '0383112233', 'contact@lefevre.fr',  'client'),
(NULL, NULL, 'TechStart SARL',       '3 avenue Foch, 54000 Nancy',        '0383445566', 'info@techstart.fr',   'client'),
(NULL, NULL, 'Restaurant Chez Paul', '8 rue Stanislas, 54000 Nancy',      '0383778899', 'paul@chezpaul.fr',    'prospect'),
('Moreau', 'Julie',  NULL, '25 rue Pasteur, 54500 Vandoeuvre', '0601020304', 'julie.moreau@email.fr',  'client'),
('Petit',  'Thomas', NULL, '7 rue Victor Hugo, 54100 Nancy',   '0605060708', 'thomas.petit@email.fr',  'ancien');
SELECT * FROM Client;
INSERT INTO Devis (description, quantitePhotos, quantiteVideos, montantTotal, dateEmission, dateValidite, statutDevis, idClient, idCollaborateur) VALUES
('Reportage photo boulangerie + videos Instagram mensuelles', 50, 4,  3200.00, '2026-01-10', '2026-02-10', 'accepte',    1, 1),
('Shooting produit TechStart - catalogue annuel',            120, 0,  4500.00, '2026-02-05', '2026-03-05', 'accepte',    2, 2),
('Couverture ouverture restaurant Chez Paul',                 80, 2,  2800.00, '2026-03-01', '2026-04-01', 'en_attente', 3, 1),
('Photos mariage Julie Moreau',                             200, 1,  1800.00, '2026-03-15', '2026-04-15', 'accepte',    4, 3),
('Anniversaire prive Thomas Petit',                          30, 0,   600.00, '2025-11-20', '2025-12-20', 'expire',     5, 4),
('Refonte visuelle reseaux sociaux TechStart',                0, 8,  2400.00, '2026-04-01', '2026-05-01', 'refuse',     2, 2);
INSERT INTO Contrat (dateDebut, duree, nbPublicationsPrevues, periodicite, typeContrat, montantGlobal, conditionsPaiement, statutContrat, idDevis) VALUES
('2026-02-15', 12, 48, 'mensuelle', 'communication_reguliere', 3200.00, 'Paiement en 3 fois : 40% puis 30% puis 30%',    'en_cours', 1),
('2026-03-10',  2,  1, 'annuelle',  'autre',                   4500.00, 'Paiement en 2 fois : 50% commande 50% livraison','en_cours', 2),
('2026-05-01',  1,  1, 'annuelle',  'mariage',                 1800.00, 'Paiement unique a la reception des photos',      'en_cours', 4);
SELECT idContrat, typeContrat, montantGlobal, statutContrat, idDevis FROM Contrat;
INSERT INTO Prestation (datePrevue, dateEffective, lieu, typePrestation, nbPhotosPrevues, nbVideosPrevues, idContrat, idClient) VALUES
('2026-02-20', '2026-02-20', 'Boulangerie Lefevre Nancy',  'communication_reguliere', 15, 1, 1, 1),
('2026-03-20', NULL,         'Boulangerie Lefevre Nancy',  'communication_reguliere', 15, 1, 1, 1),
('2026-03-15', '2026-03-15', 'Studio ComArt Nancy',        'autre',                   60, 0, 2, 2),
('2026-03-16', '2026-03-16', 'Studio ComArt Nancy',        'autre',                   60, 0, 2, 2),
('2026-05-01', NULL,         'Chateau de Luneville',        'mariage',                200, 1, 3, 4);
SELECT idPrestation, datePrevue, dateEffective, typePrestation, idContrat, idClient FROM Prestation;
INSERT INTO Activite (typeActivite, datePrevue, dureeEstimee, statutActivite, idPrestation, idCollaborateur) VALUES
('deplacement',  '2026-02-20', 0.50, 'terminee', 1, 1),
('prise_de_vue', '2026-02-20', 3.00, 'terminee', 1, 1),
('retouche',     '2026-02-22', 2.00, 'terminee', 1, 1),
('publication',  '2026-02-25', 0.50, 'terminee', 1, 2),
('deplacement',  '2026-03-20', 0.50, 'prevue',   2, 1),
('prise_de_vue', '2026-03-20', 3.00, 'prevue',   2, 1),
('prise_de_vue', '2026-03-15', 6.00, 'terminee', 3, 2),
('retouche',     '2026-03-17', 4.00, 'en_cours', 3, 2),
('prise_de_vue', '2026-03-16', 6.00, 'terminee', 4, 2),
('retouche',     '2026-03-18', 4.00, 'prevue',   4, 2),
('deplacement',  '2026-05-01', 1.00, 'prevue',   5, 3),
('prise_de_vue', '2026-05-01', 8.00, 'prevue',   5, 3),
('montage',      '2026-05-10', 10.00,'prevue',   5, 3);
SELECT idActivite, typeActivite, statutActivite, dureeEstimee, idPrestation, idCollaborateur FROM Activite;
INSERT INTO Facture (numeroFacture, dateEmission, montantTotal, etatFacture, idContrat) VALUES
('FAC-2026-0001', '2026-02-15',  1280.00, 'payee',               1),
('FAC-2026-0002', '2026-06-15',   960.00, 'partiellement_payee', 1),
('FAC-2026-0003', '2026-10-15',   960.00, 'en_attente',          1),
('FAC-2026-0004', '2026-03-10',  2250.00, 'payee',               2),
('FAC-2026-0005', '2026-03-20',  2250.00, 'en_attente',          2),
('FAC-2026-0006', '2026-05-02',  1800.00, 'en_attente',          3);
SELECT idFacture, numeroFacture, montantTotal, etatFacture, idContrat FROM Facture;
INSERT INTO Paiement (datePaiement, montant, idFacture) VALUES
('2026-02-20', 1280.00, 1),
('2026-06-20',  500.00, 2),
('2026-03-15', 2250.00, 4);
SELECT * FROM Paiement;