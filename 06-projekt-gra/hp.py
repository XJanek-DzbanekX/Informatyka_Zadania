
class Character:
    
    
    def __init__(self, max_hp:int):
        self.current = max_hp
        self.max_hp = max_hp
        self.color = "\033[32m" # zielony
    
    
    #sprawdzanie czy postać żyje
    def dead(self)->bool:
        if self.current <= 0:
            return True
        return False

    
    
    #sprawdzanie czy postać nie ma zadużo życia
    def to_much(self)->bool:
        if self.current > self.max_hp:
            return True
        return False

    
    
    #jakiekolwiek zmiany z hap są tu
    def changing_hp(self,change:int)->None:
        self.current
        self.current += change
        print(self.current)
        if self.to_much():
            self.current = 100
        elif self.dead():
            print("THE END")

    
    
    #robimy hb gracza
    def player_bar(self)->str:
        full = "\u2588"
        empty = "\u2591"
        length = 20
        fill = (self.current / self.max_hp) * length
        bar = self.color + full * int(fill) + empty * (int(length - fill)) + " - " + str(self.current) + "\033[0m"
        return bar


    #robimy pasek przeciwnika
    def enemy_bar(self)->str:
        full = "\u2588"
        empty = "\u2591"
        length = 20
        fill = (self.current / self.max_hp) * length
        bar = "\033[91m" + str(self.current) + " - " + empty * (int(length - fill)) + full * int(fill) + "\033[0m"
        return bar



