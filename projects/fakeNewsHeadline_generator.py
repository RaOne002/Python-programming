# 1. Import necessary libraries
import random

# 2. Add word lists for headline generation
subjects = ["The cat", "A scientist", "The president", "An alien", "A robot"]
actions = ["discovers", "invents", "destroys", "explores", "transforms"]
endings = ["a new planet", "a cure for a disease", "a time machine", "a hidden treasure", "a secret society"]

# 3. Start the headline generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    ending = random.choice(endings)

    headline = f"BREAKING NEWS : {subject} {action} {ending}"
    print("\n" + headline)

    user_input = input("\nDo you want another headline ?? (yes/no): ").strip().lower()
    if user_input == "no":
        break
        
# 4. Exit message
print("\nGoodbye, Thank you for using fake headline generator")

