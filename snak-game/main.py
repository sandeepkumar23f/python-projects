'''
1 for snak
-1 for water
0 for gun

'''

computer = -1
youstr = input("Enter your number: ")
yourDict = {"s": 1, "w": -1,"g": 0}
you = yourDict[youstr]

if(computer == you):
    print("It's a draw")
else:
    if(computer == -1 and you==1):
        print("you win!")
    elif(computer == -1 and you==0):
        print("you lose")
    elif(computer == 1 and you==-1):
        print("you lose")
    elif(computer == 1 and you==0):
        print("You Won!")
    elif(computer == 0 and you==1):
        print("you lose")
    elif(computer == 0 and you==-1):
        print("you win")
    else:
        print("Something went wrong!")