# L = [1,2,3,4,5]
# somme = L[1] +L[3]
# print(L)
# print(somme)


L = [1, 2, 3, 4, 5]

print(L)

# 1. Afficher la deuxième valeur de la liste
print("Deuxième valeur :", L[1])

# 2. Fonction qui remplace L[3] par la somme de L[2] et L[4]
def remplacer_par_somme_voisines(liste):
    liste[3] = liste[2] + liste[4]

# Appel de la fonction
remplacer_par_somme_voisines(L)

# Affichage de la liste après modification
print("Liste modifiée :", L)

# 3. Afficher la dernière valeur de la liste
print("Dernière valeur :", L[-1])