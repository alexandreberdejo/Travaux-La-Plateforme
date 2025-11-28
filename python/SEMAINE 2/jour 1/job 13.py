# job13.py

# Fonction pour calculer la longueur sans utiliser len()
def fct_len(l):
    n = 0
    for _ in l:
        n += 1
    return n

# Fonction pour supprimer les doublons
def remove_duplicates(liste):
    new_list = []
    for element in liste:

        # Vérifier manuellement si l'élément est déjà dans new_list
        already_in = False
        for e in new_list:
            if e == element:
                already_in = True

        # Si pas trouvé, on l'ajoute
        if not already_in:
            new_list.append(element)

    return new_list


L = [10, 20, 30, 20, 10, 50, 60, 40, 80, 50, 40]
print(remove_duplicates(L))
