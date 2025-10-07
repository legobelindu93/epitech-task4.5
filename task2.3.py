l1 = [True, True] 
l2 = [False, False] 
l3 = [True, False] 
l4 = [False, True]

print(l1,l2,l3,l4)

for sous_liste in l1,l2:
    # On vérifie si les deux premières valeurs sont True
    if sous_liste[0] and sous_liste[1]:
        print(f"Les deux premières valeurs sont vraies dans {sous_liste}")
    else:
        print(f"Pas les deux premières valeurs vraies dans {sous_liste}")

for sous_liste in l1,l2,l3,l4:
    # On vérifie si au moins une valeur est True
    if any(sous_liste):
        print(f"Au moins une valeur est vraie dans {sous_liste}")
    else:
        print(f"Aucune valeur vraie dans {sous_liste}")