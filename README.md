# VélôToulouse Data

Projet perso pour apprendre la data engineering : je récupère les données des vélos en libre-service VélôToulouse pour voir quelles stations sont souvent vides ou pleines, et où il faudrait placer les vélos la nuit.

**Projet en cours** : la collecte, la base de données et une première optimisation fonctionnent.

## Les étapes du projet

1. **Collecte** : un script Python récupère l'état des 466 stations toutes les 15 minutes, automatiquement dans le cloud (fait)
2. **Stockage** : les données vont dans une base PostgreSQL en ligne (fait)
3. **Analyse** : stations vides/pleines et heures de pointe avec SQL et pandas (en cours, il me faut plus de jours)
4. **Optimisation** : calculer quels vélos déplacer la nuit (première version faite)
5. **Tableau de bord** : afficher les résultats avec Streamlit (à faire)

## D'où viennent les données

J'utilise le flux officiel de JCDecaux au format GBFS (un format standard pour les vélos en libre-service), trouvé grâce à transport.data.gouv.fr :
https://api.cyclocity.fr/contracts/toulouse/gbfs/gbfs.json

## Comment ça marche

```
API JCDecaux -> GitHub Actions (toutes les 15 min) -> PostgreSQL (Neon) -> notebooks
```

La base a deux tables :
- `stations` : nom, position GPS et nombre de places
- `mesures` : pour chaque relevé, les vélos (mécaniques et électriques) et les places libres

Au début, je collectais sur mon PC dans un fichier CSV (`fetch.py`), mais il y avait des trous quand il était éteint. Je suis donc passé au cloud, et `import_csv.py` a copié l'ancien historique dans la base.

## L'optimisation

Pour chaque station, je regarde combien de vélos elle perd et gagne le matin, et j'en déduis combien il lui en faut à 6h. Ensuite, je résous un problème de transport (recherche opérationnelle, avec PuLP) pour trouver les déplacements les plus courts.

Premier résultat, **en simulation** : 13,5 stations vides ou pleines en moyenne entre 6h et midi, contre 37 sans rien faire. Il est provisoire : je n'ai que 4 matins, tous pendant les vacances de Noël. Je le recalculerai après la rentrée.

## Les fichiers

- `collect.py` : une collecte, lancée par GitHub Actions
- `load_stations.py` : met à jour la liste des stations
- `db/schema.sql` : la création des tables
- `analysis/visualiser.ipynb` : les graphiques
- `analysis/optimisation.ipynb` : l'optimisation et la carte des déplacements

## Lancer les notebooks

```
pip install -r requirements.txt
```

Il faut aussi une base PostgreSQL remplie, et un fichier `.env` avec son adresse :

```
DATABASE_URL=postgresql://...
```

## Les limites

- la collecte sur mon PC a laissé des trous entre le 21 et le 27 décembre
- une station vide cache des clients qu'on ne voit pas dans les données
- les distances sont à vol d'oiseau, pas par la route

## Ce que j'ai appris

- appeler une API avec `requests` et lire du JSON
- créer une base PostgreSQL et l'interroger en SQL
- automatiser un script dans le cloud sans mettre de mot de passe dans le code
- nettoyer et analyser des données avec pandas
- écrire un problème de recherche opérationnelle et le tester sur des jours non utilisés

Achraf NAIME, étudiant à l'ENSEEIHT (Sciences du Numérique)
