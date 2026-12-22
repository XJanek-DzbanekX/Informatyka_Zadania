
class Hp:
    
    
    def __init__(self, current:int, max_hp:int, change:int):
        self.current = current
        self.max_hp = max_hp
        self.change = change
    
    
    #sprawdzanie czy postać żyje
    def czy_niezyje(self)->bool:
        if self.current <= 0:
            return True
        return False

    
    
    #sprawdzanie czy postać nie ma zadużo życia
    def czy_zaduzo(self)->bool:
        if self.current > self.max_hp:
            return True
        return False

    
    
    #jakiekolwiek zmiany z hap są tu
    def zmiana_hp(self,change:int)->None:
        self.current
        self.current += change
        print(self.current)
        if Hp.czy_zaduzo():
            self.current = 100
        elif Hp.czy_niezyje():
            print("THE END")

    
    
    #robimy hb gracza
    def pasek_gracz(self)->str:
        full = "\u2588"
        empty = "\u2591"
        dlugosc = 20
        wypelnienie = (self.current / self.max_hp) * dlugosc
        bar = "\033[32m" + full * int(wypelnienie) + empty * (int(dlugosc - wypelnienie)) + " - " + str(self.current) + "\033[0m"
        return bar


    #robimy pasek przeciwnika
    def pasek_enemy(self)->str:
        full = "\u2588"
        empty = "\u2591"
        dlugosc = 20
        wypelnienie = (self.current / self.max_hp) * dlugosc
        bar = "\033[91m" + str(self.current) + " - " + empty * (int(dlugosc - wypelnienie)) + full * int(wypelnienie) + "\033[0m"
        return bar



Hp.pasek_enemy()