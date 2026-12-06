from produto import Produto
from estoque import Estoque
from gerenciador_clientes import GerenciadorClientes
import banco

banco.criar_tabela()

estoque = Estoque()
gerenciador = GerenciadorClientes()

def menu_principal():
    while True:
        print('=' * 40)
        print('       📦 SISTEMA DE ESTOQUE')
        print('=' * 40)

        print('[1]  Produtos')
        print('[2]  Clientes')
        print('[0]  Sair')

        opcao = (input('\nEscolha uma opção: '))
        match opcao:
            case '1':
                print('Você escolheu Produtos')
                menu_produtos()
            case '2':
                print('Você escolheu Clientes')
                menu_clientes()
            case '0':
                print('Encerrando o Sistema...')
                break
            case _:
                print('Opção inválida!')

def menu_produtos():
    while True:
        print('=' * 40)
        print('     MENU DE PRODUTOS')
        print('=' * 40)

        print('[1] Cadastrar Produto')
        print('[2] Listar Produtos')
        print('[3] Buscar Produto')
        print('[4] Entrada de Estoque')
        print('[5] Saída de Estoque')
        print('[6] Remover Produto')
        print('[7] Valor Total do Estoque')
        print('[0] Voltar')

        opcao = (input('\nEscolha uma Opção: '))

        match opcao:
            case '1':
                while True:
                    try:    
                        nome = input('Nome:')
                        quantidade = int(input('Quantidade:'))
                        preco = float(input('Preço:'))

                        produto = Produto(nome , preco , quantidade)
                        estoque.add_produto(produto)

                        print(produto)
                        print(f'Produto {nome} Cadastrado com sucesso!')
                        break
                    except ValueError as erro:
                        print(f'Erro: {erro}')

            case '2':   
                estoque.listar_produtos()

            case '3':
                while True:
                    nome = (input('Digite o Nome do produto (Ou 0 para voltar): '))
                    if nome == '0':
                        break
                    try:
                        produto = estoque.buscar_produto(nome)
                        print(produto)
                        break
                    except ValueError as erro:
                        print(f'Erro! {erro}')

            case '4':
                nome = (input('Nome do Produto: '))
                try:
                    while True:
                        try:
                            quantidade = int(input('Digite a quantidade: '))
                            
                            if quantidade <= 0:
                                print('Erro! A quantidade deve ser maior que zero')
                                continue
                            break
                        except ValueError:
                            print('Erro! Digite uma quantidade inteira válida.')

                    estoque.entrada_produto(nome, quantidade)
                    print(estoque.buscar_produto(nome))
                
                except ValueError as erro:
                    print(f'Erro: {erro}')

            case '5':
                nome = (input('Nome do Produto: '))
                while True:
                    try:
                        quantidade = int(input('Digite a quantidade: '))
                            
                        if quantidade <= 0:
                            print('Erro! A quantidade deve ser maior que zero')
                            continue
                        
                    except ValueError:
                        print('Erro! Digite uma quantidade inteira válida.')
                        continue

                    try:
                        estoque.saida_produto(nome, quantidade)
                        print(estoque.buscar_produto(nome))
                        break
                    except ValueError as erro:
                        print(f'Erro: {erro}')

                        if str(erro) == 'Quantidade Insuficiente':
                            continue
                        break
                
            case '6':
                nome = (input('Nome do Produto: '))
                while True:
                    try:
                        resposta = str(input(f'Tem certeza que deseja remover {nome}?[S/N]').lower())
                        if resposta == 's':
                            estoque.remover_produto(nome)
                            print('Produto removido com Sucesso!')
                            break
                        elif resposta == 'n':
                            print('Remoção cancelada')
                            break
                        else:
                            print('Opção inválida! Digite [S/N].')

                    except ValueError as erro:
                        print(f'Erro!{erro}')
                        break

            case '7':
                print('=' * 40)
                print(f'💰 Valor total do estoque: R$ {estoque.valor_total_estoque:.2f}')
                print('=' * 40)
            
            case '0':
                print('Voltando')
                break

def menu_clientes():
    while True:
        print('=' * 40)
        print('       👤 MENU DE CLIENTES')
        print('=' * 40)

        print('[1] Cadastrar Cliente')
        print('[2] Listar Clientes')
        print('[3] Buscar Cliente')
        print('[4] Atualizar Cliente')
        print('[5] Remover Cliente')
        print('[0] Voltar')

        opcao = input('\nEscolha uma opção:')

        match opcao:
            case '1':
               gerenciador.cadastrar_cliente()
            case '2':
                gerenciador.listar_clientes()
            
            case '3':
                nome = input('Digite o Nome do Cliente:')
                cpf =  input('Digite o CPF:')
                try:
                    cliente = gerenciador.buscar_cliente(nome, cpf)
                    print(cliente)
                except ValueError as erro:
                    print(f'Erro!{erro}')

            case '4':
                nome = input('Digite o nome:')
                cpf = input('Digite o CPF:')
                novo_email = input('Digite o novo Email:')
                novo_telefone = input('Digite o novo Telefone:')
                try:
                    gerenciador.atualizar_cliente(nome , cpf , novo_email , novo_telefone)

                except ValueError as erro:
                    print(f'Erro! {erro}')

            case '5':
                nome = input('Digite o nome:')
                cpf = input('Digite o CPF (apenas números): ')
                try:
                    gerenciador.remover_cliente(nome , cpf)
                except ValueError as erro:
                    print(f'EERO! {erro}')
            case '0':
                print('Voltando')
                break

            case _:
                print('Opção inválida!')
