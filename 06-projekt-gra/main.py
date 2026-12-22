from world import Lokalizacja
from world import *
from hp import *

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





gracz = Postac(100, 100)
current_lokalizacja = skrzyzowanie1

while not gracz.czy_niezyje():
    current_lokalizacja = current_lokalizacja.jak_w_lokalizacji(gracz)
    print("gej")


    