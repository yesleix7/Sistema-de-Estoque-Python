# 📦 Sistema de Estoque

Sistema de gerenciamento de estoque desenvolvido em Python, utilizando Programação Orientada a Objetos (POO) e banco de dados SQLite.

O projeto permite gerenciar produtos e clientes por meio de uma interface interativa no terminal, com armazenamento persistente dos dados.

## 🚀 Funcionalidades

### Produtos
- Cadastro de produtos.
- Listagem de produtos cadastrados.
- Busca de produtos.
- Atualização de produtos.
- Entrada e saída de mercadorias.
- Remoção de produtos.
- Cálculo do valor total do estoque.

### Clientes
- Cadastro de clientes.
- Listagem de clientes.
- Busca de clientes.
- Atualização de dados.
- Remoção de clientes.
- Validação de CPF, e-mail e telefone.

## 🛠️ Tecnologias utilizadas

- **Python** — linguagem principal.
- **SQLite** — armazenamento e gerenciamento dos dados.
- **Rich** — estilização da interface no terminal.
- **Emoji** — utilização de emojis na interface.
- **POO** — organização do código por classes e responsabilidades.

## 📁 Estrutura do projeto

```text
Sistema-de-Estoque/
│
├── main.py
├── banco.py
├── produto.py
├── estoque.py
├── cliente.py
├── gerenciador_clientes.py
├── dados_teste.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Como executar

**1. Clone o repositório**

```bash
git clone https://github.com/yesleix7/Sistema-de-Estoque-Python.git
```

**2. Entre na pasta do projeto**

```bash
cd Sistema-de-Estoque-Python
```

**3. Instale as dependências**

```bash
pip install -r requirements.txt
```

**4. Execute o sistema**

```bash
python main.py
```

O banco de dados SQLite será criado automaticamente quando o sistema for iniciado, caso ainda não exista.

## 📚 Aprendizados

Durante o desenvolvimento deste projeto, pratiquei conceitos importantes de:

- Programação Orientada a Objetos.
- Modularização de código.
- Manipulação de banco de dados com SQLite.
- Operações CRUD.
- Validação e tratamento de exceções.
- Organização e separação de responsabilidades.

## 👨‍💻 Autor

Desenvolvido por **Yeslei Cavalcante Ferreira**.

- **GitHub:** [@yesleix7](https://github.com/yesleix7)
- **LinkedIn:** [Yeslei Cavalcante Ferreira](https://www.linkedin.com/in/yeslei-cavalcante-898837446/)
