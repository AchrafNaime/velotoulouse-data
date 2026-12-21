# VélôToulouse Data – pipeline de données open data

Projet personnel de data engineering : collecter, stocker et analyser l'utilisation des vélos en libre-service **VélôToulouse** (466 stations) pour repérer les stations souvent vides ou pleines et les heures de pointe.

> 🚧 Projet en cours – étape 1 (collecte) terminée.

## Architecture

```
API GBFS JCDecaux (temps réel, JSON)
        │
        ▼
1. Collecte      Python (requests), toutes les 15 min   ✅
        │
        ▼
2. Stockage      PostgreSQL (tables stations + mesures) ⏳
        │
        ▼
3. Analyse       SQL, pandas, Matplotlib                ⏳
        │
        ▼
4. Restitution   Tableau de bord Streamlit              ⏳
```

## Source des données

Flux officiel au standard **GBFS** (General Bikeshare Feed Specification), publié par JCDecaux / Cyclocity et référencé sur transport.data.gouv.fr :

- `station_information.json` : informations fixes (nom, position GPS, capacité)
- `station_status.json` : état en temps réel (vélos mécaniques / électriques disponibles, places libres)

URL du flux : https://api.cyclocity.fr/contracts/toulouse/gbfs/gbfs.json

## Étape 1 – Collecte (`fetch.py`)

Toutes les 15 minutes, le script :
1. interroge l'API `station_status` ;
2. extrait pour chaque station : vélos disponibles (mécaniques / électriques), places libres, état de service ;
3. ajoute les 466 lignes horodatées à un fichier CSV (historique).

La collecte est robuste aux erreurs réseau (`try/except`) et peut être planifiée avec le Planificateur de tâches Windows.

Format des données collectées :

| horodatage | station_id | velos_dispo | velos_meca | velos_elec | places_libres | en_service |
|---|---|---|---|---|---|---|
| 2026-12-21 11:35:35 | 1 | 19 | 9 | 10 | 0 | True |

## Lancer le projet

```bash
pip install -r requirements.txt
python fetch.py
```

Les données sont écrites dans `data/mesures.csv` (non versionné).

## Prochaines étapes

- [ ] Stockage dans PostgreSQL
- [ ] Analyse : stations vides/pleines, pics horaires, semaine vs week-end
- [ ] Tableau de bord Streamlit avec carte des stations

## Auteur

Achraf NAIME – élève ingénieur ENSEEIHT, Sciences du Numérique (HPC & Big Data)
