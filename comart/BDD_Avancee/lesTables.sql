SHOW DATABASES;
CREATE DATABASE comart_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
SHOW DATABASES;
USE comart_db;
SELECT DATABASE();

CREATE TABLE Collaborateur (
    idCollaborateur INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    prenom VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    motDePasse VARCHAR(255) NOT NULL
);
SHOW TABLES;
SELECT DATABASE();
SHOW TABLES FROM comart_db;
CREATE TABLE Client (
    idClient INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(50),
    prenom VARCHAR(50),
    raisonSociale VARCHAR(100),
    adressePostale VARCHAR(200),
    telephone VARCHAR(30),
    email VARCHAR(100),
    statutClient ENUM('prospect', 'client', 'ancien') NOT NULL DEFAULT 'prospect',
    CONSTRAINT chk_client_identite CHECK (
        (nom IS NOT NULL AND prenom IS NOT NULL) OR raisonSociale IS NOT NULL
    )
);
DESCRIBE Client;
CREATE TABLE Devis (
    idDevis INT AUTO_INCREMENT PRIMARY KEY,
    description TEXT,
    quantitePhotos INT DEFAULT 0,
    quantiteVideos INT DEFAULT 0,
    montantTotal DECIMAL(10,2) NOT NULL,
    dateEmission DATE NOT NULL,
    dateValidite DATE NOT NULL,
    statutDevis ENUM('en_attente','accepte','refuse','expire') NOT NULL DEFAULT 'en_attente',
    idClient INT NOT NULL,
    idCollaborateur INT NOT NULL,
    CONSTRAINT fk_devis_client FOREIGN KEY (idClient) REFERENCES Client(idClient),
    CONSTRAINT fk_devis_collaborateur FOREIGN KEY (idCollaborateur) REFERENCES Collaborateur(idCollaborateur)
);
CREATE TABLE Contrat (
    idContrat INT AUTO_INCREMENT PRIMARY KEY,
    dateDebut DATE NOT NULL,
    duree INT,
    nbPublicationsPrevues INT,
    periodicite ENUM('hebdomadaire','mensuelle','annuelle'),
    typeContrat ENUM('communication_reguliere','mariage','evenement_pro','autre'),
    montantGlobal DECIMAL(10,2) NOT NULL,
    conditionsPaiement TEXT,
    statutContrat ENUM('en_cours','termine','annule') DEFAULT 'en_cours',
    idDevis INT NOT NULL UNIQUE,
    CONSTRAINT fk_contrat_devis FOREIGN KEY (idDevis) REFERENCES Devis(idDevis)
);
DELIMITER $$
CREATE TRIGGER verif_devis_avant_contrat
BEFORE INSERT ON Contrat
FOR EACH ROW
BEGIN
    DECLARE statut VARCHAR(20);
    SELECT statutDevis INTO statut FROM Devis WHERE idDevis = NEW.idDevis;
    IF statut != 'accepte' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Le devis doit etre accepte pour creer un contrat';
    END IF;
END$$
DELIMITER ;
CREATE TABLE Prestation (
    idPrestation INT AUTO_INCREMENT PRIMARY KEY,
    datePrevue DATE NOT NULL,
    dateEffective DATE,
    lieu VARCHAR(100),
    typePrestation ENUM('communication_reguliere','mariage','evenement_pro','autre'),
    nbPhotosPrevues INT DEFAULT 0,
    nbVideosPrevues INT DEFAULT 0,
    idContrat INT NOT NULL,
    idClient INT NOT NULL,
    CONSTRAINT fk_prestation_contrat FOREIGN KEY (idContrat) REFERENCES Contrat(idContrat),
    CONSTRAINT fk_prestation_client FOREIGN KEY (idClient) REFERENCES Client(idClient)
);
DESCRIBE Prestation;
CREATE TABLE Activite (
    idActivite INT AUTO_INCREMENT PRIMARY KEY,
    typeActivite ENUM('deplacement','prise_de_vue','retouche','montage','publication') NOT NULL,
    datePrevue DATE NOT NULL,
    dureeEstimee DECIMAL(5,2),
    statutActivite ENUM('prevue','en_cours','terminee') DEFAULT 'prevue',
    idPrestation INT NOT NULL,
    idCollaborateur INT NOT NULL,
    CONSTRAINT fk_activite_prestation FOREIGN KEY (idPrestation) REFERENCES Prestation(idPrestation),
    CONSTRAINT fk_activite_collaborateur FOREIGN KEY (idCollaborateur) REFERENCES Collaborateur(idCollaborateur)
);
CREATE TABLE Facture (
    idFacture INT AUTO_INCREMENT PRIMARY KEY,
    numeroFacture VARCHAR(30) NOT NULL UNIQUE,
    dateEmission DATE NOT NULL,
    montantTotal DECIMAL(10,2) NOT NULL,
    etatFacture ENUM('en_attente','payee','partiellement_payee') DEFAULT 'en_attente',
    idContrat INT NOT NULL,
    CONSTRAINT fk_facture_contrat FOREIGN KEY (idContrat) REFERENCES Contrat(idContrat)
);
CREATE TABLE Paiement (
    idPaiement INT AUTO_INCREMENT PRIMARY KEY,
    datePaiement DATE NOT NULL,
    montant DECIMAL(10,2) NOT NULL,
    idFacture INT NOT NULL,
    CONSTRAINT fk_paiement_facture FOREIGN KEY (idFacture) REFERENCES Facture(idFacture)
);
SHOW TABLES FROM comart_db;