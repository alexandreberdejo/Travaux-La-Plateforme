# L = [7,54,9,20,2,43,8,50,2]
# croisant = []
# for i in L

# job12.py

def fct_len(lst):
    """Calcule la longueur d'une liste sans utiliser len()."""
    count = 0
    for _ in lst:
        count += 1
    return count


def sort_list(lst):
    """Trie la liste en ordre croissant sans utiliser de fonctions système."""
    n = fct_len(lst)
    # Tri à bulles
    for i in range(n):
        for j in range(n - 1):
            if lst[j] > lst[j + 1]:
                # Échange
                temp = lst[j]
                lst[j] = lst[j + 1]
                lst[j + 1] = temp
    return lst


L = [7, 11, 42, 39, 2]
print(sort_list(L))
