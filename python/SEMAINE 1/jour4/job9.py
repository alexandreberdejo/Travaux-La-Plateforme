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