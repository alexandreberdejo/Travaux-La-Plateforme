height = int(input("Entrer la hauteur du triangle : "))

def draw_triangle(height):

    if height < 2:
        print("Hauteur du triangle trop petite")
        return

    i = 1
    while i < height:
        space = height - i
        int = (i - 1) * 2

        if i == 1:
            print((space * " ") + "/" + "\\")
        else:
            print((space * " ") + "/" + (int * " ") + "\\")

        i += 1

    int = (height - 1) * 2
    print("/" + (int * "_") + "\\")

draw_triangle(height)

#On definie une fonction de parametre widht et height nommé triangle
#creer fonction draw_rectangle avec parametre de height
#condition si height < 2 print erreur
#i=1 while i < height: space = height - i, int = (i - 1) * 2
#condition if == 1: print(space " ") + "/" + ""
#else: print(space * " ") + "/" + (int * " ") + ""
#i += 1 (fin de boucle)
#int = (height - 1) * 2
#print "/" + (int * "_") + ""
#appeler la fonction