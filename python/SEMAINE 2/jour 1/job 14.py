# job14.py

# Fonction pour calculer la longueur d'un mot sans utiliser len()
def my_len(word):
    c = 0
    for _ in word:
        c += 1
    return c

def my_long_word(n, sentence):
    words = []
    word = ""

    # Découpage manuel des mots
    for char in sentence:
        if char != " ":
            word += char
        else:
            if word != "":
                words.append(word)
            word = ""
    # Ajouter le dernier mot si nécessaire
    if word != "":
        words.append(word)

    # Filtrer les mots plus longs que n
    result = ""
    for w in words:
        if my_len(w) > n:
            result += w + " "

    return result.strip()


# Exemple donné
sentence = "La peur est le chemin vers le côté obscur, la peur mène à la colère, la colère mène à la haine, la haine mène à la souffrance"
print(my_long_word(3, sentence))
