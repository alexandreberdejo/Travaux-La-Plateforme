langage = input("Entrez votre langage :")

def language():
    if langage == "JavaScript":
        print("tu est un dev Web")
    elif langage == "python":
        print("tu es un développeur IA")
    elif langage == "java":
        print("tu es un développeur logiciel")
    elif langage == "reactjs":
        print("tu es un développeur mobile")
    else:
        print("un jour, je serai le meilleur développeur...")
        
language()