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

# Localizar o VLC
PASTA_VLC = PASTA_PROJETO / "VCL"

# Localizar os arquivos necessários
CAMINHO_DLL = PASTA_VLC / "libvlc.dll"
PASTA_PLUGINS = PASTA_VLC / "plugins"

# Verificar se os arquivos existem
if not CAMINHO_DLL.is_file():
    raise FileNotFoundError(f"DLL não encontrada: {CAMINHO_DLL}")

if not PASTA_PLUGINS.is_dir():
    raise FileNotFoundError(f"Plugins não encontrados: {PASTA_PLUGINS}")

# Permitir que o Python encontre as DLLs
dll_diretorio = os.add_dll_directory(str(PASTA_VLC))

# Informar ao python-vlc onde estão os arquivos
os.environ["PYTHON_VLC_LIB_PATH"] = str(CAMINHO_DLL)
os.environ["PYTHON_VLC_MODULE_PATH"] = str(PASTA_PLUGINS)
os.environ["VLC_PLUGIN_PATH"] = str(PASTA_PLUGINS)

# Importar o VLC
import vlc

instancia = vlc.Instance()
player = instancia.media_player_new()



# TODO: Criar uma função para reproduzir a música selecionada.


# midia = instancia.media_new(caminho)
# player.set_media(midia)


def reproduzir(lista, indice):
    if not lista or indice < 0 or indice >= len(lista):
        return

    midia = instancia.media_new(lista[indice])
    player.set_media(midia)
    player.play()


def pausar_reproduzir():
    player.pause()


def parar():
    player.stop()


def proxima_musica(lista, indice):
    if not lista:
        return indice

    indice = (indice + 1) % len(lista)
    reproduzir(lista, indice)

    return indice