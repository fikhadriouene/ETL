# ============================================
# EXERCICE PANDAS - ANALYSE DE DONNÉES DE VENTES
# ============================================

import pandas as pd
import numpy as np
from datetime import *

# ============================================
# CRÉATION DES DONNÉES (à exécuter d'abord)
# ============================================

# Créer des données de ventes fictives
np.random.seed(42)

ventes = pd.DataFrame({
    'date': pd.date_range('2024-01-01', periods=100, freq='D'),
    'produit': np.random.choice(['Laptop', 'Smartphone', 'Tablette', 'Écouteurs', 'Montre'], 100),
    'categorie': np.random.choice(['Électronique', 'Accessoires'], 100),
    'ville': np.random.choice(['Paris', 'Lyon', 'Marseille', 'Toulouse', 'Nice'], 100),
    'quantite': np.random.randint(1, 10, 100),
    'prix_unitaire': np.random.randint(50, 1500, 100),
})

ventes['montant_total'] = ventes['quantite'] * ventes['prix_unitaire']

# Ajouter quelques valeurs manquantes
ventes.loc[np.random.choice(ventes.index, 5), 'ville'] = np.nan
ventes.loc[np.random.choice(ventes.index, 3), 'quantite'] = np.nan

# Créer un DataFrame pour les employés
employes = pd.DataFrame({
    'ville': ['Paris', 'Lyon', 'Marseille', 'Toulouse', 'Nice'],
    'nom_employe': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
    'salaire': [45000, 42000, 40000, 43000, 41000]
})

# Sauvegarder les CSV
ventes.to_csv('ventes.csv', index=False)
employes.to_csv('employes.csv', index=False)

print("✅ Fichiers CSV créés : ventes.csv et employes.csv\n")


# ============================================
# EXERCICES
# ============================================

# --- EXERCICE 1 : LECTURE DE DONNÉES ---
# 1.1 : Lire le fichier ventes.csv

with open('ventes.csv', 'r', encoding='utf-8') as file:
    df = pd.read_csv(file)

# 1.2 : Afficher les 10 premières lignes
print(df.head(10))
# 1.3 : Afficher les informations générales (types, valeurs manquantes)
print(df.info())
# 1.4 : Afficher les statistiques descriptives
print(df.describe())

# --- EXERCICE 2 : SÉLECTION ET FILTRAGE ---
# 2.1 : Sélectionner uniquement les colonnes 'produit', 'ville', 'montant_total'
print(df[["produit","ville","montant_total"]])
# 2.2 : Filtrer les ventes où le montant_total > 5000

print(df[df["montant_total"] > 5000])

# 2.3 : Filtrer les ventes de Laptop à Paris
print(df[df["ville"].isin(["Paris", "Lyon"])])

# 2.4 : Filtrer les ventes où la ville est Paris OU Lyon
print(df[(df["ville"]=="Paris") | (df["ville"]=="Lyon")])


# 2.5 : Filtrer les produits qui contiennent "phone" dans leur nom
print("PHONE")
print(df[(df["produit"].str.contains("phone"))])


# --- EXERCICE 3 : VALEURS MANQUANTES ---
# 3.1 : Compter le nombre de valeurs manquantes par colonne
print("nombre de valeurs manquantes : ",df.isna().sum())

# 3.2 : Afficher les lignes où 'ville' est manquante
print("Lignes où la ville est null")
print(df[(df["ville"].isnull())])

# 3.3 : Remplacer les valeurs manquantes de 'ville' par 'Inconnu'
df["ville"] = df["ville"].fillna("Inconnu")
print(df[(df["ville"]=="inconnu")])

# 3.4 : Supprimer les lignes où 'quantite' est manquante
df = df.dropna(subset=["quantite"])
print(df.info())

# --- EXERCICE 4 : GROUPBY ET AGRÉGATION ---
# 4.1 : Calculer le montant total des ventes par produit
print(df.groupby("produit")["montant_total"].sum())
# 4.2 : Calculer la moyenne du prix_unitaire par ville
print(round(df.groupby("ville")["prix_unitaire"].mean(),2))
# 4.3 : Calculer le montant total et la quantité totale par catégorie
print(df.groupby("categorie")[["montant_total","quantite"]].sum())
# 4.4 : Pour chaque ville, afficher le nombre de ventes, le montant total,
#       le montant moyen, le montant minimum et le montant maximum
print(df.groupby("ville")["montant_total"].agg([
    'count', 'sum', 'mean', 'min', 'max'
]))
# 4.5 : Grouper par ville ET produit, puis calculer la somme des montants
print(df.groupby(["ville", "produit"])["montant_total"].sum())


# --- EXERCICE 5 : MERGE (JOINTURE) ---
# 5.1 : Lire le fichier employes.csv
df2 = pd.read_csv("employes.csv")
print(df2)
# 5.2 : Fusionner les ventes avec les employés sur la colonne 'ville'
df_merge = df2.merge(df,on="ville")
print(df_merge)
# 5.3 : Calculer le montant total des ventes par employé
print(df_merge.groupby("nom_employe")["montant_total"].sum())


# --- EXERCICE 6 : TRI ET RANKING ---
# 6.1 : Trier les ventes par montant_total décroissant
print(df.sort_values("montant_total", ascending=False))
# 6.2 : Afficher les 5 ventes les plus importantes
print(df.sort_values("montant_total", ascending=False).iloc[0:5])
# 6.3 : Trier par ville (croissant) puis par montant_total (décroissant)
print(df.sort_values(by=["ville","montant_total"],ascending=[True,False]))

# --- EXERCICE 7 : COLONNES CALCULÉES ---
# 7.1 : Créer une colonne 'mois' à partir de la date
# 7.2 : Créer une colonne 'vente_importante' (True si montant > 5000)
# 7.3 : Créer une colonne 'categorie_montant' avec les règles suivantes :
#       'Petit' si montant < 2000
#       'Moyen' si 2000 <= montant < 5000
#       'Grand' si montant >= 5000


# --- EXERCICE 8 : PIVOT TABLE ---
# 8.1 : Créer un pivot table avec index=produit, columns=ville, 
#       values=montant_total (somme)
# 8.2 : Créer un pivot table du nombre de ventes par produit et par mois


# --- EXERCICE 9 : QUESTIONS BUSINESS ---
# 9.1 : Quel est le produit le plus vendu (en quantité) ?
# 9.2 : Quelle ville génère le plus de revenus ?
# 9.3 : Quel est le prix moyen d'un Laptop ?
# 9.4 : Combien de ventes ont été réalisées en mars 2024 ?
# 9.5 : Quel employé (basé sur sa ville) a généré le plus de ventes ?