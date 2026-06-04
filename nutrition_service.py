def generer_plan(calories_cible, objectif, allergies=[]):
    suggestions = {
        "perte_de_poids": {
            "petit_dejeuner": ["Avoine + fruits rouges", "Yaourt grec + noix"],
            "dejeuner": ["Poulet grillé + salade verte", "Thon + quinoa"],
            "diner": ["Légumes sautés + oeuf", "Soupe de lentilles"],
            "collations": ["Pomme + amandes", "Carotte + houmous"]
        },
        "prise_de_masse": {
            "petit_dejeuner": ["Oeufs + pain complet + avocat", "Smoothie protéiné banane"],
            "dejeuner": ["Riz + poulet + légumes", "Pâtes + thon + tomate"],
            "diner": ["Saumon + patate douce", "Boeuf + riz basmati"],
            "collations": ["Banane + beurre de cacahuète", "Fromage blanc + miel"]
        },
        "maintien": {
            "petit_dejeuner": ["Müesli + lait", "Pain complet + oeuf"],
            "dejeuner": ["Salade composée + protéine", "Wrap légumes + poulet"],
            "diner": ["Poisson + légumes vapeur", "Omelette + salade"],
            "collations": ["Fruits secs", "Yaourt nature"]
        }
    }

    plan = suggestions.get(objectif, suggestions["maintien"])

    return {
        "calories_cibles": calories_cible,
        "objectif": objectif,
        "plan": plan,
        "calories_par_repas": {
            "petit_dejeuner": round(calories_cible * 0.25),
            "dejeuner": round(calories_cible * 0.35),
            "diner": round(calories_cible * 0.30),
            "collations": round(calories_cible * 0.10),
        }
    }