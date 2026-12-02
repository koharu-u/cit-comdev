import random

n = 0
n_rand = random.randint(0,10)

for i in range(5):
    n_guess = int(input("Guess (0-10)"))
    if n_rand == n_guess:
        print("You Win!")
        exit()
    if n_guess > n_rand:
        print("too high")
    elif n_guess < n_rand:
        print("too low")

print("You lose..")
print(f"Number is {n_rand}")
