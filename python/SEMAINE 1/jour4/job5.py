def calcule(num1, operator, num2):
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        if num2 != 0:
            return num1 / num2
        else:
            return "Erreur : division par zéro"
    elif operator == "%":
        if num2 != 0:
            return num1 % num2
        else:
            return "Erreur : modulo par zéro"
    else:
        return "Opérateur inconnu"


print(calcule(10, "+", 5)) 
print(calcule(10, "/", 0))  
print(calcule(7, "%", 3))   

"""
on def la fonction avec les 3 parametre
puis on utilise la condition si +
renvoyer une addition 
si - 
renvoyer soustraction
si *
renvoyer multiplication
si / 
    on rajoute une condition if pour que si le nombre est egal a 0
        si c'est le cas on affiche erreur car il n'y a pas de division egal a 0
        sinon on affiche une division
sinon si aucun opperateur est reconnue 
    on affiche que l'operateur est inconnue 


on affiche les calcul
"""