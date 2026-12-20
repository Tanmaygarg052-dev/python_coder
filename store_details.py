def costumer_list():
    store={}
    while True:
        a=input("Enter costumer name: ")
        if a!="":
            cst= int(input("Enter the cost: "))
            itm=int(input("Enter no. of items: "))
            ph=int(input("Enter the phone number: "))
            store[a]={}
            store[a]["cost"]=cst
            store[a]["item"]=itm
            store[a]["phone number"]=ph
        else:
            break
    return store

my_store=costumer_list()
while True:
    a=input("Which costumer do you want to see: ")
    if a!="":
        b=input("What do you want to see: ")
        print(my_store[a][b.lower()])
    else:
        print("Thankyou")
        break