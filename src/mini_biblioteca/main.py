from usuario import Usuario
from livro import Livro
from emprestimo import Emprestimo

print('Bom dia, bem vindo à grande biblioteca!')

print('Pressione 1 para criar um usuário')
print('Pressione 2 para adicionar um livro')
print('pressione 3 para criar um empréstimo')
print('pressione 4 para devolver um livro')
print('ou 0 para sair do sistema')
s = int(input('pressione a tecla: '))

id_u = 1
id_l = 1
while s != 0:
    if s == 1:
        nome = input('digite o nome do cidadão: ')
        id_usuario = id_u

        usuario = Usuario(nome,id_usuario)

        print('Usuário criado,', usuario.nome)
        id_u = id_u+1
        s = int(input('Digite um número para realizar outra ação, ou 0 para sair'))
    
    elif s == 2:
        titulo = input('Digite o título do livro: ')
        autor = input('digite o nome do autor: ')
        codigo = id_l

        livro = Livro(titulo,autor,codigo,True)
        print('Livro criado,', titulo)
        id_l = id_l+1
        s = int(input('Digite um número para realizar outra ação, ou 0 para sair'))
    
    elif s == 3:
        #implementar seleção de livro e usuário
        titulo = input('Digite o título do livro a ser emprestado: ')
        usuario_nome = input('Digite o nome do usuário que está pegando o livro emprestado: ')
        if titulo == livro.titulo and usuario_nome == usuario.nome:
            if livro.disponivel == True:
                emprestimo = Emprestimo(livro,usuario,True)
                print('Empréstimo criado para o livro', livro.titulo, 'ao usuário', usuario.nome)
                s = int(input('Digite um número para realizar outra ação, ou 0 para sair'))
            else:
                print('Livro indisponível para empréstimo')
                s = int(input('Digite um número para realizar outra ação, ou 0 para sair'))
                continue
        else:
            print('Livro ou usuário não encontrados')
            s = int(input('Digite um número para realizar outra ação, ou 0 para sair'))
            continue
        
    elif s == 4:
        #implementar seleção de livro e usuário
        titulo = input('Digite o título do livro a ser devolvido: ')
        if titulo == livro.titulo:
            Emprestimo.devolver()
            print('Livro devolvido com sucesso')
            s = int(input('Digite um número para realizar outra ação, ou 0 para sair'))