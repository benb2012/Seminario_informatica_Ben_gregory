import customtkinter as ctk    
import pygame



ctk.set_appearance_mode("dark")

class Aplicativo(ctk.CTk):

    def reproduzir_musica(self):
        if not self.musicas:
            return

        caminho = self.musicas[self.indice_atual]

        pygame.mixer.music.load(caminho)
        pygame.mixer.music.play

        self.pausada = False

    def pausar_musica(self):
        if not self.musicas:
            return

        if self.pausada:
            pygame.mixer.music.unpause()
            self.pausada = False

        else:
            pygame.mixer.music.pause()
            self.pausada=True

    def proxima_musica(self):
        if not self.musicas:
            return

        self.indice_atual += 1

        if self.indice_atual >= len(self.musicas):
            self.indice_atual = 0

        self.reproduzir_musica()

    def musica_anterior(self):
        if not self.musicas:
            return

        self.indice_atual -= 1

        if self.indice_atual < 0:
            self.indice_atual = len(self.musicas) - 1

        self.reproduzir_musica

    def __init__(self):
        super().__init__()

        self.title("ZAPPER - Music Player")
        self.geometry("1000x700")

        #Frame principal do aplicativo
        self.frame_principal = ctk.CTkFrame(self)

        self.frame_principal.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        #-----------------------------------------------------------------------------------
        #CONFIGURAÇÕES DA ABA LATERAL    
        #Frame lateral esquerdo
        self.frame_lateral = ctk.CTkFrame(self.frame_principal, width=200)


        self.frame_lateral.pack(
            expand=True,
            fill="both",
            side="left",
            padx=10,
            pady=10
        )

        self.logo = ctk.CTkLabel(
            self.frame_lateral,
            text="ZAPPER",
            font=("Arial", 26, "bold"),
            text_color="#8B5CF6"
        )

        self.logo.pack(
            side="top",
            pady=30
        )

        #-----------------------------------------------------------------------------------
        #CONFIGURAÇÕES DO FRAME CENTRAL
        #Frame Cenral
        self.frame_central = ctk.CTkFrame(
            self.frame_principal,
            width=300,
            height=770
        )

        self.frame_central.pack(
            side="right",
            expand=False,
            fill="none",
            padx=10,
            pady=10
        )

        self.frame_central.pack_propagate(False)


        #Frame central - cabeçalho
        self.frame_cabeçalho = ctk.CTkFrame(self.frame_central, height=100)

        self.frame_cabeçalho.pack(
            side="top",
            fill="x",
            padx=10,
            pady=10
        )

        #-----------------------------------------------------------------------------------------------------
        #CONFIGURAÇÕES DA ÁREA DE REPRODUÇÃO
        #Frame central - Musica atual
        self.frame_musica_atual = ctk.CTkFrame(self.frame_central, height=300)

        self.frame_musica_atual.pack(
            side="top",
            expand=True,
            fill="both",
            padx=10,
            pady=10
        )

        self.rotulo_tocando = ctk.CTkLabel(
            self.frame_musica_atual,
            text="REPRODUZINDO AGORA",
            font=("Arial", 16, "bold"),
            text_color="#8B5CF6"
        )

        self.rotulo_tocando.pack(
            side="top",
            pady=15
        )

        self.frame_capa = ctk.CTkFrame(
            self.frame_musica_atual,
            width=80,
            height=80,
            fg_color="#302442",
            corner_radius=10
        )

        self.frame_capa.pack(
            side="top",
            pady=5
        )

        self.frame_capa.pack_propagate(False)

        self.simbolo_capa = ctk.CTkLabel(
            self.frame_capa,
            text="♫",
            font=("Courier", 35),
            text_color="#A78BFA"
        )

        self.simbolo_capa.pack(
            expand=True
        )

        self.nome_musica = ctk.CTkLabel(
            self.frame_musica_atual,
            text="Nenhuma música selecionada",
            font=("Arial", 16, "bold"),
            text_color="#FFFFFF"
        )

        self.nome_musica.pack(
            side="top",
            pady=3
        )

        self.nome_artista = ctk.CTkLabel(
            self.frame_musica_atual,
            text="Artista não registrado",
            font=("Arial", 12, "bold"),
            text_color="#A1A1AA"
        )

        self.nome_artista.pack(
            side="top",
            pady=3
        )

        self.barra_progresso = ctk.CTkProgressBar(
            self.frame_musica_atual,
            width=100,
            height=8,
            progress_color="#8B5CF6",
            fg_color="#393441"
        )

        self.barra_progresso.pack(
            fill="x",
            padx=40,
            pady=(20,5)
        )

        self.barra_progresso.set(0.95)

        self.frame_tempos = ctk.CTkFrame(
            self.frame_musica_atual,
            fg_color="transparent"
        )

        self.frame_tempos.pack(
            fill="x",
            padx=40,
            pady=5
        )

        self.tempo_atual = ctk.CTkLabel(
            self.frame_tempos,
            text="0:00",
            font=("Arial", 12),
            text_color="#A1A1AA"
        )

        self.tempo_atual.pack(
            side="left"
        )

        self.tempo_total = ctk.CTkLabel(
            self.frame_tempos,
            text="0:00",
            font=("Arial", 12),
            text_color="#A1A1AA"                    
        )


        self.tempo_total.pack(
            side="right"
        )

        #BOTÕES

        self.frame_controles = ctk.CTkFrame(
            self.frame_central,
            fg_color = "transparent"
        )

        self.frame_controles.pack(pady=15)

        #self.botao_anterior = ctk.CTkButton()


        #ORGANIZANDO AS MÚSICAS
        pygame.mixer.init()


        self.musicas = [
            r"C:\Musicas\musica1.mp3",
            r"C:\Musicas\musica2.mp3",
            r"C:\Musicas\musica3.mp3"
        ]

        self.indice_atual=0
        self.pausada=False
       
        #------------------------------------------------------------------------------------------------------------
        #CONFIGURAÇÕES DO CABEÇALHO
  
        self.pesquisa_cabeçalho = ctk.CTkEntry(
                self.frame_cabeçalho,
                placeholder_text="Pesquisar...",
                width=100,
                height=26  
        )

        self.pesquisa_cabeçalho.pack(
            side="right",
            padx=20,
            pady=10
        )


        self.botao_adicionar = ctk.CTkButton(
            self.frame_cabeçalho,
            text="Adicionar música.",
            width=100,
            height=30,
            fg_color="#8B5CF6",
            hover_color="#7C3AED",
            corner_radius=10
        )

        self.botao_adicionar.pack(
            side="right",
            padx=10,
            pady=10
        )

janela = Aplicativo()
janela.mainloop()
