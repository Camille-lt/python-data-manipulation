# 🐍 Python Logic : Dictionnaires & List Comprehensions

Ce dépôt est dédié à l'apprentissage de la logique algorithmique en Python. Il regroupe des exercices de manipulation de données structurées sous forme de listes et de dictionnaires.

## 🎯 Concepts Clés
* **Dictionnaires** : Stockage de données par paires `clé: valeur`.
* **List Comprehensions** : Création de nouvelles listes de manière concise (syntaxe `[expression for item in list]`).
* **Filtrage Conditionnel** : Extraction de données spécifiques via des conditions `if` intégrées aux listes.
* **Calculs Natifs** : Utilisation de fonctions intégrées comme `sum()` pour l'agrégation de données.

---

## 🛠️ Exemples de Syntaxe Pythonique

### Filtrage (Sélection d'éléments)
Extraction d'éléments répondant à un critère spécifique :
`resultat = [item for item in ma_liste if item["cle"] == "valeur"]`

### Transformation (Modification de données)
Création d'une liste de valeurs transformées (ex: passage en majuscules) :
`noms = [item["nom"].upper() for item in ma_liste]`

### Agrégation (Calcul de totaux)
Calcul instantané d'une somme à partir d'une propriété numérique :
`total = sum(item["prix"] for item in ma_liste)`

---

## 📂 Organisation du Projet
* `01-gestion-donnees.py` : Manipulation de profils utilisateurs et rôles.
* `02-analyse-voyages.py` : Filtrage de destinations et calculs de budgets.

## 🚀 Installation et Utilisation
Ce projet a été développé et testé avec **Python 3.14**.
Pour exécuter les fichiers :
```bash
python3 nom_du_fichier.py