# <!-- ## Exercice 1 - CSV avec Pandas

# **Objectif** : Manipuler un fichier CSV de ventes

# **Données** : Créer un fichier `ventes.csv`
# ```csv
# date,produit,quantite,prix_unitaire,vendeur
# 2024-01-15,Laptop,2,899.99,Alice
# 2024-01-15,Souris,5,29.99,Bob
# 2024-01-16,Clavier,3,79.99,Alice
# 2024-01-16,Laptop,1,899.99,Charlie
# 2024-01-17,Souris,10,29.99,Alice
# ```

import csv
import pandas as pd

# **Tâches**

# 1. Charger le fichier avec Pandas

with open('produits.csv', 'r', encoding='utf-8') as file:
    df = pd.read_csv(file)

# 2. Ajouter une colonne `montant_total` (quantite × prix_unitaire)

df["montant_total"] = round(df["quantite"] * df["prix_unitaire"],2)
print(df)

# 3. Calculer le total des ventes par vendeur

df_total_ventes_vendeur = df.groupby("vendeur")["montant_total"].sum()
print(df_total_ventes_vendeur)

# 4. Calculer le total des ventes par produit

df_total_vente_produit = df.groupby("produit")["montant_total"].sum()
print(df_total_vente_produit)
# 5. Identifier le top 3 des ventes (montant le plus élevé)

df_top_3_ventes = df.sort_values("montant_total", ascending=False).iloc[0:3]
print(df_top_3_ventes)

# 6. Sauvegarder les résultats dans `ventes_analysees.csv` -->

df.to_csv(
    "ventes_analysees.csv",
    sep=",",
    encoding="utf-8",
    index=False,           # Ne pas inclure l'index
    header=True,           # Inclure les en-têtes
    columns=['date', 'produit', 'quantite', 'prix_unitaire','vendeur',"montant_total"] # Sélectionner des colonnes
)




