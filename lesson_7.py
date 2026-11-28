def summ(a, b):
    return a + b 

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    return a / b 


def menu():
    
        a = int(input("Введите цифру:"))
        b  = int(input("Введите цифру:"))
        i = input("""Введите цифру: 
        1 - складывание
        2 - вычитание
        3 - умножение
        4 - деление
        =""")

        if i == "1":
            return summ(a, b)
        elif i == "2":
            return subtraction(a, b)
        elif i == "3":
            return multiplication(a, b)
        elif i == "4":
            return division(a, b)
        else:
            return("Введите только цифры")

while True:
    if input("Введите стоп что бы остановить программу :") in "стоп":
        
        break
    print (menu())