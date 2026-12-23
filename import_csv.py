"""Importe l'historique data/mesures.csv dans PostgreSQL (à lancer une seule fois).

Le CSV a été rempli par un PC réglé sur l'heure du Maroc : on convertit les
horaires en heure de Toulouse, comme dans collect.py.
Relancer le script ne crée pas de doublons.
"""
import csv
import os
from datetime import datetime
from zoneinfo import ZoneInfo

import psycopg
from dotenv import load_dotenv

load_dotenv()  # lit DATABASE_URL dans le fichier .env (jamais envoyé sur GitHub)

FICHIER = "data/mesures.csv"
HEURE_PC = ZoneInfo("Africa/Casablanca")
HEURE_TOULOUSE = ZoneInfo("Europe/Paris")


def heure_toulouse(texte):
    d = datetime.fromisoformat(texte).replace(tzinfo=HEURE_PC)
    return d.astimezone(HEURE_TOULOUSE).replace(tzinfo=None)


with psycopg.connect(os.environ["DATABASE_URL"]) as conn, conn.cursor() as cur:
    # 1. Tout envoyer d'un coup dans une table temporaire (COPY = très rapide)
    cur.execute("""
        CREATE TEMP TABLE historique (
            horodatage TIMESTAMP, station_id TEXT, velos_dispo INTEGER,
            velos_meca INTEGER, velos_elec INTEGER, places_libres INTEGER,
            en_service BOOLEAN
        ) ON COMMIT DROP
    """)
    lues = 0
    with open(FICHIER, encoding="utf-8", newline="") as f:
        with cur.copy("COPY historique FROM STDIN") as copie:
            for r in csv.DictReader(f):
                copie.write_row((heure_toulouse(r["horodatage"]), r["station_id"],
                                 r["velos_dispo"], r["velos_meca"], r["velos_elec"],
                                 r["places_libres"], r["en_service"]))
                lues += 1

    # 2. Copier dans mesures : stations connues seulement, et sans doublons
    cur.execute("""
        INSERT INTO mesures (horodatage, station_id, velos_dispo, velos_meca,
                             velos_elec, places_libres, en_service)
        SELECT h.* FROM historique h
        JOIN stations s ON s.station_id = h.station_id
        WHERE NOT EXISTS (
            SELECT 1 FROM mesures m
            WHERE m.station_id = h.station_id AND m.horodatage = h.horodatage
        )
        ORDER BY h.horodatage
    """)
    ajoutees = cur.rowcount

print(lues, "lignes lues dans le CSV,", ajoutees, "ajoutées à PostgreSQL")
