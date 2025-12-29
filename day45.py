#how to make a game guess the number 
import random 
def guess_number():
    print("wellcome to 'Guess the number'!")
    number_to_guess=random.randint(1,100)
    attempts = 0
    while True:
        try:
            guess = int(input("Enter the number (1-100):"))
            attempts +=1
            if guess <number_to_guess:
                print("To low! Try again !!")
            elif guess >number_to_guess:
                print("Too high ! Try again ")
            else:
                print(f"Correct ! You guessed is in {attempts} attempts.")
        except ValueError:
            print("Pleas inter a valid number.")
guess_number()
