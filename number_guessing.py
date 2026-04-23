secret_number=12

attempts=0

while True:
    guess=int(input("Guess: "))
    attempts+=1
    
    if guess>secret_number:
        print("please your guess is too high")
    elif guess<secret_number:
        print("please your guess is too low")
    else:
        print("You won!!!")
        print("Number of attempts:",attempts)
        break
    