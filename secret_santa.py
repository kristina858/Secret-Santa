import random

dalyviai=[]
poros = {}

def menu():
    print("SECRET SANTA MENU")
    print('1. Pridėti dalyvį')
    print("2. Pašalinti dalyvį")
    print('3. Sugeneruoti poras')
    print("4. Peržiūrėti dalyvius ")
    print('5. Peržiūrėti poras')
    print("0. Išeiti")

def prideti_dalyvius():
    name = input("Įvesk dalyvio vardą ").strip()
    if name == "":
        print("Vardas negali būti tusčias")
    elif name in dalyviai:
        print('Toks dalyvis jau yra')
    else:
        dalyviai.append(name)
        poros.clear()
        print(f"Dalyvis {name} pridėtas")

def pasalinti_dalyvius():
    name = input('Ivesk varda kuri nori pasalinti: ').strip()
    if name in dalyviai:
        dalyviai.remove(name)
        poros.clear()
        print(f"{name} yra pasalintas is saraso")
    else:
        print("tokio dalyvio nera")

def generuoti_poras():
    if len(dalyviai) < 2:
        print('Reikia bent 2 dalyviu')
        return
    
    maisyti = dalyviai[:]
    random.shuffle(maisyti)

    poros.clear()
    for i in range(len(maisyti)):
        dovanotojas = maisyti[i]
        gavejas = maisyti[(i + 1) % len(maisyti)]
        poros[dovanotojas] = gavejas

    print("Secret Santa poros sekmingai sugeneruotos")
    

def rodyti_dalyvius():
    if not dalyviai:
        print('dalyviu sarasas tuscias')
    else:
        print("Dalyviai: ")
        for i, name in enumerate(dalyviai, start=1):
            print(f'{i}. {name}')

def rodyti_poras():
    if not poros:
        print('poros dar nesugeneruotos')
    else:
        print('Secret Santa rezultatai')
        for dovanotojas, gavejas in poros.items():
            print(f"{dovanotojas} → {gavejas}")


while True:
    menu()
    choice = input("Pasirink veiksma: ").strip()

    if choice == "1":
        prideti_dalyvius()
    elif choice == "2":
        pasalinti_dalyvius()
    elif choice == "3":
        generuoti_poras()
    elif choice == "4":
        rodyti_dalyvius()
    elif choice == "5":
        rodyti_poras()
    
    elif choice == "0":
        print("Programa baigta")
        break
    else:
        print("Neteisingas pasirinkimas. Bandyk dar kartą.")
