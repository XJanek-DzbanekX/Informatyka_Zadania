
# walka 


# spotkałes goblina 
# twoja tura ataku 
# 1 --- kopniak obrotowy(80% hit rate, 31dmg)
# 2 --- mocny cios(100% hit rate, 19dmg)
# 3 --- nieokrzesany cios(x% hit rate, xdmg(im więcej % mniej dmg))


# udało się przygotuj sie na kontre

# 1 --- blok nogą(10dmg, 100% rate)
# 2 --- blok rękoma(90%dmg, 50% rate)
# 3 --- nieokrzesany(blok xdmg, x% rate(im wiecej dmg tym mniejszaszansa))


# human
# viking
# mag
# witch spell res 20%
# giant - physical res 20%

# class entity
#     hp
#     ag
#     odpornosc
#     strength
#     atacks
    
#     def is_res(atack)->bool
        
# class atack
#     dmg
#     hit rate
#     kind- fire




# a B CC
# 3 4 5-6






# def wczytywanie()->None:
#     print("Stoisz na rozdrożu i widzisz dwie drogi, jedną asfaltową dobrze zadbaną, drugą piachową rozwaloną. Którą wybierasz?")
#     inp = input("a - piachowa, b - asfaltowa").lower().strip()
    
#     if inp == "a":
#         print("Znowu widzisz dwie drogi, jedną asfaltową dobrze zadbaną, drugą piachową rozwaloną. Którą wybierasz")
#         inp = input("a - piachowa, b - asfaltowa").lower().strip()
        
#         if inp == "a":
#             print("dochodzisz do pięknego i wielkiego lasu,")  # goblin
#         elif inp == "b":
#             print("Brawo. doszedłeś do miasta z innej strony... gdzie chcesz iść")
#             inp = input("a - sklep z zaopatrzeniem bitewnym, b - sklep leczniczy, c - kowal")
#         else:
#             print("jak można być tak głupim żeby nie trafić w jedyne dwie podane litery...")    # trzeba wrócić do wyboru znowu

#     elif inp == "b":
#         print("Doszedłeś do miasta, bo gdzie indziej może prowadzić dobra droga... gdzie chcesz iść")
#         inp = input("a - sklep z zaopatrzeniem bitewnym, b - sklep leczniczy, c - kowal")       # brak pieniędzy i eq



class Lokalizacja:
    def __init__(self, opis:str, mozliwosci:list[str]):
        self.opis = opis
        self.mozliwosci = mozliwosci
        self.sasiednie = dict()



    def podlacz_sasiada(self, mozliwosc:str, sasiad: Lokalizacja)->None:
        self.sasiednie[mozliwosc] = sasiad





    def debug(self)->None:
        print(self.opis, self.mozliwosci, self.sasiednie)




    def jak_w_lokalizacji(self)->Lokalizacja:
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
                    print(self.mozliwosci[inp - 1])
                    print()
                    return self.sasiednie[self.mozliwosci[inp - 1]]
                else:
                    print("jak można być tak głupim żeby nie umieć wpisać jasno podanej cyfry...")
                    continue
            else:
                print("jak można być tak głupim żeby nie umieć wpisać jasno podanej cyfry...")
                continue


skrzyzowanie1 = Lokalizacja("Stoisz na rozdrożu i widzisz dwie drogi, jedną asfaltową dobrze zadbaną, drugą piachową rozwaloną. Którą wybierasz?",["piachowa", "asfaltowa"])


skrzyzowanie2 = Lokalizacja("Znowu widzisz dwie drogi... nic sie nie zmieniło..., jedną asfaltową dobrze zadbaną, drugą piachową rozwaloną. Którą wybierasz?", ["piachowa", "asfaltowa"])


przed_lasem = Lokalizacja("Dochodzisz do pięknego i wielkiego lasu",["zawróć i wyjdź z lasu", "wejdź do lasu"])


las = Lokalizacja("Szedłeś lasem przez 5 minut aż tu nagle zza krzaka wychodzi zielony i szkaradny goblin...", ["uciekam z lasu", "walczę"])

miasto = Lokalizacja("Doszedłeś do miasta, bo gdzie indziej może prowadzić dobra droga... gdzie chcesz iść", ["sklep z zaopatrzeniem bitewnym", "sklep leczniczy", "kowal"])


skrzyzowanie1.podlacz_sasiada("piachowa", skrzyzowanie2)
skrzyzowanie1.podlacz_sasiada("asfaltowa", miasto)

skrzyzowanie2.podlacz_sasiada("piachowa", przed_lasem)
skrzyzowanie2.podlacz_sasiada("asfaltowa", miasto)

przed_lasem.podlacz_sasiada("zawróć i wyjdź z lasu", skrzyzowanie2)
przed_lasem.podlacz_sasiada("wejdź do lasu", las)

las.podlacz_sasiada("uciekam z lasu", skrzyzowanie2)

miasto.podlacz_sasiada("sklep z zaopatrzeniem bitewnym", None)
miasto.podlacz_sasiada("sklep leczniczy", None)
miasto.podlacz_sasiada("kowal", None)

current_lokalizacja = skrzyzowanie1

while True:
    current_lokalizacja = current_lokalizacja.jak_w_lokalizacji()