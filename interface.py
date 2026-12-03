import customtkinter as ctk    

ctk.set_appearance_mode("dark")

class Aplicativo(ctk.CTk):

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

        #Frame principal - Rodape do reprodutor
        self.frame_rodape = ctk.CTkFrame(self.frame_principal, height=200)

        self.frame_rodape.pack(
            side="bottom",
            fill="x",
            padx=10,
            pady=10
        )
        
        #-----------------------------------------------------------------------------------
        #CONFIGURAÇÕES DA ABA LATERAL
        
        #Frame lateral esquerdo
        self.frame_lateral = ctk.CTkFrame(self.frame_principal, width=200)

        self.frame_lateral.pack(
            side="left",
            fill="y",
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

        self.botao_inicio = ctk.CTkButton(
            self.frame_lateral,
            text="Início",
            height=30,
            anchor="w",
            fg_color="#302442",
            hover_color="#493461",
            text_color="#FFFFFF",
            corner_radius=10
        )

        self.botao_inicio.pack(
            fill="x",
            padx=12,
            pady=5
        )

        self.botao_biblioteca = ctk.CTkButton(
            self.frame_lateral,
            text="Biblioteca",
            height=30,
            anchor="w",
            fg_color="#302442",
            hover_color="#493461",
            text_color="#FFFFFF",
            corner_radius=10
        )
        
        self.botao_biblioteca.pack(
            fill="x",
            padx=12,
            pady=5
        )

        self.botao_playlists = ctk.CTkButton(
            self.frame_lateral,
            text="playlist",
            height=30,
            anchor="w",
            fg_color="#302442",
            hover_color="#493461",
            text_color="#FFFFFF",
            corner_radius=10
        )

        self.botao_playlists.pack(
            fill="x",
            padx=12,
            pady=5
        )

        self.botao_favoritas = ctk.CTkButton(
            self.frame_lateral,
            text="Vavoritos",
            height=30,
            anchor="w",
            fg_color="#302442",
            hover_color="#493461",
            text_color="#FFFFFF",
            corner_radius=10
        )
        self.botao_favoritas.pack(
            fill="x",
            padx=10,
            pady=5
        )

        #-----------------------------------------------------------------------------------
        #CONFIGURAÇÕES DO FRAME CENTRAL

        #Frame Cenral
        self.frame_central = ctk.CTkFrame(self.frame_principal)

        self.frame_central.pack(
            side="right",
            expand=True,
            fill="both",
            padx=10,
            pady=10
        )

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
            width=200,
            height=200,
            fg_color="#302442",
            corner_radius=20
        )

        self.frame_capa.pack(
            side="top",
            pady=10
        )

        self.frame_capa.pack_propagate(False)

        self.simbolo_capa = ctk.CTkLabel(
            self.frame_capa,
            text="♫",
            font=("Courier", 80),
            text_color="#A78BFA"
        )

        self.simbolo_capa.pack(
            expand=True
        )

        self.nome_musica = ctk.CTkLabel(
            self.frame_musica_atual,
            text="Nenhuma música selecionada",
            font=("Arial", 26, "bold"),
            text_color="#8B5CF6"
        )

        self.nome_musica.pack(
            side="top",
            pady=10
        )

        self.nome_artista = ctk.CTkLabel(
            self.frame_musica_atual,
            text="Artista não registrado",
            font=("Arial", 18, "bold"),
            text_color="#8B5CF6"
        )

        self.nome_artista.pack(
            side="top",
            pady=10
        )


        #Frame central - Biblioteca de músicas

        self.frame_biblioteca_musical = ctk.CTkFrame(self.frame_central, height=100)

        self.frame_biblioteca_musical.pack(
            side="top",
            fill="x",
            padx=10,
            pady=10
        )

        #------------------------------------------------------------------------------------------------------------
        #CONFIGURAÇÕES DO CABEÇALHO

        self.titulo_cabeçalho = ctk.CTkLabel(
            self.frame_cabeçalho,
            text="Minha Biblioteca",
            font=("Arial", 26, "bold"),
            text_color="#FFFFFF"                    
        )

        self.titulo_cabeçalho.pack(
            side="left",
            padx=20,
            pady=10
        )

        self.pesquisa_cabeçalho = ctk.CTkEntry(
            self.frame_cabeçalho,
            placeholder_text="Pesquisar músicas...",
            width=300,
            height=40
        )

        self.pesquisa_cabeçalho.pack(
            side="right",
            padx=20,
            pady=10
        )

        self.botao_adicionar = ctk.CTkButton(
            self.frame_cabeçalho,
            text="Adicionar música.",
            width=150,
            height=40,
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

# TODO: Criar os botões:
# - Adicionar música
# - Reproduzir
# - Pausar
# - Parar
# - Avançar
# - Voltar
# - Remover música
# - Mover música para cima
# - Mover música para baixo


# TODO: Associar cada botão à função correspondente.