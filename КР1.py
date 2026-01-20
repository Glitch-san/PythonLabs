import random
print("ЧЕГО СКАЗАТЬ-ТО ХОТЕЛ, МИЛОК?!")
N = 1
while True:
    stroka = input('> ')
    if stroka != stroka.upper():
        print("АСЬ?! ГОВОРИ ГРОМЧЕ, ВНУЧЕК!")
        N = 1
        continue
    elif stroka == "ПОКА!":
        if N < 3:
            N += 1
        else:
            print("ДО СВИДАНИЯ, МИЛЫЙ!")
            break
    else:
        N = 1
    year = random.randint(1930, 1950)
    print(f"НЕТ, НИ РАЗУ С {year} ГОДА!")
