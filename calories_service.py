def calculer_calories(poids_kg, taille_cm, age, sexe, activite):
    if sexe == "homme":
        bmr = 10 * poids_kg + 6.25 * taille_cm - 5 * age + 5
    else:
        bmr = 10 * poids_kg + 6.25 * taille_cm - 5 * age - 161

    facteurs = {
        "sedentaire": 1.2,
        "leger": 1.375,
        "modere": 1.55,
        "actif": 1.725,
        "tres_actif": 1.9
    }
    tdee = round(bmr * facteurs.get(activite, 1.2))
    return {
        "bmr": round(bmr),
        "tdee": tdee,
        "repas": {
            "petit_dejeuner": round(tdee * 0.25),
            "dejeuner": round(tdee * 0.35),
            "diner": round(tdee * 0.30),
            "collations": round(tdee * 0.10),
        }
    }