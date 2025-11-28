L = [8, 24, 27, 48, 2,16, 9, 7, 84, 91]

somme = 0
for nombre_paire in L:
    if nombre_paire %2 ==0: #verifier si nombe est paire
        somme += nombre_paire #aditionner les paires a la somme initial
print(somme)

