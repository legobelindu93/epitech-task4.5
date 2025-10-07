superheroes = {
    "Batman": {
        "id": 1,
        "aliases": ["Bruce Wayne", "Dark Knight"],
        "location": {
            "number": 1007,
            "street": "Mountain Drive",
            "city": "Gotham"
        }
    },
    "Superman": {
        "id": 2,
        "aliases": ["Kal-El", "Clark Kent", "The Man of Steel"],
        "location": {
            "number": 344,
            "street": "Clinton Street",
            "apartment": "3D",
            "city": "Metropolis"
        }
    }
}

superheroes["Wolverine"] = {
    "id": 3,
    "aliases": "no",
    "location": "no"
}
superheroes["Batman"]["aliases"].append("Caped Crusader")
print(superheroes["Batman"]["aliases"])
print(superheroes["Superman"]["aliases"])
print(superheroes["Wolverine"]["aliases"])
print(superheroes.get("lea","carcajou"),["aliases"])
