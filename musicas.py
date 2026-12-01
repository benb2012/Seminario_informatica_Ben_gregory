# musicas.py




# TODO: Criar uma função para adicionar uma música à lista.

def addmusica_lista(lista, musica_camin):
    lista.append(musica_camin)


# TODO: Criar uma função para remover uma música da lista.

def remover_musica(lista, muID):
    del lista[muID]    
    
# TODO: Verificar qual música foi selecionada.

def musica_atual(lista, id_coorespondente):
    musica_url = lista[id_coorespondente]
    return musica_url



def mover_baixo(lista, id_atual):
    
    # ver se o user é dboa
    
    if lista == [] or id_atual >= len(lista) or id_atual < 0:
        return
    
    #implementation
    
    i_max = len(lista) - 1
    novo_id = id_atual+1
    
    if novo_id > i_max:
        novo_id = 0
    
    lista[id_atual], lista[novo_id] = lista[novo_id], lista[id_atual]
    
    



def mover_cima(lista, id_atual):
    
    # ver se o user é dboa
    
    if lista == [] or id_atual >= len(lista) or id_atual < 0:
        return
    
    #implementation
    
    i_max = len(lista) - 1
    novo_id = id_atual-1
    
    if novo_id < 0:
        novo_id = len(lista)-1
    
    lista[id_atual], lista[novo_id] = lista[novo_id], lista[id_atual]

