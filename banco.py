from produto import Produto
import sqlite3
import os
from cliente import Cliente
import re

caminho = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "estoque.db"
)

def conectar():
    return sqlite3.connect(caminho)

def criar_tabela():
    with conectar() as conexao:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL UNIQUE COLLATE NOCASE,
                preco REAL NOT NULL CHECK (preco > 0),
                quant INTEGER NOT NULL CHECK (quant >= 0)
            )
        """)
    with conectar() as conexao:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                cpf TEXT NOT NULL UNIQUE,
                email TEXT NOT NULL,
                telefone TEXT NOT NULL
            )
        """) 

def cadastrar_produto(produto):
    with conectar() as conexao:
        conexao.execute("""
            INSERT INTO produtos (nome, preco, quant)
            VALUES (?, ?, ?)
        """, (produto.nome, produto.preco, produto.quant))


def listar_produtos():
    with conectar() as conexao:
        cursor = conexao.execute("""
            SELECT nome, preco, quant
            FROM produtos
            ORDER BY nome
        """)
        return cursor.fetchall()


def carregar_produtos():
    produtos = []

    for nome, preco, quant in listar_produtos():
        produto = Produto(nome, preco, quant)
        produtos.append(produto)

    return produtos


def remover_produto(nome):
    with conectar() as conexao:
        cursor = conexao.execute(
            "DELETE FROM produtos WHERE nome = ? COLLATE NOCASE",
            (nome,)
        )
        return cursor.rowcount


def atualizar_quantidade(nome, quantidade):
    with conectar() as conexao:
        cursor = conexao.execute("""
            UPDATE produtos
            SET quant = ?
            WHERE nome = ? COLLATE NOCASE
        """, (quantidade, nome))
        return cursor.rowcount
    
    #CRIAÇÃO DOS PRODUTOS ACABA AQUI 


def cadastrar_cliente(nome, cpf, email, telefone):
    with conectar() as conexao:
        conexao.execute(
            '''INSERT INTO clientes (nome, cpf, email, telefone)
            VALUES (?, ?, ?, ?)''',
            (nome, cpf, email, telefone)
        )
def listar_clientes():
    with conectar() as conexao:
        cursor = conexao.execute("""
        SELECT id , nome , cpf , email , telefone
        FROM clientes
        ORDER BY nome  
    """)
        return cursor.fetchall()

def carregar_clientes():
    clientes = []
    for id , nome , cpf , email , telefone in listar_clientes():
        cliente = Cliente(nome , cpf , email, telefone)
        clientes.append(cliente)
    return clientes 

def buscar_cliente(nome , cpf):
    cpf_limpo = re.sub(r'\D','',cpf)

    with conectar() as conexao:
        cursor = conexao.execute("""
        SELECT id, nome, cpf, email, telefone
        FROM clientes
        WHERE nome = ? COLLATE NOCASE AND cpf = ? 
        """, (nome , cpf_limpo))
        return cursor.fetchone()


def atualizar_cliente(nome, cpf, novo_nome, novo_cpf, novo_email, novo_telefone):
    cpf_limpo = re.sub(r'\D', '', cpf)
    novo_cpf_limpo = re.sub(r'\D', '', novo_cpf)

    with conectar() as conexao:
        cursor = conexao.execute("""
            UPDATE clientes
            SET nome = ?, cpf = ?, email = ?, telefone = ?
            WHERE nome = ? COLLATE NOCASE AND cpf = ?
        """, (novo_nome, novo_cpf_limpo, novo_email, novo_telefone, nome, cpf_limpo))

        return cursor.rowcount

def remover_cliente(nome, cpf):
    cpf_limpo = re.sub(r'\D', '', cpf)

    with conectar() as conexao:
        cursor = conexao.execute("""
        DELETE FROM clientes
        WHERE nome = ? COLLATE NOCASE AND cpf = ?
        """,(nome , cpf_limpo))
        return cursor.rowcount

def verificar_banco():
    with conectar() as conexao:
        print("Caminho do banco:", conexao.execute(
            "PRAGMA database_list"
        ).fetchall())

        print("Clientes encontrados:", conexao.execute(
            "SELECT id, nome, cpf FROM clientes"
        ).fetchall())