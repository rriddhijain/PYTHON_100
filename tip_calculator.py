print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))
tip1=tip/100+1
per_person= (bill/people)*tip1
print("each person should pay"+ str(round(per_person,2)))
