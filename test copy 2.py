name = input("Skriv ett namn: ")

character = input("Beskriv personen med det namnet med ett ord : (snäll/smart) ")

city = "Göteborg"

def makeSense(x, y, z):
    print(x, " är ", y, " och det beror på så klart att", x, "bor i", z)
    return "Hjälten vann"

def Addition(x, y):
    sum = x + y
    return sum

print(Addition(20, 30))