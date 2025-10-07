# Exemple de listes avec deux valeurs booléennes chacune
listes = [
    [True, False],
    [False, False],
    [True, True],
    [False, True]
]

for i, lst in enumerate(listes):
    if lst[0] != lst[1]:  # XOR logique
        print(f"Liste {i} : exactement une valeur vraie")
    else:
        print(f"Liste {i} : zéro ou deux valeurs vraies")
