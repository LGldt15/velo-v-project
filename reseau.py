
import csv
import math
from dataclasses import dataclass
from pathlib import Path




VELOV = Path(__file__).parent / "data" / "velov.csv"
POLYTECH = (45.779189, 4.867286) # latitude, longitude du bâtiment Polytech
BELLECOUR = (45.757814, 4.832011) # latitude, longitude de la place Bellecour



def distance_km(lat1, lng1, lat2, lng2):
    """Distance approchée en kilomètres entre deux points proches."""
    dx = (lng2 - lng1) * 111.32 * math.cos(math.radians((lat1 + lat2) / 2))
    dy = (lat2 - lat1) * 110.57
    return math.hypot(dx, dy)


#exercice 1: classe station
@dataclass(frozen=True)

class Station:
    """Station Velo v immuable, lue dans le fichier CSV."""
    numero: int
    nom: str
    commune: str
    places: int
    velos: int
    bornes_libres: int
    ouverte: bool
    lat: float
    lng: float

    @classmethod
    def depuis_ligne(cls,ligne):
        """constructeur"""

        return cls(
            numero=int(ligne["number"]),
            nom=ligne["name"],
            commune=ligne["commune"],
            places=int(ligne["bike_stands"]),
            velos=int(ligne["available_bikes"]),
            bornes_libres=int(ligne["available_bike_stands"]),
            ouverte=ligne["status"] == "OPEN",
            lat=float(ligne["lat"]),
            lng=float(ligne["lng"]),
        )

    @property
    def est_vide(self):
        """Retourne vrai si station est ouverte et vide"""
        return self.ouverte and self.velos == 0
    
    @property
    def est_pleine(self):
        """Retourne vrai si station est ouverte et pleine """
        return self.ouverte and self.bornes_libres== 0

    @property
    def taux_remplissage(self):
        """Retourne le taux de remplissage de la station en pourcentage"""
        if self.places==0:
            return 0
        #taux en pourcentage
        return (self.velos/self.places)*100

    def distance(self,lat,lng):
        """Retourne la distance entre 2 stations en km"""
        return distance_km(self.lat, self.lng, lat, lng)

#exercie 2
class StationInconnue(KeyError):

    pass









if __name__ == "__main__":
    print("tests")
    with open(VELOV, encoding="utf-8", newline="") as f:
        premiere = next(csv.DictReader(f))
    station = Station.depuis_ligne(premiere)
    print(station)
    print(station.velos, "vélos sur", station.places, "places")
    print("vide :", station.est_vide, "| pleine :", station.est_pleine)
    print("taux de remplissage :", round(station.taux_remplissage, 2))
    print(round(station.distance(*POLYTECH), 2), "km de Polytech")