import random

easy_words = ['cat', 'dog', 'fish', 'bird', 'apple']
medium_words = ['elephant', 'giraffe', 'dolphin', 'kangaroo', 'penguin']
hard_words = ['hippopotamus', 'chimpanzee', 'rhinoceros', 'alligator', 'crocodile']

print("Welcome to our guessing game\n")
print("Choose a difficulty level : easy, medium, hard (Try guessing until you get success)\n")

level = input("Enter difficulty level easy, medium or hard: ").lower()
if level == "easy":
    secret = random.choice(easy_words)
elif level == "medium":
    secret = random.choice(medium_words)
elif level == "hard":
    secret = random.choice(hard_words)
else:
    print("Invalid message. Defaulting to easy level")
    secret = random.choice(easy_words)

attempts = 0

print("Guess the secret word\n")

while True:
    guess = input("Enter your guess: ").lower()
    attempts += 1

    if guess == secret:
        print(f"\nHurray 😀 you guessed the correct word 😊\n You done it in {attempts} attempts\n")
        break
    
    hint=""

    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint += "_"
        
    print("Hint: ", hint)
print("Game Over 👋")