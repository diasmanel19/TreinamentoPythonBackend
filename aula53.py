# Pratique: Sistema de biblioteca em Python

class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True

    def __str__(self):
        return f"{self.titulo} por {self.autor} {'(disponível)' if self.disponivel else '(emprestado)'}"

class Biblioteca:
    def __init__(self):
        self.livros = []

    def adicionar_livro(self, livro):
        self.livros.append(livro)
        print(f"Livro {livro.titulo} adicionado à biblioteca")


    def listar_livros(self):
        print("\nLista de livros na biblioteca: ")
        for livro in self.livros:
            print(livro)

    def emprestar_livro(self, titulo):
        for livro in self.livros:
            if livro.titulo == titulo:
                if livro.disponivel:
                    livro.disponivel = False
                    print(f"Você emprestou o livro '{titulo}'.")
                    return
                else:
                    print("Desculpe, o livro '{titulo} ja está emprestado'")
                    return
            print(f"Desculpe, o livro '{titulo}' não está na biblioteca")

    def devolver_livro(self, titulo):
        for livro in self.livros:
            if livro.titulo == titulo:
                if not livro.disponivel:
                    livro.disponivel = True
                    print(f"Você devolveu o livro '{titulo}'.")
                    return
                else:
                    print(f"O livro '{titulo}' já está disponivel na biblioteca.")
                    return
        print(f"O livro '{titulo}' não pertence a nossa biblioteca.")

if __name__ == "__main__":
    Biblioteca = Biblioteca()

# Adicionando livros

livro1 = Livro("Cartas de um Diabo a Seu Aprendiz", "C.S. Lewis")
livro2 = Livro("O problema da dor", "C.S. Lewis")
livro3 = Livro("Cristianismo Puro e Simples", "C.S. Lewis")

Biblioteca.adicionar_livro(livro1)
Biblioteca.adicionar_livro(livro2)
Biblioteca.adicionar_livro(livro3)

# Listar livros
Biblioteca.listar_livros()

# Emprestar livros
Biblioteca.emprestar_livro("Cartas de um Diabo a Seu Aprendiz")
Biblioteca.listar_livros()

# Devolver livros
Biblioteca.devolver_livro("Cartas de um Diabo a Seu Aprendiz")
Biblioteca.listar_livros()

# Emprestar livro que não existe
Biblioteca.emprestar_livro("Dom casmurro")
Biblioteca.listar_livros()

# Devolver livro que não foi emprestado
Biblioteca.devolver_livro("Cristianismo Puro e Simples")
Biblioteca.listar_livros()
