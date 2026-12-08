import customtkinter as ctk
from tkinter import filedialog
import os
from mutagen import File

# O Pygame será opcional.
# Assim, o programa não fecha se ele não estiver instalado.
try:
    import pygame
    pygame.mixer.init()
    AUDIO_DISPONIVEL = True
except Exception:
    pygame = None
    AUDIO_DISPONIVEL = False

ctk.set_appearance_mode("dark")

class Aplicativo(ctk.CTk):

    def __init__(self):
        super().__init__()

        # CONFIGURAÇÕES DA JANELA
        self.title("ZAPPER - Music Player")
        self.geometry("1000x700")
        self.minsize(800, 550)

        # VARIÁVEIS DO PROGRAMA
        self.musicas = []
        self.indice_atual = -1
        self.pausada = False
        self.audio_disponivel = AUDIO_DISPONIVEL

        # --------------------------------------------------
        # FRAME PRINCIPAL

        self.frame_principal = ctk.CTkFrame(self)
        self.frame_principal.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        # --------------------------------------------------
        # PAINEL ESQUERDO - FILA DE MÚSICAS

        self.frame_lateral = ctk.CTkFrame(
            self.frame_principal,
            fg_color="#1E1B26"
        )

        self.frame_lateral.pack(
            side="left",
            expand=True,
            fill="both",
            padx=10,
            pady=10
        )

        self.logo = ctk.CTkLabel(
            self.frame_lateral,
            text="ZAPPER",
            font=("Arial", 30, "bold"),
            text_color="#8B5CF6"
        )
        self.logo.pack(pady=(20, 5))

        self.titulo_fila = ctk.CTkLabel(
            self.frame_lateral,
            text="FILA DE REPRODUÇÃO",
            font=("Arial", 16, "bold"),
            text_color="#FFFFFF"
        )
        self.titulo_fila.pack(pady=10)

        # Pesquisa
        self.pesquisa = ctk.CTkEntry(
            self.frame_lateral,
            placeholder_text="Pesquisar músicas...",
            height=35
        )
        self.pesquisa.pack(
            fill="x",
            padx=15,
            pady=5
        )

        self.pesquisa.bind(
            "<KeyRelease>",
            self.pesquisar_musicas
        )

        # Botão para adicionar músicas
        self.botao_adicionar = ctk.CTkButton(
            self.frame_lateral,
            text="+ Adicionar músicas",
            height=35,
            fg_color="#8B5CF6",
            hover_color="#7C3AED",
            command=self.adicionar_musicas
        )
        self.botao_adicionar.pack(
            fill="x",
            padx=15,
            pady=10
        )

        # Área com rolagem para a lista
        self.lista_musicas = ctk.CTkScrollableFrame(
            self.frame_lateral,
            fg_color="#17151D"
        )
        self.lista_musicas.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        # Controles da fila
        self.frame_fila_controles = ctk.CTkFrame(
            self.frame_lateral,
            fg_color="transparent"
        )
        self.frame_fila_controles.pack(pady=10)

        self.botao_subir = ctk.CTkButton(
            self.frame_fila_controles,
            text="↑ Subir",
            width=100,
            command=self.mover_para_cima
        )
        self.botao_subir.pack(side="left", padx=5)

        self.botao_descer = ctk.CTkButton(
            self.frame_fila_controles,
            text="↓ Descer",
            width=100,
            command=self.mover_para_baixo
        )
        self.botao_descer.pack(side="left", padx=5)

        self.botao_remover = ctk.CTkButton(
            self.frame_lateral,
            text="Remover música selecionada",
            fg_color="#702F3B",
            hover_color="#963B4D",
            command=self.remover_musica
        )
        self.botao_remover.pack(
            fill="x",
            padx=15,
            pady=(0, 15)
        )

        # --------------------------------------------------
        # PAINEL DIREITO - REPRODUTOR

        self.frame_central = ctk.CTkFrame(
            self.frame_principal,
            width=330,
            height=640,
            fg_color="#201B2B"
        )

        self.frame_central.pack(
            side="right",
            expand=False,
            fill="none",
            padx=10,
            pady=10
        )

        self.frame_central.pack_propagate(False)

        # Cabeçalho do player
        self.frame_cabeçalho = ctk.CTkFrame(
            self.frame_central,
            fg_color="transparent"
        )
        self.frame_cabeçalho.pack(
            fill="x",
            pady=20
        )

        self.titulo_player = ctk.CTkLabel(
            self.frame_cabeçalho,
            text="REPRODUZINDO AGORA",
            font=("Arial", 16, "bold"),
            text_color="#8B5CF6"
        )
        self.titulo_player.pack()

        # Capa da música
        self.frame_capa = ctk.CTkFrame(
            self.frame_central,
            width=180,
            height=180,
            fg_color="#302442",
            corner_radius=15
        )
        self.frame_capa.pack(pady=20)
        self.frame_capa.pack_propagate(False)

        self.simbolo_capa = ctk.CTkLabel(
            self.frame_capa,
            text="♫",
            font=("Arial", 100),
            text_color="#A78BFA"
        )
        self.simbolo_capa.pack(expand=True)

        # Nome da música
        self.nome_musica = ctk.CTkLabel(
            self.frame_central,
            text="Nenhuma música selecionada",
            font=("Arial", 17, "bold"),
            text_color="#FFFFFF",
            wraplength=280
        )
        self.nome_musica.pack(pady=(10, 5))

        # Artista
        self.nome_artista = ctk.CTkLabel(
            self.frame_central,
            text="Arquivo local",
            font=("Arial", 13),
            text_color="#A1A1AA"
        )
        self.nome_artista.pack(pady=5)

        # Barra de progresso
        self.barra_progresso = ctk.CTkProgressBar(
            self.frame_central,
            width=250,
            height=8,
            progress_color="#8B5CF6",
            fg_color="#393441"
        )
        self.barra_progresso.pack(pady=(30, 5))
        self.barra_progresso.set(0)

        self.tempo_atual = ctk.CTkLabel(
            self.frame_central,
            text="--:--",
            text_color="#A1A1AA"
        )
        self.tempo_atual.pack(pady=5)

        self.atualizando_barra = False

        # --------------------------------------------------
        # BOTÕES DE REPRODUÇÃO

        self.frame_controles = ctk.CTkFrame(
            self.frame_central,
            fg_color="transparent"
        )
        self.frame_controles.pack(pady=25)

        self.botao_anterior = ctk.CTkButton(
            self.frame_controles,
            text="⏮",
            width=50,
            height=45,
            command=self.musica_anterior
        )
        self.botao_anterior.pack(side="left", padx=5)

        self.botao_pausar = ctk.CTkButton(
            self.frame_controles,
            text="▶",
            width=65,
            height=45,
            fg_color="#8B5CF6",
            hover_color="#7C3AED",
            command=self.pausar_musica
        )
        self.botao_pausar.pack(side="left", padx=5)

        self.botao_proxima = ctk.CTkButton(
            self.frame_controles,
            text="⏭",
            width=50,
            height=45,
            command=self.proxima_musica
        )
        self.botao_proxima.pack(side="left", padx=5)

        # Mensagem de situação do áudio
        self.status = ctk.CTkLabel(
            self.frame_central,
            text=(
                "Áudio disponível"
                if self.audio_disponivel
                else "Pygame não instalado"
            ),
            font=("Arial", 11),
            text_color="#A1A1AA"
        )
        self.status.pack(pady=5)

        # Atualiza a fila inicialmente
        self.atualizar_lista()


    # ======================================================
    # ADICIONAR MÚSICAS

    def adicionar_musicas(self):

        arquivos = filedialog.askopenfilenames(
            title="Escolha suas músicas",
            filetypes=[
                ("Arquivos de áudio", "*.mp3 *.wav *.ogg"),
                ("Todos os arquivos", "*.*")
            ]
        )

        for arquivo in arquivos:
            if arquivo not in self.musicas:
                self.musicas.append(arquivo)

        self.atualizar_lista()


    # ======================================================
    # ATUALIZAR A LISTA VISUAL

    def atualizar_lista(self):

        # Apaga os elementos visuais antigos
        for widget in self.lista_musicas.winfo_children():
            widget.destroy()

        pesquisa = self.pesquisa.get().lower()

        for i, caminho in enumerate(self.musicas):

            nome = os.path.basename(caminho)

            # Filtra pelo texto pesquisado
            if pesquisa not in nome.lower():
                continue

            if i == self.indice_atual:
                cor = "#493461"
            else:
                cor = "#292333"

            botao = ctk.CTkButton(
                self.lista_musicas,
                text=f"{i + 1}. {nome}",
                anchor="w",
                fg_color=cor,
                hover_color="#493461",
                height=40,
                command=lambda indice=i:
                    self.selecionar_musica(indice)
            )

            botao.pack(
                fill="x",
                padx=5,
                pady=4
            )


    # ======================================================
    # PESQUISAR MÚSICAS

    def pesquisar_musicas(self, evento=None):
        self.atualizar_lista()


    # ======================================================
    # SELECIONAR MÚSICA

    def selecionar_musica(self, indice):

        self.indice_atual = indice

        nome = os.path.basename(
            self.musicas[self.indice_atual]
        )

        self.nome_musica.configure(text=nome)
        self.atualizar_lista()

        self.status.configure(
            text="Música selecionada"
        )


    # ======================================================
    # REPRODUZIR MÚSICA

    def reproduzir_musica(self):

        if not self.musicas:
            return

        caminho = self.musicas[self.indice_atual]

        nome = os.path.basename(caminho)

        self.nome_musica.configure(text=nome)
        self.atualizar_lista()

        if not self.audio_disponivel:
            self.status.configure(
                text="Instale o Pygame para reproduzir áudio"
            )
            return

        try:
            pygame.mixer.music.load(caminho)
            pygame.mixer.music.play()

            arquivo = File(caminho)

            if arquivo is not None and arquivo.info is not None:
                self.duracao_musica = arquivo.info.length
            else:
                self.duracao_musica = 0

            self.barra_progresso.set(0)
            self.atualizar_progresso()

            self.pausada = False
            self.botao_pausar.configure(text="Ⅱ")

            self.status.configure(text="Reproduzindo")

        except Exception as erro:
            self.status.configure(
                text="Não foi possível reproduzir o arquivo"
            )
            print("Erro de reprodução:", erro)


    # ======================================================
    # PAUSAR E CONTINUAR

    def pausar_musica(self):

        if not self.musicas or self.indice_atual == -1:
            return

        if not self.audio_disponivel:
            self.status.configure(
                text="Áudio indisponível"
            )
            return

        if self.pausada:

            pygame.mixer.music.unpause()
            self.pausada = False

            self.botao_pausar.configure(text="Ⅱ")
            self.status.configure(text="Reproduzindo")

        else:

            pygame.mixer.music.pause()
            self.pausada = True

            self.botao_pausar.configure(text="▶")
            self.status.configure(text="Pausado")


    # ======================================================
    # PRÓXIMA MÚSICA

    def proxima_musica(self):

        if not self.musicas:
            return

        self.indice_atual += 1

        if self.indice_atual >= len(self.musicas):
            self.indice_atual = 0

        self.reproduzir_musica()


    # ======================================================
    # MÚSICA ANTERIOR

    def musica_anterior(self):

        if not self.musicas:
            return

        self.indice_atual -= 1

        if self.indice_atual < 0:
            self.indice_atual = len(self.musicas) - 1

        self.reproduzir_musica()


    # ======================================================
    # REMOVER MÚSICA DA FILA

    def remover_musica(self):

        if self.indice_atual == -1:
            return

        indice_removido = self.indice_atual

        if self.audio_disponivel:
            pygame.mixer.music.stop()

        self.musicas.pop(indice_removido)

        self.pausada = False

        if not self.musicas:
            self.indice_atual = -1
            self.nome_musica.configure(
                text="Nenhuma música selecionada"
            )
            self.nome_artista.configure(
                text="Arquivo local"
            )
            self.barra_progresso.set(0)
            self.botao_pausar.configure(text="▶")

        else:
            self.indice_atual = min(
                indice_removido,
                len(self.musicas) - 1
            )
            self.reproduzir_musica()

        self.atualizar_lista()


    # ======================================================
    # MOVER MÚSICA PARA CIMA

    def mover_para_cima(self):

        if self.indice_atual <= 0:
            return

        indice = self.indice_atual

        self.musicas[indice], self.musicas[indice - 1] = (
            self.musicas[indice - 1],
            self.musicas[indice]
        )

        self.indice_atual -= 1
        self.atualizar_lista()


    # ======================================================
    # MOVER MÚSICA PARA BAIXO

    def mover_para_baixo(self):

        if self.indice_atual == -1:
            return

        if self.indice_atual >= len(self.musicas) - 1:
            return

        indice = self.indice_atual

        self.musicas[indice], self.musicas[indice + 1] = (
            self.musicas[indice + 1],
            self.musicas[indice]
        )

        self.indice_atual += 1
        self.atualizar_lista()

    # ======================================================
    # ATUALIZAR PROGRESSO DA BARRA

    def atualizar_progresso(self):
            if not self.audio_disponivel:
                return

            if pygame.mixer.music.get_busy():
                tempo = pygame.mixer.music.get_pos() / 1000

                # Atualiza a barra (valor entre 0 e 1)
                if self.duracao_musica > 0:
                    progresso = tempo / self.duracao_musica
                    progresso = min(progresso, 1)

                    self.barra_progresso.set(progresso)

                minutos = int(tempo // 60)
                segundos = int(tempo % 60)

                self.tempo_atual.configure(
                    text=f"{minutos:02}:{segundos:02}"
                )

            self.after(500, self.atualizar_progresso)
# ==========================================================
# INICIAR APLICATIVO

janela = Aplicativo()
janela.mainloop()
