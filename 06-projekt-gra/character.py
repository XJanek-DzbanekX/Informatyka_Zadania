#wczytujemy wygląd
def wczytywanie()->str:
    wyglad = input("wpisz swoją literę(jedną...), to będzie twoja postać(musi być inna niż 'i' oraz 'k') = ").strip()
    return wyglad
#sprawdzamy czy może być
def sprawdzanie_czy_mozna()->str:
    while True:
        kandydat = wczytywanie()
        if len(kandydat) != 1 or kandydat == "i" or kandydat == "k":
            print("coś poszło nie tak :/")
            continue
        return kandydat
print(sprawdzanie_czy_mozna())