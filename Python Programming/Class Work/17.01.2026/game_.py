import random

c = ["rock" ,"paper" ,"scissors"]
win = random.choice


while True:
    n= input("Enter The Choise(rock,Paper,Scissors):")

    if(n==win):
        print("Its Tile")

    elif(n=="rock" and win=="scissors" or n=="scissors" and win=="paper" or n== "paper" and win=="rock"):
        print("You Win")

    else:
        print("You loss")