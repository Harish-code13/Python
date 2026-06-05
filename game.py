import random

number = random.randint(1, 50)

print("Guess the number (1 to 50)")
print("You have 5 chances")

for i in range(5):
    guess = int(input("Enter your guess: "))

    if guess == number:
        print("You Win!")
        break
    elif guess > number:
        print("Too higher")
    else:
        print("Too low")

else:
    print("You Lost")
    print("Number was:", number)        
