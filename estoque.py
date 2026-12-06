import sqlite3
import banco
from rich import print
import emoji

class Estoque:
    def __init__(self):
        self.produtos = banco.carregar_produtos()

    @property
    def valor_total_estoque(self):
        return sum(
            produto.valor_total
            for produto in self.produtos
        )
    
    def add_produto(self, produto):
        for produto_existente in self.produtos:
            if produto_existente.nome.lower() == produto.nome.lower():
                raise ValueError('O produto já foi Cadastrado')
            
        banco.cadastrar_produto(produto)
        self.produtos.append(produto)

    def listar_produtos(self):
        if not self.produtos:
            print('Nenhum produto cadastrado.')
            return

        for produto in self.produtos:
            print(produto)

    def buscar_produto(self , nome):
        for produto in self.produtos:
            if produto.nome.lower() == nome.lower():
                return produto
        raise ValueError('Produto não Encontrado. Verifique o nome e tente novamente.')

    def remover_produto(self, nome):
        produto = self.buscar_produto(nome)
        try:
            remocao = banco.remover_produto(produto.nome)
            if not remocao:
                print('[ERRO] Não foi possivel remover o produto')
                return False 
            
            self.produtos.remove(produto)
            print(emoji.emojize(f"[red]Produto {nome} removido com Sucesso![/] :check_mark_button:"))
            return True
        
        except sqlite3.Error as erro:
            print(f'[ERRO] Falha ao remover o produto do banco: {erro}')
            return False
    
    def entrada_produto(self, nome , quantidade):
            if isinstance(quantidade, bool) or not isinstance(quantidade , int) or quantidade <= 0:
                raise ValueError('Digite uma quantidade inteira Válida')
            
            produto = self.buscar_produto(nome)
            produto.quant += quantidade
            
            banco.atualizar_quantidade(produto.nome , produto.quant)
            print(f'Nova quantidade: {produto.quant}')

    def saida_produto(self, nome , quantidade ):
        if isinstance(quantidade, bool) or not isinstance(quantidade, int) or quantidade <=0:
            raise ValueError('Digite uma quantidade inteira Válida.')
        
        estoque_produto = self.buscar_produto(nome)

        if  estoque_produto.quant >= quantidade:
                estoque_produto.quant -= quantidade

                banco.atualizar_quantidade(
                    estoque_produto.nome,
                    estoque_produto.quant
                )
        else:    
            raise ValueError('Quantidade Insuficiente')

