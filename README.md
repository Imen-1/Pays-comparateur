# Présentation du projet
Pays Comparateur est une application développée en Python qui permet de rechercher et de consulter des informations statistiques sur différents pays à partir de l'API de la Banque mondiale (World Bank API).
# Objectifs
- Faciliter la recherche d'informations sur les pays.
- Consulter des données démographiques et géographiques.
- Exploiter une API externe pour récupérer des données réelles.
- Manipuler et organiser des données avec Python.
# Fonctionnalités
- Recherche d'un pays à partir de son code.
- Affichage du nom du pays.
- Affichage du code du pays.
- Affichage de sa région.
- Consultation de la population.
- Consultation de la superficie.
# Technologies utilisées
- **Python 3**
- **Requests** : pour envoyer des requêtes HTTP.
- **World Bank API** : pour récupérer les données des pays.
- **Visual Studio Code** : environnement de développement.
- **Git & GitHub** : gestion et partage du code source.
# API utilisée
Le projet utilise la World Bank API :
https://api.worldbank.org/v2
Les indicateurs utilisés sont :
- `SP.POP.TOTL` : Population totale.
- `AG.SRF.TOTL.K2` : Superficie totale en km².
# Structure du projet
Pays-comparateur/
-api.py
-donnees.py
-produit.py
-main.py
-data.json
-README.me
# Gestion des données
Le projet utilise un fichier `data.json` pour stocker et organiser les informations relatives aux pays au format JSON.
Ce fichier permet de conserver les données et de les récupérer lors de l'exécution du programme.
# Réalisation du projet
api.py : IMEN LAYOUNI
donnes.py : HAIFA SAID
produit.py : AMIRA SADEK
