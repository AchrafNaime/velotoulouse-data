import requests
import json

BASE = "https://api.cyclocity.fr/contracts/toulouse/gbfs/v2/"

info = requests.get(BASE + "station_information.json").json()
stations = info["data"]["stations"]
print("Nombre de stations :", len(stations))
print(json.dumps(stations[0], indent=2, ensure_ascii=False))

statut = requests.get(BASE + "station_status.json").json()
print(json.dumps(statut["data"]["stations"][0], indent=2, ensure_ascii=False))