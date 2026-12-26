import requests
url = "https://api.worldbank.org/v2"
def indicateur(code, indicateur):
    lien = url + "/country/" + code + "/indicator/" + indicateur
    params = {
        "format": "json",
        "mrnev": 1
    }
    reponse = requests.get(lien, params=params, timeout=20)
    if reponse.status_code == 200:
        data = reponse.json()
        if len(data) > 1 and data[1]:
            return data[1][0]["value"] or 0
    return 0
def chercher_pays(code):
    code = code.upper()
    try:
        lien = url + "/country/" + code
        params = {"format": "json"}
        reponse = requests.get(
            lien,
            params=params,
            timeout=20
        )
        if reponse.status_code == 200:
            data = reponse.json()
            if len(data) > 1 and data[1]:
                p = data[1][0]
                population = indicateur(code, "SP.POP.TOTL")
                superficie = indicateur(code, "AG.SRF.TOTL.K2")
                return {
                    "nom": p["name"],
                    "code": code,
                    "region": p["region"]["value"],
                    "population": population,
                    "superficie": superficie
                }
            else:
                print("Code pays introuvable.")
        else:
            print("Erreur serveur :", reponse.status_code)
    except requests.exceptions.RequestException:
        print("Pas de connexion au reseau.")
    except (ValueError, KeyError, IndexError, TypeError):
        print("Erreur dans les donnees.")
    return None