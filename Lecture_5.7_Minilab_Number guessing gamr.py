# Guess the correct number 

secret_number = 7
while True:
 user_guess = float(input("Guess the secret number between 1 and 10:"))
 if user_guess == secret_number:
         print("Congratulations! You guessed the correct number.", secret_number)
         break

 elif user_guess < secret_number:
         print("Your guess is too low. Try again.")

 else:
        print("Your guess is too high. Try again.")
        continue
        