import random
random = random.randint
guess = int(input("Enter a guess"))
for guess in range (1,11):
    if guess == random:
        print("correct")
    elif guess != random:
        print("wrong try again")
        guess = int(input("Enter a guess"))
    break

