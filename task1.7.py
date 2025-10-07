pokemon = {
    "Pikachu": {"type": "Electrique", "sous_evolutions": ["Pichu", "Raichu"]},
    "Bulbasaur": "Herbe",
    "Charmander": "Feu",
    "Braségali": "Feu"
}

types = {
    "Electrique": [],
    "herbe": [],
    "feu": []
}

types["Electrique"].append("Pikachu")     
types["herbe"].append("Bulbasaur")      
types["feu"].append("Charmander")      
types["herbe"].append("Leafeon")        
types["feu"].append("Scovillain")     


print(f"Pikachu est de type {pokemon['Pikachu']['type']}")





