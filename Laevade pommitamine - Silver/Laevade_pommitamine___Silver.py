#coding: cp1257
#Laevade poimmitamine

import random
# Mänguvälja loomine
väli = []
for i in range(5):
    rida = []
    for j in range(5):
        rida.append (".")
    väli.append(rida)

# Laevade paigutamine mis on juhuslik
laevad = []

while len(laevad) < 3:
    x = random.randint(0, 4)
    y = random.randint(0, 4)

    if [x, y] not in laevad:
        laevad.append([x, y])

# Mängu seis
lasud = 10
tabamused = 0

print("LAEVADE POMMITAMINE")
print("Leia 3 laeva 10 lasuga!")
print()

# Mänguvälja kuvamine
print("  1  2  3  4  5")

for i in range(5):
    print(i + 1, end="  ")
    for ruut in väli[i]:
        print(ruut, end="  ")
    print()

# Mängu põhitsükkel
while lasud > 0 and tabamused < 3:
    print()
    print("Laske alles:", lasud)
    print("Tabatud laevu:", tabamused, "/ 3")

    x = input("Sisesta rida (1-5): ")
    y = input("Sisesta veerg (1-5): ")

    # Sisendi kontroll
    if x not in ["1", "2", "3", "4", "5"] or y not in ["1", "2", "3", "4", "5"]:
        print("Vale sisestus! Proovi uuesti.")
        continue
    
    x = int(x) - 1
    y = int(y) - 1
    # Korduva lasu kontroll
    if väli[x][y] != ".":
        print("Sellesse ruutu oled juba lasknud!")
        continue
    lasud -= 1

    # Tabamuse kontroll
    if [x, y] in laevad:
        väli[x][y] = "X"
        tabamused += 1
        print("Pihtas!")
    else:
        väli[x][y] = "0"
        print("Mööda!")

    #Uuendatud mänguvälja kuvamine
    print("  1  2  3  4  5")

    for i in range(5):
        print(i + 1, end="  ")
    print()

#Lõpptulemus
print()

if tabamused == 3:
    print("Võitsid!")
else:
    print("Kaotasid!")

print("Tabatud laevu:", tabamused, "/ 3")
print("Kasutatud laske:", 10 - lasud)

# Tabamata laevade avaldamine
for x, y in laevad:
    if väli[x][y] == ".":
        väli[x][y] = "L"

print()
print("Lõplik mänguväli")
print("  1  2  3  4  5")

for i in range(5):
    print(i + 1, end="  ")
    for ruut in väli[i]:
        print(ruut, end="  ")
    print()

print()
print("X - tabatud laev")
print("0 - Möödalask")
print("L - Tabamata laev")
print(". - Laskmata ruut")
