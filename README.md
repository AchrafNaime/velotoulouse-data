# VélôToulouse Data

Projet perso pour apprendre la data engineering : je récupère les données des vélos en libre-service VélôToulouse pour voir quelles stations sont souvent vides ou pleines, et à quelles heures.

**Projet en cours** : pour l'instant, la collecte des données fonctionne.

## Les étapes du projet

1. **Collecte** : un script Python récupère l'état des 466 stations toutes les 15 minutes (fait)
2. **Stockage** : mettre les données dans une base PostgreSQL (à faire)
3. **Analyse** : chercher les stations vides/pleines et les heures de pointe avec SQL et pandas (à faire)
4. **Tableau de bord** : afficher les résultats avec Streamlit (à faire)

## D'où viennent les données

J'utilise le flux officiel de JCDecaux au format GBFS (un format standard pour les vélos en libre-service), trouvé sur transport.data.gouv.fr :
https://api.cyclocity.fr/contracts/toulouse/gbfs/gbfs.json

## Comment ça marche

Le script `fetch.py` :
- appelle l'API toutes les 15 minutes
- garde pour chaque station le nombre de vélos (mécaniques et électriques) et de places libres
- ajoute les lignes dans un fichier CSV avec l'heure

Exemple de ligne :

```
2026-12-21 11:35:35,1,19,9,10,0,True
```

(heure, station, vélos dispo, mécaniques, électriques, places libres, en service)

## Lancer le projet

```
pip install -r requirements.txt
python fetch.py
```

## Ce que j'ai appris

- appeler une API avec `requests` et lire du JSON
- écrire un script qui tourne en continu sans planter (`try/except`)
- utiliser Git et GitHub pour un projet perso

Achraf NAIME, étudiant à l'ENSEEIHT (Sciences du Numérique)
