# Projet Data Mining — Segmentation RFM
## Auteur

Saidou Abdoulaye Ba
L2 MIAGE — Université de Nouakchott
Matricule : C30703
----------------
Adama Amadou Deh
L2 DAII — Université de Nouakchott
Matricule : C25964
----------------
Daouda Aboubkrine Dia 
L2 MIAGE — Université de Nouakchott
Matricule : C26544
le lien de la video : https://drive.google.com/file/d/1xVLsjCsITSd4fTwSchrtQHPOrqtV9tza/view?usp=sharing
## Description

Ce projet réalise une segmentation des clients d’un site E-commerce grâce au modèle RFM et à l’algorithme K-Means.

Le dataset utilisé est le Online Retail Dataset provenant du UCI Machine Learning Repository.

---

## Structure du Projet

Projet_RFM/

data/
- OnlineRetail.csv
- OnlineRetail.parquet
- resultat_RFM.csv

notebooks/
- rfm_clustering.ipynb

images/
- histogramme_montant.png
- elbow_method.png
- silhouette_score.png
- clusters_2D.png
- clusters_3D.png

requirements.txt
README.md

---

## Technologies Utilisées

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn

---

## Méthodes utilisées

- Data Cleaning
- Feature Engineering
- RFM Analysis
- StandardScaler
- K-Means Clustering
- Elbow Method
- Silhouette Score

---

## Variables RFM

- Recence
- Frequence
- Montant

---

## Résultat

Les clients sont segmentés en plusieurs groupes :

- Champions
- Clients Fidèles
- Clients à Risque
- Petits Acheteurs

Chaque cluster possède une stratégie marketing adaptée.

---
