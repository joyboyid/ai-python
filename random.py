import random

print("Welcome to the Guessing Game!")
print("I'm thinking of a number between 1 and 10.")

number_to_guess = random.randint(1, 10)

print("Take a guess:")

guess = int(input())

if guess == number_to_guess:
    print("You guessed it right! Great job!")
else:
    print("Oops! The number was", number_to_guess)
