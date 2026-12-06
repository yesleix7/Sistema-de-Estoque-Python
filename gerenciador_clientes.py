import email

from cliente import Cliente
from rich import print
import emoji
import banco
import sqlite3

class GerenciadorClientes:
    def __init__(self):
        self.clientes = banco.carregar_clientes()

    def cadastrar_cliente(self):
            print('\n--- FORMULÁRIO DE CADASTRO DE CLIENTE ---')
            try:
               nome = input('Digite o seu Nome: ')
               cpf = input('Digite o seu CPF (apenas números): ')
               email = input('Digite o seu E-mail: ')
               telefone = input('Digite o Telefone (com DDD, apenas números): ')
               
               novo_cliente = Cliente(nome, cpf, email, telefone)

               banco.cadastrar_cliente(
                    novo_cliente.nome,
                    novo_cliente.cpf,
                    novo_cliente.email,
                    novo_cliente.telefone
               )
               self.clientes.append(novo_cliente)
               print("[green]Cliente cadastrado com sucesso![/]")

            except ValueError as e:
                print(f"[red]Erro ao cadastrar: {e}[/]")

            except sqlite3.IntegrityError:
                print('[red]Esse CPF já está cadastrado![/]')
    
    def listar_clientes(self):
            self.clientes = banco.carregar_clientes()

            if not self.clientes:
               print("[yellow]Nenhum cliente cadastrado no sistema.[/]")
               return 
            for cliente in self.clientes:
               print(cliente)
   
    def buscar_cliente(self, nome , cpf):
        cpf_limpo = ''.join(filter(str.isdigit, cpf))

        for cliente in self.clientes:
            if cliente.nome.lower() == nome.lower() and cliente.cpf == cpf_limpo:
                return cliente
        raise ValueError('Cliente não Encontrado')

               
    def remover_cliente(self , nome , cpf):
            cliente = self.buscar_cliente(nome , cpf)
            resultado = banco.remover_cliente(cliente.nome , cliente.cpf)
            if resultado:
                self.clientes.remove(cliente)
                print(emoji.emojize(f"[red]Cliente {nome} removido com Sucesso![/] :check_mark_button:"))
            else:
                print("[yellow]Cliente não encontrado no banco de dados.[/]")
          
   
    def atualizar_cliente(self, nome , cpf , novo_email , novo_telefone):
            cliente = self.buscar_cliente(nome , cpf)
            try:
                dados_atualizados = Cliente(
                    cliente.nome , 
                    cliente.cpf,
                    novo_email,
                    novo_telefone
                )

                resultado = banco.atualizar_cliente(
                    cliente.nome,
                    cliente.cpf,
                    cliente.nome, #novo_nome
                    cliente.cpf, #novo_cpf
                    dados_atualizados.email,
                    dados_atualizados.telefone
                )
                
                if resultado:
                    cliente.email = dados_atualizados.email
                    cliente.telefone = dados_atualizados.telefone
                    print(f"[green]Dados de {nome} atualizados com sucesso![/]") 
                else:
                    print("[yellow]Cliente não encontrado no banco de dados.[/]")
            except ValueError as erro:
                 print(f'[red]Erro ao atualizar:{erro}[/]')
            except sqlite3.Error as erro:
                 print(f'[red] Erro no banco de dados:{erro}[/]')