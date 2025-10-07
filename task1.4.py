pokemon = {
    "pikachu":"Electrique",
    "Bulbasaur":"Herbe",
    "Charmander":"Feu",
    "Braségali":"feu",
}

pokemon["pikachu"] = {

   "electrique","les sous evolution sont : " "pichu","raichu"
}

types = {
    "Electric": [],
    "Grass": [],
    "Fire": []
}

print(types)
   
print(pokemon)
for poke,type in pokemon.items():
    print(f"le pokemon est {poke} et le type est {type}")