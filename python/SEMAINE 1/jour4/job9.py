x = int(input("Entrez votre premiere note : "))
y = int(input("Entrez votre deuxieme note : "))
z = int(input("Entrez votre troisieme note : "))

def moyenne(x,y,z):
    result = (x + y + z) / 3
    return result

moyenne_etudiant = moyenne(x,y,z)
print(moyenne_etudiant)

if 0 <= moyenne_etudiant >= 7:
    print("L'élève doit faire des efforts")
elif 8 <= moyenne_etudiant >= 10:
    print("L'élève est moyen")
elif 11 <= moyenne_etudiant >= 14:
    print("Bonne élève")
elif 15 <= moyenne_etudiant >= 20:
    print("Très Bon élève")
else:
    print("Erreur, la moyenne ne peut pas excéder 20")

"""
on crée plusieur variable (3 differente)
on def une variable avec les parametre(variable)
    on crée une variable = a l'addition des 3 variables et on divise par 3
    puis on retourne cette fonction 

on crée une autre variable etant = a la fonction
et on print cette meme variable

si la moyenne est entre 0 et 7
    afficher 
si // entre 8 et 10
    afficher
si // entre 11 et 14
    afficher
si // entre 15 et 20
sinon print erreur car impossible 
de depasser 20
"""