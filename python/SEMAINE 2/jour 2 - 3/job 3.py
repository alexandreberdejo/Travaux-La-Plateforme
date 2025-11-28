# n = int(input("quelle est la taille de votre tapis"))


    
# def tapis(n):
#     # Ligne du haut
#     print("+" + "-" * n + "+")
    
#     # Lignes du milieu
#     for i in range(n - 1 - i):
#         ligne = ""
#         for j in range(-1, n - 1):
#             if j == i:       # si on est sur la diagonale
#                 ligne += " "
#             else:
#                 ligne += "#"
#         print("|" + ligne + "|")
    
#     # Ligne du bas
#     print("+" + "-" * n + "+")


# # Test
# tapis(10)

n = int(input("Entrer la taille du tapis : "))

def draw_carpet(n):

    print("+" + (n * "-") + "+")
    
    i = 0

    while i < n:
        print("|", end = "")

        j = 0

        while j < n:
            if j == n - 1 - i:
                print(" ", end = "")
            else:
                print("#", end = "")
            j += 1
        print("|")

        i += 1

    print("+" + (n * "-") + "+")

draw_carpet(n)
