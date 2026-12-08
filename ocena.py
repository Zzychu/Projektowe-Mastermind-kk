#tabela = [ 1, 2, 3, 4]
#uzyt = [ 0, 1, 3, 4]



def ocena(tabela, uzyt):
    tabela_temp = tabela.copy()
    tabela_ocen = []
    for i in range(len(uzyt)):
        sprawdzana = int(uzyt[i])
        if sprawdzana == tabela_temp[i]:
            tabela_ocen.append("!")
            tabela_temp[i] = "`"
        elif sprawdzana in tabela_temp:
            tabela_ocen.append(".")
        else:
            tabela_ocen.append("#")
    return tabela_ocen


#print(tabela, uzyt, ocena(tabela, uzyt))