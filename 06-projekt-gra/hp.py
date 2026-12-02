current = 100
change = 0
#sprawdzanie czy postać żyje
def czy_niezyje()->bool:
    if current <= 0:
        return True
    return False
#sprawdzanie czy postać nie ma zadużo życia
def czy_zaduzo()->bool:
    if current > 100:
        return True
    return False
#jakiekolwiek zmiany z hap są tu
def zmiana_hp()->None:
    current += change
    if czy_zaduzo():
        current = 100
    elif czy_niezyje():
        exit()