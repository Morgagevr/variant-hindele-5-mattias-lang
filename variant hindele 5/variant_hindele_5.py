print("*** Arvude mäng ***")
print()
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
while True: # Lisasin kooloni :
    try:
        a = abs(int(input("Sisesta täisarv => "))) # Eemaldasin üleliigse sulu
        break
    except ValueError:
        print("See ei ole täisarv")
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
if a == 0:
    print("Nulliga pole mõtet midagi teha")
else:
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Määrame, mitu paaris- ja mitu paaritut numbrit arvus on.")
    print()
    c = b = a # Muutsin == märgid üheks = märgiks 
    paaris = 0 # Muutsin == märgi üheks = märgiks
    paaritu = 0 # Muutsin == märgi üheks = märgiks
    while b > 0: # Asendasin semikooloni ; kooloniga :
        if b % 2 == 0: # Muutsin = märgi kaheks == märgiks
            paaris += 1 # Parandasin =+ õigeks liitmiseks +=
        else:
            paaritu += 1 # Parandasin =+ õigeks liitmiseks +=
        b = b // 10 # Parandasin identatsiooni  
    
    print("Paaris:", paaris) # Lisasin puuduva koma teksti ja muutuja vahele
    print("Paaritu:", paaritu) # Lisasin puuduva koma teksti ja muutuja vahele
    print()
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("*Pöörame* sisestatud arvu ümber")
    print()
    b = 0
    while a > 0: # Lisasin puuduva kooloni :
        number = a % 10
        a = a // 10 
        b = b * 10
        b += number # Parandasin identatsiooni ja muutsin =+ õigeks liitmiseks +=
    print("*Pööratud* arv", b)
    print()
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Kontrollime Syracuse’i hüpoteesi") # Eemaldasin üleliigse sulu 
    print()
    if c % 2 == 0: # Muutsin = märgi kaheks == märgiks 
        print("c - Paaris arv. Jagame 2-ga.") # Asendasin 'с' 'c'-ga
    else:
        print("c - Paaritu arv. Korrutame 3-ga, liidame 1 ja jagame 2-ga.") # Asendasin 'с'  'c'-ga
    while c != 1:
        if c % 2 == 0: 
            c = c // 2  #Lisasin veel ühe sidekriipsu / juurde
        else:
            c = (3 * c + 1) // 2  #Muutsin == märgi = märgiks ja lisasin 3*c vahele tühikud
        print(c, end=" ") #lisasin veel ühe "
    print()
    print("Teoreem on tõestatud'') 
