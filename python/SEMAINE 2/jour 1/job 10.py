L = [8, 24, 27, 48, 2,16, 9, 102, 7, 84, 91]
nombre = 1
au_moin_un = False
for elt in L:
    if 25 <= elt <=90:
        nombre*= elt
        au_moin_un = True

if au_moin_un:
    print("produit des valeurs dans [25,90]",nombre)

else:
    print("Aucune valeur dans l’intervalle [25, 90].")
        