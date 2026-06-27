import random 
p = True
guess = str(random.randint(0,9))
print("generate number from 0 ot 9 ")
while p :
    number = input("enter you best guess") 
    if number == guess :
        print("you won")
        break 
    else :
        print("WORNG GUESS TEY AGAIN")
   

