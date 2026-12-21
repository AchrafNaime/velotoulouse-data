import requests
import psycopg

URL = "https://api.cyclocity.fr/contracts/toulouse/gbfs/v2/station_information.json"

CONNEXION = "dbname=velotoulouse user=postgres host=localhost port=5432"

REQUETE = """
    INSERT INTO stations (station_id, name, address, lat, lon, capacity)
    VALUES (%s, %s, %s, %s, %s, %s)
    ON CONFLICT (station_id) DO UPDATE SET
        name = EXCLUDED.name,
        address = EXCLUDED.address,
        lat = EXCLUDED.lat,
        lon = EXCLUDED.lon,
        capacity = EXCLUDED.capacity
"""

stations = requests.get(URL, timeout=30).json()["data"]["stations"]

with psycopg.connect(CONNEXION) as conn:
    with conn.cursor() as cur:
        for s in stations:
            cur.execute(REQUETE, (s["station_id"], s.get("name", ""), s.get("address"),
                                  s.get("lat"), s.get("lon"), s.get("capacity")))

print(len(stations), "stations enregistrées dans PostgreSQL")
