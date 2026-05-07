print("                           welcome to my game rock paper scissor ")

points = 0
point = 0

while True:

    shoot = ["rock","paper","scissor"]
    
    game = input("rock,paper,scissor SHOOT!! = ")
    
    import random
    index = random.randrange(len(shoot))
    give = shoot[index]
    
    if game.lower() not in shoot:
        print("type only rock paper scissor")
        point = point
        print("my points are",point)
        points = points
        print("Your points are",points)


    elif game.lower() == give:
        print("Oh! You think like me ")     
        print(f"my was {give}")
        point = point
        print("my points are",point)
        points = points
        print("Your points are",points)

    else:

        if game.lower()  == "rock" and give == "paper" :
            print("i won")
            print(f"my was {give}")
            point += 1
            print("my points are",point)
            points -= 1
            print("Your points are",points)

        elif game.lower()  == "rock" and give == "scissor":
            print("you won")
            print(f"my was {give}")
            point -= 1
            print("my points are",point)
            points += 1 
            print("Your points are",points)
            


        elif game.lower()  == "paper" and give == "rock":
            print("you won")           
            print(f"my was {give}")
            point -= 1
            print("my points are",point)
            points += 1 
            print("Your points are",points)



        elif game.lower() == "paper" and give == "scissor":
              
            print("i won")           
            print(f"my was {give}")
            point += 1
            print("my points are",point)
            points -= 1
            print("Your points are",points)


        elif game.lower() == "scissor" and give == "rock":
            print("i won")         
            print(f"my was {give}")
            point += 1
            print("my points are",point)
            points -= 1
            print("Your points are",points)


        elif game.lower() == "scissor" and give == "paper":
            print("you won")         
            print(f"my was {give}")
            point -= 1
            print("my points are",point)
            points += 1 
            print("Your points are",points)

    
    