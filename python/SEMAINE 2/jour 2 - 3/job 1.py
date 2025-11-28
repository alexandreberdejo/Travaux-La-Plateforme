def draw_rectangle(width, height):
    print("|" + "-" * (width - 2) + "|")#ligne 1

    for i in range(height - 2):
        print("|" + " " * (width - 2) + "|")#ligne 2

    print("|" + "-" * (width - 2) + "|")#ligne 3

draw_rectangle(10, 3)

#pseudo code :
#on definie un fonction avec parametre widht et height
#afficher pour la ligne 1 (|) plus (-) multiplier par largeur -2 plus (|)
#puis on crée une boucle pour tout element avec la hauteur moin 2
#afficher pour la ligne 2 (|) plus espace mutipliser par largeur -2  plus (|) 
#afficher pour la ligne 3 (|) plus (-) multiplier par largeur -2 plus (|)
#test de la fonction avec parametre 10 et 3
