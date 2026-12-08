def addmusica_lista(lista, musica_camin):
    if musica_camin not in lista:
        lista.append(musica_camin)


def remover_musica(lista, indice):
    if 0 <= indice < len(lista):
        lista.pop(indice)


def musica_atual(lista, indice):
    if 0 <= indice < len(lista):
        return lista[indice]


def mover_cima(lista, indice):
    if indice <= 0 or indice >= len(lista):
        return

    lista[indice], lista[indice - 1] = lista[indice - 1], lista[indice]


def mover_baixo(lista, indice):
    if indice < 0 or indice >= len(lista) - 1:
        return

    lista[indice], lista[indice + 1] = lista[indice + 1], lista[indice]