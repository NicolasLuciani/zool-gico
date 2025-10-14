from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, nome:str, idade:int):
        self.__nome = nome
        self.__idade = idade

    @abstractmethod
    def emitir_som(self):
        return "Ruído!"

    def descrever(self):
        return f"Nome: {self.__nome} s\n|Idade: {self.__idade}"
    
class IVoador(ABC):
    @abstractmethod
    def voar(self):
        pass

class INadador(ABC):
    @abstractmethod
    def nadar(self):
        pass

class Mamifero(Animal):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)

class Ave(Animal):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)

class Leao(Mamifero):
    def emitir_som(self):
        return "Rugido!"

class Pinguim(Ave, INadador):
    def emitir_som(self):
        return "Grr"
    
    def nadar(self):
        return "Nadando..."

class Aguia(Ave, IVoador):
    def emitir_som(self):
        return "Iaaaaa"
    
    def voar(self): 
        return "Voando..."