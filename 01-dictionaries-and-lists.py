# Un tableau d'objets en JS devient une liste de dictionnaires en Python
destinations = [
    {"ville": "Paris", "pays": "France", "prix": 120, "est_capitale": True},
    {"ville": "Lyon", "pays": "France", "prix": 80, "est_capitale": False},
    {"ville": "Rome", "pays": "Italie", "prix": 150, "est_capitale": True},
    {"ville": "Milan", "pays": "Italie", "prix": 110, "est_capitale": False}
]

# --- 1. FILTRER (Garder les capitales) ---
capitales = [d for d in destinations if d["est_capitale"]]

# --- 2. TRANSFORMER (Liste des noms en MAJUSCULES) ---
noms_villes = [d["ville"].upper() for d in destinations]

# --- 3. CALCULER (Prix total) ---
prix_total = sum(d["prix"] for d in destinations)

# --- AFFICHAGE ---
print(f"Capitales trouvées : {capitales}")
print(f"Liste des noms : {noms_villes}")
print(f"Prix total du voyage : {prix_total}€")
