# classe Produto
class Produto:
    """
    Representa um produto com nome, preço e quantidade em estoque.
    """
    # Construtor da classe para inicializar os atributos
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    # Método para mostrar as informações do produto de forma formatada
    def mostrar_informacoes(self):
        print("--- Informações do Produto ---")
        print(f"Nome:       {self.nome}")
        print(f"Preço:      R$ {self.preco:.2f}")
        print(f"Quantidade: {self.quantidade} unidades em estoque")
        print("----------------------------\n")


# Criação de um objeto (instância) da classe Produto
produto1 = Produto("Xiaomi redmi note 13", 1500.50, 25)

# Chamada do método para mostrar as informações do objeto criado
produto1.mostrar_informacoes()

# Adicionando um segundo objeto como exemplo
produto2 = Produto("Teclado mecanico", 350.75, 50)
produto2.mostrar_informacoes()