from livro import Livro
from usuario import Usuario

class Emprestimo:
    def __init__(self, livro, usuario, ativo):
        self.livro : Livro = livro
        self.usuario : Usuario = usuario
        self.ativo = ativo

        if livro.disponivel == False:
            ValueError
        else:
            ativo = True
            livro.disponivel = False
            
    def devolver(self):
        self.ativo = False
        self.Livro.disponivel = True