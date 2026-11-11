import random as r

slump = r.randint(1, 11)


def GuessANumber():
    run = True
    while run:
         userinput = int(input("Välj ett tal nellan 1 och 10: "))
         try :
            if slump > userinput :
                print("1, (if) FEL! Mindre ", slump)
                break
            elif slump < userinput:
                print("2. (elif) fel! Större ", slump)
            else:
                print("3, (else). Rätt!!! Fantastiskt ", slump)
                break
         except:
             print("Något blev fel. Skrev du verkligen ett heltal?")

svar = input("Hej, vill du spela mitt fina spel? j/n")
if(svar == "j"):
    GuessANumber()
else:
    print("Ok, kanske någon annan gång.")

svar = input("Hej, vill du spela igen? j/n")
if(svar == "j"):
    GuessANumber()
else:
    

 GuessANumber()

print("Hej då")