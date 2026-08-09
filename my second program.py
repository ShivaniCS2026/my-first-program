# number guessing game
import random
print("Welcome to the game")
Secret_number = random.randint(1, 10)
number_guess = int(input("Enter a number you wish between 1 to 10"));
number_guess= int(number_guess)
if(number_guess == Secret_number):
  print("Wow!!! You guessed it right");
elif(number_guess > Secret_number):
  print(f"Too high. Select a small number. The secret number was {Secret_number}");
elif(number_guess < Secret_number):
  print(f"Think little higher. The secret number was {Secret_number}");
else:
  print("Please enter a number between 1 to 10");
