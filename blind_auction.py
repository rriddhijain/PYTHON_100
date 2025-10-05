print("Welcome to Blind auction")
bidders={}
def user_input():
    name=input("Enter your name")
    price=input("Amount you are bidding")
    bidders[name]=int(price)
    print("\n" * 20)

more_bidders=True

while more_bidders:
    user_input()
    yes_no=input("Are there more bidders")
    if yes_no=="yes":
        more_bidders = True
    else:
        more_bidders = False
largest=0
winner=""
for name in bidders:
    if bidders[name]>largest:
        largest=bidders[name]
        winner=name
print(f"The winner is {winner} with bid of {largest}")