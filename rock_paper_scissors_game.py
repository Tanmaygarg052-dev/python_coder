import random

def playgame():
    csc = 0
    asc = 0
    while asc < 5 and csc < 5:
        a = input("Enter your choice: ").strip().lower()
        if a == "rock":
            b = 1
        elif a == "paper":
            b = 2
        elif a == "scissor" or a == "scissors":
            b = 3
        else:
            print("Invalid choice, try again")
            continue

        c = random.randint(1, 3)
        if c == 1:
            print("Computer chose rock")
        elif c == 2:
            print("Computer chose paper")
        else:
            print("Computer chose scissors")

        if (b == 1 and c == 3) or (b == 2 and c == 1) or (b == 3 and c == 2):
            asc = asc + 1
            print("You scored")
        elif b == c:
            print("Tie")
        else:
            csc = csc + 1
            print("Computer scored")

        print("Score -> You:", asc, " Computer:", csc)

    if asc == 5:
        print("!! You win !!")
    else:
        print("Computer wins")

playgame()
while True:
    p = input("Do you want to play more (y/n): ").strip().lower()
    if p == "y":
        playgame()
    else:
        print("Thanks for playing")
        break
