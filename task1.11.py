data = {
    "dalmatians": 101,
    "pi": 3.14,
    "beast": 666,
    "life": 42,
    "googol": 10**100,
    "jordan": 23,
    "life, the universe and everything": 42,
    "emergency": 911,
    "euler": 2.71828
}
cle_max = max(data, key=data.get)
print("La clé avec la valeur maximale est :", cle_max)
print("La valeur correspondante est :", data[cle_max])
