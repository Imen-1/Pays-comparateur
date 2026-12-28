import api
import donnes
pays = donnes.charger("data.json")
def afficher(p):
    print("\nPays :", p["nom"])
    print("Code :", p["code"])
    print("Region :", p["region"])
    print("Population :", p["population"])
    print("Superficie :", p["superficie"], "km2")
def rechercher(code):
    for p in pays:
        if p["code"] == code:
            return p
    return None
while True:
    print("\n===== COMPARATEUR DE PAYS =====")
    print("1. Ajouter un pays")
    print("2. Afficher les pays")
    print("3. Rechercher un pays")
    print("4. Comparer deux pays")
    print("5. Supprimer un pays")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    choix = input("Votre choix : ")
    if choix == "1":
        code = input("Code du pays : ").strip().upper()
        if rechercher(code):
            print("Pays deja enregistre.")
        else:
            resultat = api.chercher(code)
            if resultat:
                pays.append(resultat)
                donnes.sauvegarder(pays, "data.json")
                print("Pays ajoute avec succes.")
    elif choix == "2":
        if len(pays) == 0:
            print("Aucun pays enregistre.")
        else:
            for p in pays:
                afficher(p)
    elif choix == "3":
        code = input("Code du pays : ").strip().upper()
        resultat = rechercher(code)
        if resultat:
            afficher(resultat)
        else:
            print("Pays introuvable.")
    elif choix == "4":
        code1 = input("Code du premier pays : ").strip().upper()
        code2 = input("Code du deuxieme pays : ").strip().upper()
        p1 = rechercher(code1)
        p2 = rechercher(code2)
        if not p1 or not p2:
            print("Ajouter les deux pays avant de comparer.")
        elif code1 == code2:
            print("Veuillez choisir deux pays differents.")
        else:
            print("\n===== COMPARAISON =====")
            afficher(p1)
            afficher(p2)
            if p1["population"] > p2["population"]:
                print("Plus peuple :", p1["nom"])
            elif p2["population"] > p1["population"]:
                print("Plus peuple :", p2["nom"])
            else:
                print("Meme population.")
            if p1["superficie"] > p2["superficie"]:
                print("Plus grand :", p1["nom"])
            elif p2["superficie"] > p1["superficie"]:
                print("Plus grand :", p2["nom"])
            else:
                print("Meme superficie.")
    # Supprimer un pays
    elif choix == "5":
        code = input("Code du pays : ").strip().upper()
        resultat = rechercher(code)
        if resultat:
            pays.remove(resultat)
            donnes.sauvegarder(pays, "data.json")
            print("Pays supprime.")
        else:
            print("Pays introuvable.")
    elif choix == "6":
        if len(pays) == 0:
            print("Aucun pays enregistre.")
            continue
        total = 0
        for p in pays:
            total = total + p["population"]
        moyenne = total / len(pays)
        print("\n===== STATISTIQUES =====")
        print("Nombre de pays :", len(pays))
        print("Population totale :", total)
        print("Population moyenne :", round(moyenne))
    elif choix == "7":
        print("Au revoir !")
        break
    else:
        print("Choix invalide.")