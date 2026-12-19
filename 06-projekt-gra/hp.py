current = 100
max = 100


#sprawdzanie czy postać żyje
def czy_niezyje()->bool:
    if current <= 0:
        return True
    return False

#sprawdzanie czy postać nie ma zadużo życia
def czy_zaduzo()->bool:
    if current > max:
        return True
    return False

#jakiekolwiek zmiany z hap są tu
def zmiana_hp(change:int)->None:
    global current
    current += change
    print(current)
    if czy_zaduzo():
        current = 100
    elif czy_niezyje():
        print("THE END")

#robimy hb
def pasek()->str:
    full = "\u2588"
    empty = "\u2591"
    dlugosc = 20
    wypelnienie = (current / max) * dlugosc
    bar = "\033[32m" + full * int(wypelnienie) + empty * (int(dlugosc - wypelnienie)) + " - " + str(current) + "\033[0m"
    return bar




