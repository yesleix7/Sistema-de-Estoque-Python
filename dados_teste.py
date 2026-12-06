
import banco
from produto import Produto
from cliente import Cliente
import sqlite3


def gerar_cpf(base):
    """Gera um CPF fictício com dígitos verificadores válidos."""

    numeros = [int(digito) for digito in base]

    soma = sum(n * peso for n, peso in zip(numeros, range(10, 1, -1)))
    resto = (soma * 10) % 11
    digito1 = 0 if resto == 10 else resto

    numeros.append(digito1)

    soma = sum(n * peso for n, peso in zip(numeros, range(11, 1, -1)))
    resto = (soma * 10) % 11
    digito2 = 0 if resto == 10 else resto

    numeros.append(digito2)

    return ''.join(map(str, numeros))


def inserir_dados():

    banco.criar_tabela()

    produtos = [
        Produto("Cimento", 35.50, 120),
        Produto("Tinta", 89.90, 45),
        Produto("Tijolo", 1.50, 800),
        Produto("Areia", 110.00, 30),
        Produto("Notebook", 2500.00, 8),
        Produto("Ferro", 75.00, 60),
        Produto("Telha", 3.50, 500),
        Produto("Argamassa", 28.90, 90),
        Produto("Piso Ceramico", 45.00, 75),
        Produto("Porta de Madeira", 320.00, 12),
        Produto("Janela de Aluminio", 450.00, 10),
        Produto("Cano PVC", 18.50, 100),
        Produto("Torneira", 55.00, 25),
        Produto("Fio Eletrico", 120.00, 40),
        Produto("Luminaria", 65.00, 18)
    ]

    clientes = [
        ("Joao Silva", "123456789", "joao.teste@email.com", "83987650001"),
        ("Maria Santos", "234567890", "maria.teste@email.com", "83987650002"),
        ("Pedro Oliveira", "345678901", "pedro.teste@email.com", "83987650003"),
        ("Ana Costa", "456789012", "ana.teste@email.com", "83987650004"),
        ("Lucas Ferreira", "567890123", "lucas.teste@email.com", "83987650005"),
        ("Carla Souza", "678901234", "carla.teste@email.com", "83987650006"),
        ("Rafael Lima", "789012345", "rafael.teste@email.com", "83987650007"),
        ("Juliana Alves", "890123456", "juliana.teste@email.com", "83987650008"),
        ("Marcos Pereira", "901234567", "marcos.teste@email.com", "83987650009"),
        ("Fernanda Rocha", "012345678", "fernanda.teste@email.com", "83987650010")
    ]

    produtos_existentes = {
        nome.lower()
        for nome, preco, quantidade in banco.listar_produtos()
    }

    clientes_existentes = {
        cpf for id, nome, cpf, email, telefone in banco.listar_clientes()
    }

    total_produtos = 0
    total_clientes = 0

    # Cadastro dos produtos
    for produto in produtos:
        if produto.nome.lower() not in produtos_existentes:
            banco.cadastrar_produto(produto)
            total_produtos += 1

    # Cadastro dos clientes
    for nome, base_cpf, email, telefone in clientes:
        cpf = gerar_cpf(base_cpf)

        if cpf not in clientes_existentes:
            try:
                cliente = Cliente(nome, cpf, email, telefone)

                banco.cadastrar_cliente(
                    cliente.nome,
                    cliente.cpf,
                    cliente.email,
                    cliente.telefone
                )

                total_clientes += 1

            except (ValueError, sqlite3.IntegrityError) as erro:
                print(f"Erro ao cadastrar {nome}: {erro}")

    print("\n========== DADOS DE TESTE ==========")
    print(f"Produtos cadastrados: {total_produtos}")
    print(f"Clientes cadastrados: {total_clientes}")
    print("Processo finalizado!")
    print("===================================")


if __name__ == "__main__":
    inserir_dados()
