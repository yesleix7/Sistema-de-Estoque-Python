#PROJETO ESTOQUE . . .
class Produto:
    def __init__(self , nome , preco , quant):
        self.nome = nome
        self.preco = preco
        self.quant = quant

    def __str__(self):
        return (
            f'Produto: {self.nome} | '
            f'Preço: R$ {self.preco:.2f} | '
            f'Quantidade: {self.quant} | '
            f'Valor Total: R$ {self.valor_total:.2f}'
        )
        
    @property
    def quant(self):
        return self._quant

    @quant.setter
    def quant(self, quant):
        if not isinstance(quant, int) or quant <=0:
            raise ValueError('Digite uma quantidade inteira válida')
        else:
            self._quant = quant

    @property
    def preco(self):
        return self._preco

    @preco.setter
    def preco(self, preco):
        if preco <=0:
            raise ValueError('Digite um preço válido!')
        else:
           self._preco = preco

    @property
    def valor_total(self):
        return self.preco * self.quant

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, nome):
            if (not isinstance(nome, str) 
                or not nome.strip() 
                or not any(letra.isalpha() for letra in nome)
            ):
                raise ValueError('O nome deve conter pelo menos uma letra.')
            
            self._nome = nome.strip()