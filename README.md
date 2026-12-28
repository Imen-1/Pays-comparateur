# Pays Comparateur
# Présentation du projet
c'est une application développée en Python permettant de rechercher et de consulter des informations statistiques sur différents pays à partir de l'API de la Banque mondiale (World Bank API).
Le projet permet de récupérer des données réelles, de les organiser et de les stocker dans un fichier JSON afin de faciliter leur consultation.
# Objectifs du projet
- Faciliter la recherche d'informations sur les pays.
- Consulter des données démographiques et géographiques.
- Utiliser une API externe pour récupérer des données réelles.
- Manipuler et organiser des données avec Python.
- Mettre en pratique la programmation modulaire.
# Fonctionnalités
- Recherche d'un pays à partir de son code.
- Affichage du nom du pays.
- Affichage du code du pays.
- Affichage de sa région.
- Consultation de la population.
- Consultation de la superficie.
- Enregistrement des informations dans un fichier JSON.
# Technologies utilisées
- **Python 3** : langage de programmation.
- **Requests** : bibliothèque permettant d'envoyer des requêtes HTTP.
- **World Bank API** : source des données statistiques.
- **JSON** : format de stockage des données.
- **Visual Studio Code** : environnement de développement.
- **Git & GitHub** : gestion des versions et collaboration.
# API utilisée
Le projet utilise la **World Bank API** :
https://api.worldbank.org/v2
Les indicateurs exploités sont :
- `SP.POP.TOTL` : Population totale.
- `AG.SRF.TOTL.K2` : Superficie totale en km².
Cette API permet d'obtenir des informations statistiques sur les différents pays.
# Structure du projet
Pays-comparateur
api.py
donnees.py
produit.py
data.json
README.md
# Organisation des fichiers
- **api.py** : responsable de la communication avec la World Bank API et de la récupération des informations.
- **donnees.py** : responsable de la gestion et du stockage des données dans le fichier JSON.
- **produit.py** : contient le programme principal et les fonctionnalités proposées à l'utilisateur.
- **data.json** : fichier utilisé pour conserver les données des pays.
# Réalisation du projet
IMEN LAYOUNI : module `api.py`.
HAIFA SAID : module `donnees.py`.
AMIRA SADEK : module `produit.py`.
# Amira sadek n'a  pas pu de publier son programme de vscode vers github car il était un problème lors de l'ouverture du dossier pour cela imen a copier le code de Amira el l'a publier dans github 
