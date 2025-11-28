# job15.py

# Fonction pour calculer la longueur sans len()
def my_len(l):
    c = 0
    for _ in l:
        c += 1
    return c

# Fonction pour arrondir sans round()
# Règle : si la partie décimale >= 0.5 → arrondi supérieur, sinon inférieur
def my_round(x):
    entier = int(x)            # partie entière
    decimal = x - entier       # partie décimale

    if decimal >= 0.5:
        return entier + 1
    else:
        return entier

# Tri à bulles sans sort()
def my_sort(liste):
    n = my_len(liste)
    i = 0
    while i < n:
        j = 0
        while j < n - 1:
            if liste[j] > liste[j + 1]:
                liste[j], liste[j + 1] = liste[j + 1], liste[j]
            j += 1
        i += 1
    return liste


# Liste donnée
L = [22.4, 4.0, 16.22, 9.10, 11.00, 12.22, 14.20, 5.20, 17.50]

# Arrondir tous les éléments
rounded_list = []
for x in L:
    rounded_list.append(my_round(x))

# Trier la liste
sorted_list = my_sort(rounded_list)

print(sorted_list)
