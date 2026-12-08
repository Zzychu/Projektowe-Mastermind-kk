from ocena import ocena
from silnik import losowanie
import os

os.system("clear")
print("witamy w grze\nzgaduj poprawne haslo wpisujac kolejne kombinace\n! - dobra cyfra dobre miejsce\n. - dobra cyfra zle miejsce\n* - nie istnieje w hasle")
tabela_losowa = losowanie()
print(tabela_losowa)
print("wylosowano tabele")
while True:
    liczby = input("zgadnij wpisujac 4 cyfry po przecinkach: ").strip().split(",")
    print("wybrane liczby:", liczby)
    porownanie = ocena(tabela_losowa, liczby)
    print(porownanie)
    print(tabela_losowa)
