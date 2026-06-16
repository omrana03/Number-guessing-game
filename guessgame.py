import random

number = random.randint(1,50)

print("Guess any number between 1 to 50")
print("you have 3 chance")

for i in range(3):
    guess = int(input("Enter your guess: "))
    
    if guess == number:
        print("you wim")
        break
    elif guess>number:
        print("too high")
    else:
        print("too low")
else:
    print("you lost")
    print("Number was:", number)