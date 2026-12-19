import random as rd
dl=input("select your diffifculty level - easy(1,20), medium(1,100),hard(1,500)").lower().strip()
if dl=="easy":
     b=20
elif dl=="medium":
     b=100
elif dl=="hard":
     b=500
secret_number=rd.randint(1,b)
userguess=int(input("Take your first guess"))
attempt=1
while (secret_number!=userguess):
    if userguess<secret_number:
        print("Higher")
    elif userguess>secret_number:
        print("Lower")
    userguess=int(input("Guess again"))
    attempt+=1
if userguess==secret_number:
        print("You won")
        print(f"You won in {attempt} attempts!")