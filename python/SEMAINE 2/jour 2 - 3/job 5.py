# création d'une variable calcul avec parametre nombre de marche et taille 
# calcul de la descente: nombre de marche * taille
# calcul de la aller retour = descente * 2
# calcul du nombre de aller retour = aller retour * 5
# semaine = nombre aller retour * 7
# semaine en metre = semaine / 100
# print(semaine en metre)

nbr_de_marche = int(input("nombre de marche souhaité :"))
taille_marche = int(input("la taille des marche en cm :"))

def va_toilette(nbr_de_marche,taille_marche):
    descente = nbr_de_marche*taille_marche
    aller_retour = descente*2
    aller_retour_jour =aller_retour*5
    semaine= aller_retour_jour*7
    semaine_m = semaine/100
    return semaine_m

semaine_m = va_toilette(nbr_de_marche,taille_marche)

print(f"pour {nbr_de_marche} marche de {taille_marche} cm , le gardien parcours {semaine_m}m par semaine.")





