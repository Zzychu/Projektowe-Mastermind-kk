from ocena import ocena
#from silnik import losowanie

print("witamy w grze")
#tabela_losowa = losowanie()
tabela_losowa = [1,2,3,4]
print("wylosowano tabele")
while True:
    liczby = input("zgadnij wpisujac 4 cyfry po przecinkach: ").strip().split(",")
    print("wybrane liczby:", liczby)
    porownanie = ocena(tabela_losowa, liczby)