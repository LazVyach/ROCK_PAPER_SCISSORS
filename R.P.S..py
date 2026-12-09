import os
import random
os.system("")
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"
print(f"{CYAN}ДОБРО ПОЖАЛОВАТЬ В ИГРУ КАМЕНЬ, НОЖНИЦЫ, БУМАГА{RESET}")
print("Выберите ход: Камень, Ножницы или Бумага (пиши с большой буквы)")
while True:
    a = 'Камень'
    b = 'Ножницы'
    c = 'Бумага'
    user_choice = input("Введите ваш ход ")
    if user_choice not in [a, b, c]:
        print("Неверный ввод")
        continue
    computer_choice = random.choice([a, b, c])
    print("Компьютер выбрал:")
    print(computer_choice)
    if user_choice == computer_choice:
        print("Ничья!")
    elif (user_choice == a and computer_choice == b) or \
         (user_choice == b and computer_choice == c) or \
         (user_choice == c and computer_choice == a):
        print("Ты выйграл!")
    else:
        print("Компьютер выйграл!")
    
    
