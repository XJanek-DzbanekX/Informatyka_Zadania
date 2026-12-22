from hp import *
from time import sleep

class Lokalizacja:
# tworzy wszystkie parametry danej lokalizacji    
    def __init__(self, opis:str, mozliwosci:list[str]):
        self.opis = opis
        self.mozliwosci = mozliwosci
        self.sasiednie = dict()


# łączy nową lokalizacje jako sąsiada
    def podlacz_sasiada(self, mozliwosc:str, sasiad: Lokalizacja)->None:
        self.sasiednie[mozliwosc] = sasiad




# wypisuje zmienne co pozwala testować błędy
    def debug(self)->None:
        print(self.opis, self.mozliwosci, self.sasiednie)



# wszystkie działania które się dzieją w danej lokalizacji
    def jak_w_lokalizacji(self, gracz:Postac)->Lokalizacja:
        print(self.opis)
        opcje = ""
        for i in range(len(self.mozliwosci)):
            opcje += str(i + 1)
            opcje += " - "
            opcje += self.mozliwosci[i] + ", "
        
        while True:
            inp = input(opcje).strip()
            if inp.isdigit():
                inp = int(inp)
                if 0 < inp <= len(self.mozliwosci):
                    print(self.mozliwosci[inp - 1], "\n")
                    return self.sasiednie[self.mozliwosci[inp - 1]]
                else:
                    print("jak można być tak głupim żeby nie umieć wpisać jasno podanej cyfry...")
                    continue
            else:
                print("jak można być tak głupim żeby nie umieć wpisać jasno podanej cyfry...")
                continue



# podklasa tylko dla wlaki
class Arena(Lokalizacja):

    def __init__(self, opis:str, mozliwosci:list)->None:
        super().__init__(opis, mozliwosci)


# wszystko odnośnie walki
    def jak_w_lokalizacji(self, gracz:Postac)->Lokalizacja:
        goblins_hp = 75
        while goblins_hp > 0:
            print(gracz.pasek_gracz(), "               ", gracz.pasek_enemy())
            print("wybierz cios, który powali goblina. Gobliny są zwinne ale mało odporne na obrażenia... planuj mądrze")
            inp = int(input("1 - podbródkowy   ").strip())
            print()
            if inp == 1:
                goblins_hp -= 25
            print("goblin zadał ci cios podbródkowy - straciłes 25hp", "\n")
            sleep(1)
            Postac.zmiana_hp(-25)
        print("ZABIŁES GO - WYGRALES")
        
        
        
        
        
        
        
        return None






# tworzenie nowych lokalizacji
skrzyzowanie1 = Lokalizacja("Stoisz na rozdrożu i widzisz dwie drogi, jedną asfaltową dobrze zadbaną, drugą piachową rozwaloną. Którą wybierasz?",["piachowa", "asfaltowa"])


skrzyzowanie2 = Lokalizacja("Znowu widzisz dwie drogi... nic sie nie zmieniło..., jedną asfaltową dobrze zadbaną, drugą piachową rozwaloną. Którą wybierasz?", ["piachowa", "asfaltowa"])


przed_lasem = Lokalizacja("Dochodzisz do pięknego i wielkiego lasu",["zawróć i wyjdź z lasu", "wejdź do lasu"])


las = Lokalizacja("Szedłeś lasem przez 5 minut aż tu nagle zza krzaka wychodzi zielony i szkaradny goblin...", ["uciekam z lasu", "walczę"])


miasto = Lokalizacja("Doszedłeś do miasta, bo gdzie indziej może prowadzić dobra droga... gdzie chcesz iść", ["sklep z zaopatrzeniem bitewnym", "sklep leczniczy", "kowal"])


arena_lesna = Arena("Stoisz na przeciwko tej szkaradnej istoty... to może być twoja ostatnia przygoda więc postaraj się...", [])

#łączenie lokalizacji z ich sąsiadami
skrzyzowanie1.podlacz_sasiada("piachowa", skrzyzowanie2)
skrzyzowanie1.podlacz_sasiada("asfaltowa", miasto)

skrzyzowanie2.podlacz_sasiada("piachowa", przed_lasem)
skrzyzowanie2.podlacz_sasiada("asfaltowa", miasto)

przed_lasem.podlacz_sasiada("zawróć i wyjdź z lasu", skrzyzowanie2)
przed_lasem.podlacz_sasiada("wejdź do lasu", las)

las.podlacz_sasiada("uciekam z lasu", skrzyzowanie2)
las.podlacz_sasiada("walczę", arena_lesna)

miasto.podlacz_sasiada("sklep z zaopatrzeniem bitewnym", None)
miasto.podlacz_sasiada("sklep leczniczy", None)
miasto.podlacz_sasiada("kowal", None)

arena_lesna.podlacz_sasiada("Win", las)
