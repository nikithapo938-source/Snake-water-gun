'''
1->snake
-1->water
0->gun
'''
import random
while True:
    computerstr = random.choice([-1,0,1])
    yourstr = input("Enter your choice(snake,water,gun): ")
    youDict = {"snake":"snake","water":"Water","gun":"gun"}
    reversedict={1:"Snake",-1:"Water",0:"gun"}
    print(f"Computer entered {reversedict[computerstr]}")
    print(f"You entered {youDict[yourstr]} ")

    if yourstr=="snake":
        if computerstr==1:
            print("It is a Draw")
        elif computerstr==-1:
            print("You won!")
        elif computerstr==0:
            print("you loose!")
    elif yourstr=="water":
        if computerstr==-1:
            print("It is a Draw")
        elif computerstr==1:
            print("You loose!")
        elif computerstr==0:
            print("you win!")
    elif yourstr=="gun":
        if computerstr==0:
            print("It is a Draw")
        elif computerstr==-1:
            print("You loose!")
        elif computerstr==1:
            print("you win!")
    else:
        print("Something went wrong!")


