
# for n in range(1,n):
#     input("donner le chiffre de la table que vous voulez :")
#     print("la table de multiplication de  : ", n," est :")
#     for i in range(1,n):
#         print(i , " x ", n, " = ",i*n)

# n = int(input("donner le chiffre de la table que vous voulez :"))
# print("la table de multiplication de", n," est :")

# for i in range(1 ,n +1):
#     print(i,"x",n,"=",i*n)

n = int(input("Donner le chiffre jusqu'auquel vous voulez afficher les tables : "))

for x in range(1, n+1):
    print("La table de multiplication de", x, "est :")
    for i in range(1, 11):  # 1 à 10
        print(i, "x", x, "=", i*x)
    print()  # ligne vide pour séparer les tables