from produto import Produto
from estoque import Estoque
from gerenciador_clientes import GerenciadorClientes
import banco

banco.criar_tabela()

estoque = Estoque()
gerenciador = GerenciadorClientes()

def menu_principal():
    while True:
        print('=' * 40)
        print('       📦 SISTEMA DE ESTOQUE')
        print('=' * 40)

        print('[1]  Produtos')
        print('[2]  Clientes')
        print('[0]  Sair')

        opcao = (input('\nEscolha uma opção: '))
        match opcao:
            case '1':
                print('Você escolheu Produtos')
                menu_produtos()
            case '2':
                print('Você escolheu Clientes')
                menu_clientes()
            case '0':
                print('Encerrando o Sistema...')
                break
            case _:
                print('Opção inválida!')

def menu_produtos():
    while True:
        print('=' * 40)
        print('     MENU DE PRODUTOS')
        print('=' * 40)

        print('[1] Cadastrar Produto')
        print('[2] Listar Produtos')
        print('[3] Buscar Produto')
        print('[4] Entrada de Estoque')
        print('[5] Saída de Estoque')
        print('[6] Remover Produto')
        print('[7] Valor Total do Estoque')
        print('[0] Voltar')

        opcao = (input('\nEscolha uma Opção: '))

        match opcao:
            case '1':
                while True:
                    try:    
                        nome = input('Nome:')
                        quantidade = int(input('Quantidade:'))
                        preco = float(input('Preço:'))

                        produto = Produto(nome , preco , quantidade)
                        estoque.add_produto(produto)

                        print(produto)
                        print(f'Produto {nome} Cadastrado com sucesso!')
                        break
                    except ValueError as erro:
                        print(f'Erro: {erro}')

            case '2':   
                estoque.listar_produtos()

            case '3':
                while True:
                    nome = (input('Digite o Nome do produto (Ou 0 para voltar): '))
                    if nome == '0':
                        break
                    try:
                        produto = estoque.buscar_produto(nome)
                        print(produto)
                        break
                    except ValueError as erro:
                        print(f'Erro! {erro}')

            case '4':
                nome = (input('Nome do Produto: '))
                try:
                    while True:
                        try:
                            quantidade = int(input('Digite a quantidade: '))
                            if quantidade <= 0:
                                print('Erro! A quantidade deve ser maior que zero')
                                continue
                            break
                        except ValueError:
                            print('Erro! Digite uma quantidade inteira válida.')

                    estoque.entrada_produto(nome, quantidade)
                    print(estoque.buscar_produto(nome))
                
                except ValueError as erro:
                    print(f'Erro: {erro}')

            case '5':
                nome = (input('Nome do Produto: '))
                while True:
                    try:
                        quantidade = int(input('Digite a quantidade: '))    
                        if quantidade <= 0:
                            print('Erro! A quantidade deve ser maior que zero')
                            continue
                        
                    except ValueError:
                        print('Erro! Digite uma quantidade inteira válida.')
                        continue

                    try:
                        estoque.saida_produto(nome, quantidade)
                        print(estoque.buscar_produto(nome))
                        break
                    except ValueError as erro:
                        print(f'Erro: {erro}')

                        if str(erro) == 'Quantidade Insuficiente':
                            continue
                        break
                
            case '6':
                nome = (input('Nome do Produto: '))
                while True:
                    try:
                        resposta = str(input(f'Tem certeza que deseja remover {nome}?[S/N]').lower())
                        if resposta == 's':
                            estoque.remover_produto(nome)
                            break
                        elif resposta == 'n':
                            print('Remoção cancelada')
                            break
                        else:
                            print('Opção inválida! Digite [S/N].')

                    except ValueError as erro:
                        print(f'Erro!{erro}')
                        break

            case '7':
                print('=' * 40)
                print(f'💰 Valor total do estoque: R$ {estoque.valor_total_estoque:.2f}')
                print('=' * 40)
            
            case '0':
                print('Voltando')
                break
            case _:
                print('Opção inválida')

def menu_clientes():
    while True:
        print('=' * 40)
        print('       👤 MENU DE CLIENTES')
        print('=' * 40)

        print('[1] Cadastrar Cliente')
        print('[2] Listar Clientes')
        print('[3] Buscar Cliente')
        print('[4] Atualizar Cliente')
        print('[5] Remover Cliente')
        print('[0] Voltar')

        opcao = input('\nEscolha uma opção:')

        match opcao:
            case '1':
               gerenciador.cadastrar_cliente()
            case '2':
                gerenciador.listar_clientes()
            
            case '3':
                nome = input('Digite o Nome do Cliente:')
                cpf =  input('Digite o CPF:')
                try:
                    cliente = gerenciador.buscar_cliente(nome, cpf)
                    print(cliente)
                except ValueError as erro:
                    print(f'Erro!{erro}')

            case '4':
                nome = input('Digite o nome:')
                cpf = input('Digite o CPF:')
                novo_email = input('Digite o novo Email:')
                novo_telefone = input('Digite o novo Telefone:')
                try:
                    gerenciador.atualizar_cliente(nome , cpf , novo_email , novo_telefone)

                except ValueError as erro:
                    print(f'Erro! {erro}')

            case '5':
                nome = input('Digite o nome:')
                cpf = input('Digite o CPF (apenas números): ')
                try:
                    gerenciador.remover_cliente(nome , cpf)
                except ValueError as erro:
                    print(f'EERO! {erro}')
            case '0':
                print('Voltando')
                break

            case _:
                print('Opção inválida!')

menu_principal()