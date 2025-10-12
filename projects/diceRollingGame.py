# import random

# print("Welcome user to Roll the Dice Game !!!")

# while True:
#     choice = input("Do you want to roll the dice (yes/no): ").strip().lower()
#     if choice == 'no':
#         print("Thanks for playing")
#         break
#     elif choice == 'yes':
#         num1 = random.randint(1,6)
#         num2 = random.randint(1,6)
#         print(f'({num1}, {num2})')
#     else :
#         print("Invalid input")


### Can choose number of dice and see how many times you rolled the dice :- 
import random

print("Welcome user to Roll the Dice Game !!!")
rolled = 0

while True:
    numberOfDice = input("How many dice you want to roll ???: ")
    choice = input("Do you want to roll the dice (y/n): ").strip().lower()
    if choice == 'n':
        print("Thanks for playing")
        print(f"You have rolled {rolled} times")
        break
    elif choice == 'y':
        try:
            n = int(numberOfDice)
            if n < 1:
                print("Please enter a positive number (greater than 0) of dice.")
                continue
            results = [random.randint(1, 6) for _ in range(n)]
            print(f'You rolled: {results}')
        except ValueError:
            print("Please enter a valid number for dice.")
        rolled += 1
    else :
        print("Invalid input")


