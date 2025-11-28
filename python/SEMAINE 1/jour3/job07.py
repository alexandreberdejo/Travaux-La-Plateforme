alphabet = "abcdefghijklmnopqrstuvwxyz" * 10

i = 0

ligne = 1

while i + ligne <= len(alphabet):
    print(alphabet[i:i+ligne])
    i += ligne
    ligne += 1