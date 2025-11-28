nom = input("entrez votre prénom : ")
nombre = int(input("entrez un nombre entre 1 et 10 : "))

while nombre < 1 and nombre > 10:   
        print("Erreur le chifre dépasse la plage")
        print (int(input("votre chiffre est correct Entrez a nouveau un nombre :")))
        break


def saluer(nom):
    print(f"bonjour {nom} !")

saluer(nom)

for i in range (1,nombre + 1):
    print(f"Répetition {i} : python c'est cool ! ")
