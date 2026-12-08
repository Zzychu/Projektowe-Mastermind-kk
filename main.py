from ocena import ocena
from silnik import losowanie
import os

os.system("clear")
print("witamy w grze\nzgaduj poprawne haslo wpisujac kolejne kombinace\n! - dobra cyfra dobre miejsce\n. - dobra cyfra zle miejsce\n# - nie istnieje w hasle")
tabela_losowa = losowanie()
print(tabela_losowa)
tabela_wynikow = []
print("wylosowano tabele")
counter = 0
while True:
    if tabela_wynikow:
        print("WYNIKI Z POPRZEDNICH RUND: (! - dobre, . - gdzies jest, # - brak)")
        for i in range(len(tabela_wynikow)):
            print("RUNDA", i + 1)
            print(tabela_wynikow[i][1])
            print(tabela_wynikow[i][0])
    runda = []
    liczby = input("zgadnij wpisujac 4 cyfry po przecinkach: ").strip().split(",")
    try:
        porownanie = ocena(tabela_losowa, liczby)
    except ValueError:
        os.system("clear")
        print("ZLY ZAPIS LICZB W TABELI SPROBUJ PONOWNIE")
    else:
        #print("wybrane liczby:", liczby)

        if porownanie.count("!") == 4:
            os.system("clear")
            print("WYGRANA! ZGADYWANE HASLO:", tabela_losowa)
            break
        runda.append(liczby)
        runda.append(porownanie)
        tabela_wynikow.append(runda)
        counter += 1
        if counter == 10:
            print("PRZEGRANA :( ZGADYWANE HASLO:", tabela_losowa)
            break
        os.system("clear")
