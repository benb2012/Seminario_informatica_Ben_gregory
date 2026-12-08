import customtkinter as ctk
from tkinter import filedialog
import os
import reproducao
import persistencia

# O Pygame será opcional.
# Assim, o programa não fecha se ele não estiver instalado.
AUDIO_DISPONIVEL = True

ctk.set_appearance_mode("dark")

class Aplicativo(ctk.CTk):

    def __init__(self):
        super().__init__()

        # CONFIGURAÇÕES DA JANELA
        self.title("ZAPPER - Music Player")
        self.geometry("1000x700")
        self.minsize(800, 550)

        # VARIÁVEIS DO PROGRAMA
        self.musicas = persistencia.carregar_musicas()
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
                ("Arquivos de mídia", "*.mp3 *.wav *.ogg *.mp4"),
                ("Todos os arquivos", "*.*")
            ]
        )

        for arquivo in arquivos:
            if arquivo not in self.musicas:
                self.musicas.append(arquivo)

        
        persistencia.salvar_musicas(self.musicas)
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

        if not self.musicas or self.indice_atual == -1:
            return

        caminho = self.musicas[self.indice_atual]
        nome = os.path.basename(caminho)

        self.nome_musica.configure(text=nome)
        self.atualizar_lista()

        try:
            reproducao.reproduzir(self.musicas, self.indice_atual)

            duracao = reproducao.player.get_length()
            self.duracao_musica = duracao / 1000 if duracao > 0 else 0

            self.barra_progresso.set(0)
            self.pausada = False
            self.botao_pausar.configure(text="Ⅱ")
            self.status.configure(text="Reproduzindo")

            self.atualizar_progresso()

        except Exception as erro:
            self.status.configure(text="Erro na reprodução")
            print("Erro de reprodução:", erro)


    # ======================================================
    # PAUSAR E CONTINUAR

    def pausar_musica(self):

        if not self.musicas or self.indice_atual == -1:
            return

        if self.pausada:
            reproducao.player.play()
            self.pausada = False

            self.botao_pausar.configure(text="Ⅱ")
            self.status.configure(text="Reproduzindo")

        elif reproducao.player.is_playing():
            reproducao.player.pause()
            self.pausada = True

            self.botao_pausar.configure(text="▶")
            self.status.configure(text="Pausado")

        else:
            self.reproduzir_musica()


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

        reproducao.parar()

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

        persistencia.salvar_musicas(self.musicas)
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

        persistencia.salvar_musicas(self.musicas)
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

        persistencia.salvar_musicas(self.musicas)
        self.atualizar_lista()

    # ======================================================
    # ATUALIZAR PROGRESSO DA BARRA

    def atualizar_progresso(self):

        if reproducao.player.get_state() == reproducao.vlc.State.Ended:
            self.indice_atual = reproducao.proxima_musica(
                self.musicas, self.indice_atual
            )

            caminho = self.musicas[self.indice_atual]
            self.nome_musica.configure(text=os.path.basename(caminho))
            self.atualizar_lista()

        tempo_ms = reproducao.player.get_time()
        duracao_ms = reproducao.player.get_length()

        if tempo_ms >= 0 and duracao_ms > 0:

            tempo = tempo_ms / 1000
            self.duracao_musica = duracao_ms / 1000

            progresso = tempo / self.duracao_musica
            self.barra_progresso.set(min(progresso, 1))

            minutos = int(tempo // 60)
            segundos = int(tempo % 60)

            self.tempo_atual.configure(
                text=f"{minutos:02}:{segundos:02}"
            )

        self.after(500, self.atualizar_progresso)
# ==========================================================
# INICIAR APLICATIVO

if __name__ == "__main__":
    janela = Aplicativo()
    janela.mainloop()
