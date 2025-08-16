import customtkinter as ctk
from PIL import Image
from models.inject import *


class WellGame(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Janela
        self.geometry("640x340")
        self.iconbitmap("models/src/cat.ico")
        self.title("Wellcome To The Game II | by Swth")
        self._set_appearance_mode("dark")
        self.resizable(False,False)

        #background
        self.bg_path = "models/src/wellcome.jpg"
        image = Image.open(self.bg_path)
        self.bg_image = ctk.CTkImage(dark_image=image,size=(640,340))

        #Image de fundo
        self.bg_label = ctk.CTkLabel(self,image=self.bg_image,text="")
        self.bg_label.place(relx=0, rely=0,relwidth=1,relheight=1)

        #Widgets

        self.entrada = ctk.CTkEntry(self, placeholder_text="Quantia de DOSs")
        self.entrada.place(relx=0.5, rely=0.45, anchor="center")

        self.botao_enviar = ctk.CTkButton(self, text="Inject", fg_color="#363636",hover_color="#4F4F4F",command=lambda: dosCoin(float(self.entrada.get())))
        self.botao_enviar.place(relx=0.5, rely=0.55, anchor="center")