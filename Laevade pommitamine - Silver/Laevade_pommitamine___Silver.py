#coding: cp1257
#Laevade poimmitamine

import random #impordib juhuslikud arvud
# Mänguvälja loomine
väli = []   #Loob tühja listi mänguväljaku jaoks
for i in range(5):  #Välimine tükkel mis loob viis rida 
    rida = []  #Loob iga korduse alguses uue tühja rea
    for j in range(5): #Sisemine tsükkel mis kordub iga rea sees viis korda
        rida.append (".")  #Lisab rea listi ühe tulistamata ruudu
    väli.append(rida) #Lisab valmis rea mänguvälja listi

# Laevade paigutamine mis on juhuslik
laevad = [] #Loob tühja listi laevade kordinaatide salvestamiseks

while len(laevad) < 3: #kordab tsüklit, kuni listis on kolm laeva 
    x = random.randint(0, 4) #Genereerib juhusliku rea indeksi
    y = random.randint(0, 4) #Genereerib juhusliku veeru indeksi

    if [x, y] not in laevad: #Kontrollib kas selles asukohas puudub laev
        laevad.append([x, y]) # Salvestab vaba asukoha kordinaadid laevade listi

# Mängu seis
lasud = 10 #Määrab 10 lasku
tabamused = 0 #Määrab mängu alguses tabamuste arvu

print("LAEVADE POMMITAMINE") #Kuvab pealkirja
print("Leia 3 laeva 10 lasuga!") #Kuvab eesmärgi
print() #jätab väljundisse tühja rea

# Mänguvälja kuvamine
print("  1  2  3  4  5") #kuvab  veergude numbrid koos vajalike tühikutega 

for i in range(5): #läbib mänguvälja viis rida indeksiga 0-4
    print(i + 1, end="  ") #Kuvab reanumbri 1-5 ja lisab reavahetuse asemel kaks tühikut
    for ruut in väli[i]: #läbib kõik valitud rea elemendid
        print(ruut, end="  ") #kuvab ruudu väärtuse ja lisab kaks tühikut
    print() #liigub pärast terve rea kuvamist järgmisele reale

# Mängu põhitsükkel
while lasud > 0 and tabamused < 3: #Kordab mängu kuni laskusid jätkub ja kõik laevad pole tabatud
    print() #jätab tühja rea
    print("Laske alles:", lasud) #kuvab alles jaanud laskude arvu
    print("Tabatud laevu:", tabamused, "/ 3") #kuvab tabatud laevade arvu

    x = input("Sisesta rida (1-5): ") #Küsib rea numbrit ja salvestab selle tekstina
    y = input("Sisesta veerg (1-5): ") #Küsib veeru numbrit ja salvestab selle tekstina

    # Sisendi kontroll
    if x not in ["1", "2", "3", "4", "5"] or y not in ["1", "2", "3", "4", "5"]: #Kontrollib kas vahemalt uks sisestatud väärtus on vale 
        print("Vale sisestus! Proovi uuesti.") #teavitab valest sisestusest
        continue #Jätab ülejäänud tsükli vahele ja alustab uut kordust
    
    x = int(x) - 1 #teisendab rea numbri täisarvuks ja listi indeksiks
    y = int(y) - 1 #teisendab veeru numbri täisarvuks ja listi indeksiks
    
    # Korduva lasu kontroll
    if väli[x][y] != ".": #Konrollib kas valitud ruudu väärtus erineb punktist
        print("Sellesse ruutu oled juba lasknud!") #Teavitab mängijat korduvast lasust
        continue #alustab uut kordust ilma lasku kulutamata
    lasud -= 1 #Vähendab korrektse lasukorral allesjäänud laskude arvu ühe võrra

    # Tabamuse kontroll
    if [x, y] in laevad: #kontrollib kas valitud kordinaadid asuvad laevade listis
        väli[x][y] = "X" #Asendab valitud ruudu väärtuse X-ga
        tabamused += 1 #Suurendab tabamuste arvu ühe võrra
        print("Pihtas!") #Teavitab mängijat tabamusest
    else:  #Käivitub juhul, kui valitud asukohas pole laeva
        väli[x][y] = "0" #Asendab valitud ruudu väärtuse 0-ga
        print("Mööda!") #Teavitab möödalasust

    #Uuendatud mänguvälja kuvamine
    print("  1  2  3  4  5")  #Kuvab uuesti veergude numbrid
     
    for i in range(5): #Läbib kõik viis mänguvalja rida 
        print(i + 1, end="  ") #Kuvab rea numbrid ja jätab kaks tühikut
        for ruut in väli[i]: #Läbib valitud rea kõik ruudud
            print(ruut, end="  ") #kuvab ruudu praeguse väärtuse koos kahe tühikuga
        print() #liigub järgmisele reale
         
#Lõpptulemus
print() #Jätab tühja rea

if tabamused == 3: #Kontrollib, kas mängija tabas kõik laevad
    print("Võitsid!") #Kuvab võiduteate
else: #Käivitub juhul kui kõik kolm laeva jäid tabamata
    print("Kaotasid!") #Kuvab kaotus teate

print("Tabatud laevu:", tabamused, "/ 3") #Kuvab lõpliku tabamuste arvu
print("Kasutatud laske:", 10 - lasud) #Lahutab kümnest, et leida kasutatud laskude arv

# Tabamata laevade avaldamine
for x, y in laevad:  #Läbib kõik laevade koordinaadipaarid ja omistab need muutujatele x ja y
    if väli[x][y] == ".": #Kontrollib kas laeva asukohas on endiselt punkt 
        väli[x][y] = "L" #Asendab tabamata laeva asukohas punkti L tähega 

print() #Tühi rida 
print("Lõplik mänguväli") #Kuvab lõpliku manguvälja pealkirja
print("  1  2  3  4  5") #Kuvab veergude numbrid 

for i in range(5): #Läbib kõik viis mänguvälja rida
    print(i + 1, end="  ") #Kuvab reanumbri ja lisab kaks tühikut 
    for ruut in väli[i]: #Läbib kõik valitud rea ruudud
        print(ruut, end="  ") #Kuvab ruudu lõpliku väärtuse 
    print() #Liigub järmisele reale 
     
print() #Tühi rida
print("X - tabatud laev ")
print("0 - Möödalask")
print("L - Tabamata laev")
print(". - Laskmata ruut")
