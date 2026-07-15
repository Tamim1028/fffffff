import random
playing = True
number = str(random.randint(1,10))

print("T will generate a number betweed 1 to 10 and you have to guess the number one digit at a time")


while playing:
    guess = input("Give your best guess:")
    if number == guess:
        print(f"You Win! The number was {number}")
        break

    else:
        print("Incorrect.Try Again!")