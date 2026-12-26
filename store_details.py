def read_number(prompt):
    while True:
        value = input(prompt).strip()
        if value.isdecimal():
            return int(value)
        print("Please enter a whole number")

def customer_list():
    store = {}
    while True:
        name = input("Enter customer name (blank to stop): ").strip()
        if name == "":
            break
        store[name] = {
            "cost": read_number("Enter the cost: "),
            "items": read_number("Enter no. of items: "),
            "phone number": input("Enter the phone number: ").strip()
        }
    return store

my_store = customer_list()

while True:
    name = input("Which customer do you want to see (blank to exit): ").strip()
    if name == "":
        print("Thank you")
        break
    if name not in my_store:
        print("Customer not found")
        continue
    field = input("What do you want to see (cost/items/phone number): ").strip().lower()
    print(my_store[name].get(field, "No such field"))
