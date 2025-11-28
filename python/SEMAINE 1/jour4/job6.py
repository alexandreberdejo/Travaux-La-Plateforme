def signe(nombre):
    if nombre > 0:
        print("positif")
    elif nombre < 0:
        print("négatif")
    else:
        print("nul")



signe(5)
signe(-3)
signe(0)
signe(12)
signe(-7)

"""
on definie la fonction avec en parametre une variable 
    si la variable est superieur a 0
        on affiche positif
    si la variable est inferieur a 0
        on affiche negatif
    sinon
    on affiche nul

on appelle la fonction avec des valeurs differentes
"""