# persistencia.py

# TODO: Importar a biblioteca JSON.


# TODO: Criar uma função para salvar a lista de músicas.
# TODO: Abrir o arquivo JSON para escrita.
# TODO: Armazenar os caminhos das músicas.


# TODO: Criar uma função para carregar a lista de músicas.
# TODO: Verificar se o arquivo JSON existe.
# TODO: Ler os dados salvos.
# TODO: Retornar a lista carregada.


import json

    
    
def salvar_musicas(lista):
    with open("playlist.json", "w", encoding="utf-8") as arquivo:
           json.dump(lista, arquivo, indent=4)
           
def carregar_musicas(lista):

    try:
        with open("playlist.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return [] 
