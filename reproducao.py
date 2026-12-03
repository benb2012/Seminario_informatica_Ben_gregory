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
reprodutor = instancia.media_player_new()
