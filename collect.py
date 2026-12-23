"""Une collecte VélôToulouse -> PostgreSQL.

Lancé toutes les 15 minutes par GitHub Actions.
L'adresse de la base est lue dans la variable d'environnement DATABASE_URL
(un secret GitHub) : elle n'est jamais écrite dans le code.
"""
import os
from datetime import datetime
from zoneinfo import ZoneInfo

import psycopg
import requests

URL = "https://api.cyclocity.fr/contracts/toulouse/gbfs/v2/station_status.json"

REQUETE = """
    INSERT INTO mesures (horodatage, station_id, velos_dispo, velos_meca,
                         velos_elec, places_libres, en_service)
    SELECT %s, %s, %s, %s, %s, %s, %s
    WHERE EXISTS (SELECT 1 FROM stations WHERE station_id = %s)
"""

statut = requests.get(URL, timeout=30).json()
# Heure de Toulouse, sans fuseau (comme dans le CSV)
maintenant = datetime.now(ZoneInfo("Europe/Paris")).replace(tzinfo=None, microsecond=0)

lignes = []
for s in statut["data"]["stations"]:
    types = {t["vehicle_type_id"]: t["count"] for t in s.get("vehicle_types_available", [])}
    lignes.append((maintenant, s["station_id"], s["num_bikes_available"],
                   types.get("mechanical", 0), types.get("electrical", 0),
                   s["num_docks_available"], s["is_renting"], s["station_id"]))

with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
    with conn.cursor() as cur:
        cur.executemany(REQUETE, lignes)

print(maintenant, ":", len(lignes), "stations envoyées à PostgreSQL")
