# reproducao.py

# TODO: Importar a biblioteca de reprodução de mídia.


# TODO: Inicializar o reprodutor.


# TODO: Criar uma função para reproduzir a música selecionada.


# TODO: Criar uma função para pausar ou continuar a música.


# TODO: Criar uma função para parar a reprodução.


# TODO: Criar uma função para avançar para a próxima música.
# TODO: Respeitar o limite da lista e retornar ao início quando necessário.


import os
from pathlib import Path

# Localizar a pasta do projeto
PASTA_PROJETO = Path(__file__).resolve().parent

# Localizar o VLC dentro do projeto
PASTA_VLC = PASTA_PROJETO / "VLC"

# Permitir que o Python encontre as DLLs
dll_diretorio = os.add_dll_directory(str(PASTA_VLC))

# Informar onde estão os plugins
os.environ["VLC_PLUGIN_PATH"] = str(PASTA_VLC / "plugins")

# Importar e inicializar o VLC
import vlc

instancia = vlc.Instance()
player = instancia.media_player_new()



# TODO: Criar uma função para reproduzir a música selecionada.


# midia = instancia.media_new(caminho)
# player.set_media(midia)


def reproduzir(lista, indice):
    midia = instancia.media_new(lista[indice])
    player.set_media(midia)
    player.play()

def pausar_reproduzir():
    if player.is_playing():
        player.pause()
    else:
        player.play()

def parar():
    player.stop()

def proxima_musica(lista, indice):
    if indice+1 < len(lista):
        indice += 1
        if indice >= len(lista):
            indice = 0
        reproduzir(lista, indice)
        return indice
    else:
        indice = 0
        reproduzir(lista, indice)
        return indice


lista = ["C:/Users/aluno/Downloads/zapper/O Infinito (Satoru Gojo) _ Daarui.mp4"]

reproduzir(lista, 0)