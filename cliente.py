from multiprocessing.dummy import Value
import re

class Cliente:
    def __init__(self, nome, cpf, email, telefone):
        self.nome = nome
        self.cpf = cpf
        self.email = email
        self.telefone = telefone

    @property
    def cpf_formatado(self):
        cpf = self.cpf
        return f'{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}'

    def __str__(self):
        return f'\nCliente: {self.nome} \nCPF: {self.cpf_formatado} \nTelefone: {self.telefone}\n E-mail: {self.email}'
    
    @property
    def nome(self):
        return self._nome
    
    @nome.setter
    def nome(self, nome):
        if not nome.strip():
            raise ValueError('O nome não pode ser Vázio')
        else:
            self._nome = nome.strip()

    @property
    def cpf(self):
        return self.__cpf

    @cpf.setter
    def cpf(self, digitos):
        cpf = re.sub(r'\D', '', digitos)
        if len(cpf) != 11:
            raise ValueError('CPF Deve possuir 11 dígitos!')
        if cpf == cpf[0] * 11:
            raise ValueError('CPF Inválido!')
        
        #Calculo do primeiro digito
        soma = sum(
            int(cpf[i]) * (10 - i)
            for i in range(9)
        )
        resto = (soma * 10) % 11 # -> 11 digitos do cpf 
        digito1 = 0 if resto == 10 else resto

        if digito1 != int(cpf[9]):
            raise ValueError('CPF Inválido!')

        #Calculo do segundo digito
        soma = sum(
            int(cpf[i]) * (11- i)
            for i in range(10)
        )
        resto = (soma * 10) % 11
        digito2 = 0 if resto == 10 else resto

        if digito2 != int(cpf[10]):
            raise ValueError('CPF Inválido!')

        self.__cpf = cpf

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, digitos):
        digitos = digitos.strip()

        regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

        if not re.fullmatch(regex , digitos):
            raise ValueError('Digite um email válido!') 

        self._email = digitos

    @property
    def telefone(self):
        return self._telefone

    @telefone.setter
    def telefone(self, numeros):
        telefone_limpo = re.sub(r'[^0-9]', '', numeros)

        if len(telefone_limpo) not in (10, 11):
            raise ValueError('Digite um telefone Válido')

        if len(set(telefone_limpo)) == 1:
            raise ValueError('Telefone inválido!')
        
        self._telefone = telefone_limpo