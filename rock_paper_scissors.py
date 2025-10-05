import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

#solution 1

# computer=[rock,paper,scissors]
# y=random.randint(0,2)
# z=computer[y]
# x=int(input("Welcome to rock paper scissors /n to play enter 0 for rock, 1 for paper, 2 for scissors"))
# print("You chose:")
# if x==0:
#     print(rock)
#     print("computer chose:")
#     if y==0:
#         print(rock)
#         print("Its a tie")
#     elif y==1:
#         print(paper)
#         print("You lose")
#     else:
#         print(scissors)
#         print("You win")
# elif x==1:
#     print(paper)
#     print("computer chose:")
#     if y==0:
#         print(rock)
#         print("You win")
#     elif y==1:
#         print(paper)
#         print("Its a tie")
#     else:
#         print(scissors)
#         print("You loose")
# else:
#     print(scissors)
#     print("computer chose:")
#     if y==0:
#         print(rock)
#         print("You lose")
#     elif y==1:
#         print(paper)
#         print("You win")
#     else:
#         print(scissors)
#         print("Its a tie")


computer=[rock,paper,scissors]
y=random.randint(0,2)
z=computer[y]
x=int(input("Welcome to rock paper scissors /n to play enter 0 for rock, 1 for paper, 2 for scissors"))
print("You chose:")
print(computer[x])
print("Computer chose: /n", z)
if x>3:
    print("Invalid input")
elif x==0 and y==2:
    print("You win")
elif x==2 and y==0:
    print("You lose")
elif x>y:
    print("You win")
elif x<y:
    print("You lose")
elif x==y:
    print("Its a draw")