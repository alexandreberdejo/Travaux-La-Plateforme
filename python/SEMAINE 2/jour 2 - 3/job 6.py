"""
créé une variable avec input avec la note de l'eleves 
cration de la fonction 
"""
def liste_arrondie(list_note):
    list_result = []
    elt = 0
    while elt <len(list_note):
        note = list_note[elt]
        if note < 40:
            list_result.append(note)
        else:
            suivant = (note // 5 + 1)* 5
            diff = suivant - note
            if diff < 3:
                list_result.append(suivant)
            else:
                list_result.append(note)
        elt += 1
    return list_result
note = [34,45,23,78,76,39,21,77,12,90,67]
result = liste_arrondie(note)
print("la liste arrondie est : ",result)
