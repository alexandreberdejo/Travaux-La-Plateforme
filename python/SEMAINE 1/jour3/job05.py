for numbers in range (2,1001):
    is_premier = True

    for diviseur in range (2,numbers):
        if numbers % diviseur == 0:
            is_premier = False
            break
    
    if is_premier:
        print(numbers)