import requests, csv, os, time
from datetime import datetime

URL = "https://api.cyclocity.fr/contracts/toulouse/gbfs/v2/station_status.json"
FICHIER = "data/mesures.csv"
COLONNES = ["horodatage", "station_id", "velos_dispo", "velos_meca",
            "velos_elec", "places_libres", "en_service"]

def collecter():
    statut = requests.get(URL, timeout=30).json()
    maintenant = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lignes = []
    for s in statut["data"]["stations"]:
        types = {t["vehicle_type_id"]: t["count"]
                 for t in s.get("vehicle_types_available", [])}
        lignes.append([maintenant, s["station_id"], s["num_bikes_available"],
                       types.get("mechanical", 0), types.get("electrical", 0),
                       s["num_docks_available"], s["is_renting"]])
    os.makedirs("data", exist_ok=True)
    nouveau = not os.path.exists(FICHIER)
    with open(FICHIER, "a", newline="", encoding="utf-8") as f:
        ecrivain = csv.writer(f)
        if nouveau:
            ecrivain.writerow(COLONNES)
        ecrivain.writerows(lignes)
    print(maintenant, ":", len(lignes), "stations enregistrées")

while True:
    try:
        collecter()
    except Exception as e:
        print("Erreur :", e)
    time.sleep(15 * 60)