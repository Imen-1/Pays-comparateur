import json

def charger(nom_fichier):
    try:
        with open(nom_fichier, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def sauvegarder(elements, nom_fichier):
    with open(nom_fichier, "w", encoding="utf-8") as f:
        json.dump(
            elements,
            f,
            ensure_ascii=False,
            indent=4
        )