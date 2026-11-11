import time
import random

def show_warning():
        print("Något håller på att röra sig i skuggorna mellan gatorna...")
        time.sleep(2)
        print("Det hörs fotsteg mellan gatorna..")
        time.sleep(2)

run = True

counter = 0
while run :

#info

    inventory = ["Guldig sköld"]

    hero_name = "He-man"

    hero_age = 28

    troll_name = "Trap Jaw"
    trap_jaw_health = 15

    hero_name = input("Vem ska historien handla om? ")
    hero_age = int(input("Hur gammal är han? "))
    print("Det här är historien om", hero_name)
    time.sleep(1.5)
    print(hero_name,"är", hero_age,"år gammal.")


    choice = input("Jag måste rädda Eternia från skurkarna!  (ja/nej: ")
    if choice == "ja": 

        print("Denna berättelse är om He-man och trollen")
        time.sleep(1.2)
        print(hero_name, "öppnar försiktigt dörren...")
        time.sleep(2)
        print(hero_name, "går ut i smygg och springer mellan gatorna.")
        time.sleep(2)
        print(hero_name,"har 0 guldmynt men har en mäktig guldig sköld!")

        show_warning()

        
    if choice == "nej":
        print("He-man går iväg besviken.")
        break

    gold = int(input("Hur många guldmynt har hjälten sen innan?"))

    gata_val = input("Vill du fortsätta till vänster eller höger mellan gatorna? (vänster/höger: ")
    event = random.randint(1, 2)
    if gata_val == "vänster":
             print(hero_name, "går genom gatan till vänster.")
             time.sleep(1.5)
             print(hero_name,"hittade en liten påse fylld med 10 guldmynt!")
             time.sleep(2)
             gold = gold +10
             inventory.append("10 guldmynt")
             print("I din väska har du nu", inventory)
             print(hero_name,"har nu total", gold,"guldmynt.")
             print(hero_name,"fortsätter längre ner i gatorna.")

    elif gata_val == "höger":
        if event == 1:
                print(hero_name,"smyger in i gatan men hittar inget.")
                run = False
        else:
             print(hero_name, "går till gatan åt höger och blir tagen och plundrad av ett troll!")
             run = False

    if run:
        choice = input("En magiker dyker upp, och vill sälja ett svärd. Vill du köpa den för 10 guldmynt? (ja/nej: ")
        if choice == "ja":
            
            gold = gold -10
            if "10 guldmynt" in inventory:
                inventory.remove("10 guldmynt")
            inventory.append("Svärd Av Kraft!")
            print("Tack för ditt köp ungeman!")
            time.sleep(1.2)
            print("I din väska har du nu:", inventory)
            print(hero_name, "har nu 0 guldmynt kvar!")
            time.sleep(1.5)
            print(f"{hero_name}s legendariska slag mot trollen börjar i Eternia.")
            time.sleep(1.2)
            print("Titta på mitt nyköpta vapen, ett svärd av kraft!") 
            time.sleep(2) 
        else:
            print(hero_name,"har fortdarande 10 guldmynt kvar!")
            time.sleep(2)
            print(hero_name, "ger sig mot trollen utan svärdet.")
            time.sleep(2)
            print(hero_name, "legendariska slag mot trollen börjar i Eternia.")
            time.sleep(1.5)

        choice = input("Kom igen då era nötskallar, ge mig allt ni har! Kommer trollen med allt de har? (ja/nej: ")

        if choice == "ja":
            print("trollen ger sig på He-man med vrål och springer efter honom!")
            time.sleep(1.5)
            print("He-man skriker och går in i trollens arme och börjar strida!")
            time.sleep(1.5)

        else:
            print("Trollen ignorerar honom och fortsätter att plundra från Eternia.")
            time.sleep(2)
            print("He-man blir besviken.")
            break
        hero_strength = int(input("Hur stark är He-man? (1-10): "))
        if "Svärd Av Kraft!" in inventory:
         print(hero_name,"gör -7 skada +-3 i bonus till trollen tackvare svärdet och dödar trollen!")
         time.sleep(2)
        else:
            print(hero_name,"slår sönder trollen med bara sina knytnävar och kämpar hårt emot dem!")
            time.sleep(2)

        print("Efter striden står",troll_name,"på bron!") 
        time.sleep(1.7)

        hero_health = 10
        trap_jaw_health = 15

        choice = input(f"Ska {hero_name} slåss mot {troll_name} eller fly från {troll_name}? (slåss/fly: ")

        if choice == "slåss":
            if "Svärd Av Kraft!" in inventory:
                print(hero_name, "drar hans mäktiga svärd och står i position.")
            else:
                print(hero_name,"höjer sin knytnäven och står i position.")
                time.sleep(2)

        while hero_health > 0 and trap_jaw_health > 0:
            print(hero_name, "har",hero_health, "hälsa.")
            time.sleep(2)
            print(troll_name, "har",trap_jaw_health, "hälsa.")
            time.sleep(2)

            action = input("Vill du börja attackera Trap Jaw eller fly? (attackera/fly: ")

            if action == "attackera":
                if "Svärd Av Kraft!" in inventory:
                    damage = random.randint(5, 8)
                    svard_attacker = [
                      f"{hero_name} slår Trap Jaw hårt på bröstet!",
                      f"{hero_name} slår med svärdet av kraft på Trap Jaws axel!",
                      f"{hero_name} träffa Trap Jaw på huvudet!",
                    ]
                    print(random.choice(svard_attacker), f"Gör {damage} skada!")   
                else:
                    damage = random.randint(2, 4)
                    knatnavs_attacker = [
                        f"{hero_name} slår en hård vänsterkrok in i Trap Jaws käft!",
                        f"{hero_name} boxar Trap Jaw hårt in i magen!",
                        f"{hero_name} sparkar Trap Jaw mellan benen och sedan en till i ansiktet!",
                    ]
                    print(random.choice(knatnavs_attacker), f"Gör {damage} skada!")

                trap_jaw_health = trap_jaw_health - damage

                if trap_jaw_health > 0:
                    troll_damage = random.randint(3, 5)
                
                if "Guldig sköld" in inventory:
                    troll_damage = troll_damage - 2
                    if troll_damage < 0:
                        troll_damage = 0
                    print(troll_name,"slår tillbaka mot",hero_name,"men",hero_name,"blockerad inkommande attacken med sin guldiga sköld! Skadan minskade med 2.")
                    time.sleep(2)
                else:
                    print(troll_name,"lyckades att träffa",hero_name,"hårt i magen!")
                    time.sleep(2)
                    hero_health = hero_health - troll_damage
                    print(troll_name,"gör",troll_damage,"skada på",hero_name + ".")
                    time.sleep(2)
            else:
                print(hero_name,"flyr från striden och anses som en förrädare.")
                run = False
                break

            if trap_jaw_health <= 0:
                print(troll_name,"stod ingen chans mot",hero_name,"!")
                time.sleep(2)
                print("Eternia är äntligen befriad av Trap Jaw och hans ondskefulla arme av troll!")
                time.sleep(2)
                run = False
                break

            elif hero_health <= 0:
                print(hero_name,"blev besegrad i striden...")
                run = False
                break
             
        else:
            print(hero_name, "flyr och medborgarna av Eternia ser honom som en förädare och ett skämt.")
            run = False
    else:
        print(hero_name, "bestämmer sig för att gå därifrån besviken.")
        run = False

print("Tack för att du spelar Eternia. Hejdå!")