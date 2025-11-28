# phrase = input("quelle est votre phrase codé ? :")
# alphabet =list("abcdefghijklmnopqrstwxyz")

# def encodage(phrase,alphabet):
#     while
phrase = input("quelle est votre phrase codée ? : ")
alphabet = list("abcdefghijklmnopqrstuvwxyz")     
decalage = int(input("décalage ? : "))

def encodage(phrase, alphabet):
    resultat = []   # on va remplir une liste, puis la coller à la fin

    for lettre in phrase: 
        if lettre in alphabet:
            pos = alphabet.index(lettre)
            nouvelle_pos = (pos + decalage) % 26
            resultat.append(alphabet[nouvelle_pos])
        else:
            resultat.append(lettre)  # espaces, virgules, etc.

    return "".join(resultat)

print(encodage(phrase, alphabet))