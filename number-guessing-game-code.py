import random

lower_bound = int(input("Enter lower bound: "))
upper_bound = int(input("Enter upper bound: "))
random_number = random.randint(lower_bound, upper_bound)
minus = upper_bound - lower_bound

counter = 1

while minus > 1:
    minus //= 2
    counter += 1

print("You've only ", counter, " guesses!")

for i in range(1, counter + 1):
    guess = int(input("Guess a number: "))

    if guess == random_number:
        print("Congratulations you did it in ", i, " try!!!")
        break
    elif guess > random_number:
        print("You guessed too high!")
    elif guess < random_number:
        print("You guessed too small!")

    if i == counter:
        print("You run out of guesses. The correct number is ", random_number, ". Better Luck Next Time!")
        break