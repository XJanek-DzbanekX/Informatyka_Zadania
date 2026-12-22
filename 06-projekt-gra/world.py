from hp import *
from time import sleep

class Place:
# tworzy wszystkie parametry danej lokalizacji    
    def __init__(self, description:str, options:list[str]):
        self.discription = description
        self.options = options
        self.neighboring = dict()


# łączy nową lokalizacje jako sąsiada
    def conect_neighbor(self, options:str, neighbor: Place)->None:
        self.neighboring[options] = neighbor




# wypisuje zmienne co pozwala testować błędy
    def debug(self)->None:
        print(self.discription, self.options, self.neighboring)



# wszystkie działania które się dzieją w danej lokalizacji
    def while_in_place(self, gracz:Character)->Place:
        print(self.discription)
        options_string = ""
        for i in range(len(self.options)):
            options_string += str(i + 1)
            options_string += " - "
            options_string += self.options[i] + ", "
        
        while True:
            inp = input(options_string).strip()
            if inp.isdigit():
                inp = int(inp)
                if 0 < inp <= len(self.options):
                    print(self.options[inp - 1], "\n")
                    return self.neighboring[self.options[inp - 1]]
                else:
                    print("jak można być tak głupim żeby nie umieć wpisać jasno podanej cyfry...")
                    continue
            else:
                print("jak można być tak głupim żeby nie umieć wpisać jasno podanej cyfry...")
                continue



# podklasa tylko dla wlaki
class Arena(Place):

    def __init__(self, description:str, options:list)->None:
        super().__init__(description, options)


# wszystko odnośnie walki
    def while_in_place(self, player:Character)->Place:
        goblins_hp = 75
        while goblins_hp > 0:
            print(player.player_bar(), "               ", player.enemy_bar())
            print("wybierz cios, który powali goblina. Gobliny są zwinne ale mało odporne na obrażenia... planuj mądrze")
            inp = int(input("1 - podbródkowy   ").strip())
            print()
            if inp == 1:
                goblins_hp -= 25
            print("goblin zadał ci cios podbródkowy - straciłes 25hp", "\n")
            sleep(1)
            Character.changing_hp(-25)
        print("ZABIŁES GO - WYGRALES")
        
        
        
        
        
        
        
        return None






# tworzenie nowych lokalizacji
skrzyzowanie1 = Place("Stoisz na rozdrożu i widzisz dwie drogi, jedną asfaltową dobrze zadbaną, drugą piachową rozwaloną. Którą wybierasz?",["piachowa", "asfaltowa"])


skrzyzowanie2 = Place("Znowu widzisz dwie drogi... nic sie nie zmieniło..., jedną asfaltową dobrze zadbaną, drugą piachową rozwaloną. Którą wybierasz?", ["piachowa", "asfaltowa"])


przed_lasem = Place("Dochodzisz do pięknego i wielkiego lasu",["zawróć i wyjdź z lasu", "wejdź do lasu"])


las = Place("Szedłeś lasem przez 5 minut aż tu nagle zza krzaka wychodzi zielony i szkaradny goblin...", ["uciekam z lasu", "walczę"])


miasto = Place("Doszedłeś do miasta, bo gdzie indziej może prowadzić dobra droga... gdzie chcesz iść", ["sklep z zaopatrzeniem bitewnym", "sklep leczniczy", "kowal"])


arena_lesna = Arena("Stoisz na przeciwko tej szkaradnej istoty... to może być twoja ostatnia przygoda więc postaraj się...", [])

#łączenie lokalizacji z ich sąsiadami
skrzyzowanie1.conect_neighbor("piachowa", skrzyzowanie2)
skrzyzowanie1.conect_neighbor("asfaltowa", miasto)

skrzyzowanie2.conect_neighbor("piachowa", przed_lasem)
skrzyzowanie2.conect_neighbor("asfaltowa", miasto)

przed_lasem.conect_neighbor("zawróć i wyjdź z lasu", skrzyzowanie2)
przed_lasem.conect_neighbor("wejdź do lasu", las)

las.conect_neighbor("uciekam z lasu", skrzyzowanie2)
las.conect_neighbor("walczę", arena_lesna)

miasto.conect_neighbor("sklep z zaopatrzeniem bitewnym", None)
miasto.conect_neighbor("sklep leczniczy", None)
miasto.conect_neighbor("kowal", None)

arena_lesna.conect_neighbor("Win", las)
