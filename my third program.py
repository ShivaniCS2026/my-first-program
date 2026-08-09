import random
print("Welcome to Stone,paper and scissor game")
choices = ["rock" , "paper" , "scissor"]
player_choice = input("Enter your choice")
computer_choice = random.choice(choices)
if(player_choice == "rock" and computer_choice == "scissor"):
    print("You Win!!!");
    print(computer_choice)
elif(player_choice == "rock" and computer_choice == "paper"):
    print("Computer Wins!!!")
    print(computer_choice)
elif(player_choice == "paper" and computer_choice == "rock"):
    print("You Win!!!")
    print(computer_choice)
elif(player_choice == "paper" and computer_choice == "scissor"):
    print("Computer Wins!!!")
    print(computer_choice)
elif(player_choice == "scissor" and computer_choice == "paper"):
    print("You Win!!!")
    print(computer_choice)
elif(player_choice == "scissor" and computer_choice == "rock"):
    print("Computer wins!!!")
    import random
print("Welcome to Stone,paper and scissor game")
choices = ["rock" , "paper" , "scissor"]
player_choice = input("Enter your choice")
computer_choice = random.choice(choices)
if(player_choice == computer_choice):
    print("Its a tie")
elif(player_choice == "rock" and computer_choice == "scissor"):
    print("You Win!!!");
    print(computer_choice)
elif(player_choice == "rock" and computer_choice == "paper"):
    print("Computer Wins!!!")
    print(computer_choice)
elif(player_choice == "paper" and computer_choice == "rock"):
    print("You Win!!!")
    print(computer_choice)
elif(player_choice == "paper" and computer_choice == "scissor"):
    print("Computer Wins!!!")
    print(computer_choice)
elif(player_choice == "scissor" and computer_choice == "paper"):
    print("You Win!!!")
    print(computer_choice)
elif(player_choice == "scissor" and computer_choice == "rock"):
    print("Computer wins!!!")
    print(computer_choice)
else:
    print("Enter a valid choice.")
# later we will also add features to enter only lower letters and printing computer choice at the top itself would have easily skipped the steps in every if and else condition.
