from classes import *

def interagir_no_zoologico(animais):
    for animal in animais:
        print(f"|{animal.descrever()} \n|Som: {animal.emitir_som()}")
        print("----------------------------------------------------")
        print("")

leao = Leao("Leão", 12)
pinguim = Pinguim("Falcon", 23)
aguia = Aguia("Zen", 8)

interagir_no_zoologico([leao, pinguim, aguia])


