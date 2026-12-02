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
        
        #Frame lateral esquerdo
        self.frame_lateral = ctk.CTkFrame(self.frame_principal, width=200)

        self.frame_lateral.pack(
            side="left",
            fill="y",
            padx=10,
            pady=10
        )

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

        #Frame central - Musica atual
        self.frame_musica_atual = ctk.CTkFrame(self.frame_central, height=300)

        self.frame_musica_atual.pack(
            side="top",
            expand=True,
            fill="both",
            padx=10,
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

