nejakej_list = [2, 5, 8, 9, 5, 2, 3, 5]


 #nejakej_list.append(10) # prida hodnotu
 #nejakej_list.append([2, 5]) # prida celej list do listu
 #nejakej_list = nejakej_list + [2, 5] # prida 2 hodnoty z listu do listu (secte listy)


print(nejakej_list[2]) #vypise 8
print(nejakej_list[2:5]) # vytvori novej list s indexů <2, 5)
print(nejakej_list[2:3]) # vytvori novej list s jednim cislem => [8]

retezec_znaku = "Ahoj Karle, jak se mas?"

print(retezec_znaku[4])

print(retezec_znaku.split(" "))



print("\n" + 30*"*" + "\n")
zacatek = 0
konec = 0
pole_vysledku = []

while True:
    for i in range(zacatek, len(retezec_znaku)):
        if retezec_znaku[i] == " ":
            konec = i
            break

    if i >= len(retezec_znaku) - 1:
        pole_vysledku.append(retezec_znaku[zacatek:])
        break

    pole_vysledku.append(retezec_znaku[zacatek:konec])
    
    zacatek = konec + 1



print(pole_vysledku)




