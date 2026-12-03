moje_pole = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(moje_pole[0:3])

for i in range(len(moje_pole) - 1):
    print(moje_pole[i: 2 + i])




for i in range(0, len(moje_pole) - 1, 2):
    print(moje_pole[i: 2 + i])

for i in range((len(moje_pole)) // 2):
    print(moje_pole[2 * i: 2 + (2 * i)])


pole_souctu = []

for i in range(len(moje_pole) // 3):
    soucet = 0
    cisla = moje_pole[3*i: 3*i + 3]

    
    for cislo in cisla:
        soucet += cislo

    print(soucet)
    pole_souctu.append(soucet)

print(pole_souctu)


print(moje_pole[:5])
print(moje_pole[5:])
print(moje_pole[:])
print(moje_pole[:5:2])
print(moje_pole[:5:-2])

print(moje_pole[::-1]) # super vec xdddd - pozpátku cely list

soucet = 0
for i in range(len(moje_pole)):
    soucet += moje_pole[i]

print(soucet)

print(sum(moje_pole))