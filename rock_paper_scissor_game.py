import random
cc=0
aa=0
b=0
while aa<5 and cc<5:
    a=input("Enter your choice :") 
    c=random.randint(1,3)
    if c==1:
        print("Computer chosse rock", flush=True)
    elif c==2:
        print("Computer chosse paper", flush=True)
    else:
        print("Computer chosse scissor", flush=True)
    if a=="Rock"or a=="rock":
        b=1
    elif a=="Paper" or a=="paper":
        b=2
    elif a=="scissor" or a=="Scissor":
        b=3
    if (b==1 and c==3) or (b==2 and c==1) or (b==3 and c==2):
        aa=aa+1
        print("You scored")
    elif b==c:
        print("Tie")
    else :
        cc=cc+1
        print("comp scored")
    print("Computer scored! Score -> You: ",aa," Computer:",cc)
if aa==5:
    print("You win")
elif cc==5:
    print("Computer win")