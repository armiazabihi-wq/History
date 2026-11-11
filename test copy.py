x = 5
while x < 6:
    print(x)
    x = x + 1



run = True
while run:
    try: 
        age = int(input("skriv in din ålder: "))
        if age > 0 and age < 120:
            print("Du har en mänsklig ålder.")
            run = False
        else:
            print("Skriv en mänsklig ålder.")
    except:
        print("Du måste använda heltal.")

print("Hejdå.")