# Fichier : 02-animalerie-logic.py

# --- LES DONNÉES DE DÉPART ---
pets = [
    {"nom": "Rex", "espece": "chien", "age": 5, "disponible": True},
    {"nom": "Minou", "espece": "chat", "age": 2, "disponible": False},
    {"nom": "Igor", "espece": "chien", "age": 8, "disponible": True},
    {"nom": "Bubulle", "espece": "poisson", "age": 1, "disponible": True}
]

# --- DÉFI 1 : Le Filtrage ---
# Objectif : Garder uniquement les animaux dont l'espece est "chien" ET qui sont disponibles.
# Indice : [p for p in pets if p["espece"] == "chien" and p["disponible"] == True]
chiens_disponibles = [p for p in pets if p["espece"] == "chien" and p["disponible"]]

# --- DÉFI 2 : La Transformation ---
# Objectif : Créer une liste avec juste les noms des animaux en MAJUSCULES.
# Indice : [p["nom"].upper() for p in pets]
noms_en_majuscules = [p["nom"].upper() for p in pets]

# --- DÉFI 3 : Le Calcul ---
# Objectif : Calculer l'age total de tous les animaux.
# Indice : sum(p["age"] for p in pets)
age_total = sum(p["age"] for p in pets)

print("Chiens prêts à l'adoption :", chiens_disponibles)
print("Liste des noms :", noms_en_majuscules)
print("Somme des âges :", age_total)
