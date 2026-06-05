# Arquivo principal do módulo: banco_dados
# Arquivo principal do módulo: banco_dados/conexao.py
import sqlite3
import json
import os

# ==========================================
# ETAPA 1: CONFIGURAÇÃO DO CAMINHO
# ==========================================
# Precisamos de garantir que o banco de dados é salvo na pasta correta, 
# independentemente de onde o terminal estiver a ser executado.
CAMINHO_PASTA = os.path.dirname(os.path.abspath(__file__))
CAMINHO_BANCO = os.path.join(CAMINHO_PASTA, 'questoes.db')

# ==========================================
# ETAPA 2: FUNÇÃO DE CONEXÃO
# ==========================================
def conectar():
    """Cria e devolve a conexão com o banco de dados SQLite."""
    # Se o arquivo questoes.db não existir, o SQLite cria-o automaticamente!
    conexao = sqlite3.connect(CAMINHO_BANCO)
    return conexao

# ==========================================
# ETAPA 3: CRIAÇÃO DA TABELA
# ==========================================
def criar_tabela():
    """Cria a estrutura (tabela) para guardar as nossas questões."""
    conexao = conectar()
    cursor = conexao.cursor() # O 'cursor' é quem executa os comandos SQL
    
    # Escrevemos o comando em SQL para criar a tabela
    comando_sql = '''
        CREATE TABLE IF NOT EXISTS questoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            materia TEXT NOT NULL,
            pergunta TEXT NOT NULL,
            opcoes TEXT NOT NULL,
            resposta_correta TEXT NOT NULL
        )
    '''
    
    cursor.execute(comando_sql)
    conexao.commit() # Guarda as alterações
    conexao.close()  # Fecha a conexão
    print("✅ Tabela 'questoes' verificada/criada com sucesso no SQLite!")

# ==========================================
# ETAPA 4: FUNÇÃO PARA ADICIONAR QUESTÕES
# ==========================================
def inserir_questao(materia, pergunta, opcoes_lista, resposta_correta):
    """Guarda uma nova questão no banco de dados."""
    conexao = conectar()
    cursor = conexao.cursor()
    
    # Transformamos a lista de opções num texto (JSON) para guardar facilmente no banco
    opcoes_texto = json.dumps(opcoes_lista)
    
    comando_sql = '''
        INSERT INTO questoes (materia, pergunta, opcoes, resposta_correta)
        VALUES (?, ?, ?, ?)
    '''
    
    # Os pontos de interrogação (?) são substituídos pelos nossos valores de forma segura
    cursor.execute(comando_sql, (materia, pergunta, opcoes_texto, resposta_correta))
    
    conexao.commit()
    conexao.close()
    print(f"➕ Questão de {materia} adicionada ao banco!")

# ==========================================
# TESTE DO NOSSO CÓDIGO
# ==========================================
# Este bloco só roda se executarmos este ficheiro diretamente
if __name__ == "__main__":
    print("A iniciar a configuração do banco de dados...")
    criar_tabela()
    
    # Vamos inserir uma questão de teste para ver se funciona!
    inserir_questao(
        materia="Fisica",
        pergunta="Qual é a fórmula da segunda lei de Newton?",
        opcoes_lista=["A) E = mc²", "B) F = m * a", "C) V = d / t", "D) a² = b² + c²"],
        resposta_correta="B"
    )

    # ==========================================
# ETAPA 5: FUNÇÃO PARA BUSCAR QUESTÕES
# ==========================================
def buscar_questoes():
    """Busca todas as questões no banco de dados e retorna uma lista."""
    conexao = conectar()
    cursor = conexao.cursor()
    
    # O comando SELECT escolhe quais colunas queremos trazer da tabela 'questoes'
    comando_sql = "SELECT id, materia, pergunta, opcoes, resposta_correta FROM questoes"
    cursor.execute(comando_sql)
    
    # fetchall() pega todos os resultados encontrados e guarda na variável 'linhas'
    linhas = cursor.fetchall()
    conexao.close()
    
    lista_de_questoes = []
    
    for linha in linhas:
        # Reconstruímos o formato exato que o nosso simulador espera
        questao_formatada = {
            "id": linha[0],
            "materia": linha[1],
            "pergunta": linha[2],
            # json.loads transforma o texto do banco de volta numa lista do Python
            "opcoes": json.loads(linha[3]), 
            "resposta_correta": linha[4]
        }
        lista_de_questoes.append(questao_formatada)
        
    return lista_de_questoes

# ==========================================
# TESTE DO NOSSO CÓDIGO ATUALIZADO
# ==========================================
# Substitui o bloco final antigo por este aqui:
if __name__ == "__main__":
    print("A iniciar a configuração do banco de dados...\n")
    criar_tabela()
    
    # Vamos inserir mais uma questão só para termos volume
    inserir_questao(
        materia="Quimica",
        pergunta="Qual é o símbolo químico da água?",
        opcoes_lista=["A) CO2", "B) NaCl", "C) H2O", "D) O2"],
        resposta_correta="C"
    )
    
    print("\n--- 🔍 TESTANDO A BUSCA DE QUESTÕES ---")
    questoes_encontradas = buscar_questoes()
    
    # Mostra no ecrã o que o banco de dados devolveu
    for q in questoes_encontradas:
        print(f"ID {q['id']} | [{q['materia']}] {q['pergunta']}")
        print(f"Opções: {q['opcoes']}")
        print("-" * 30)
        
    print(f"Total de questões no banco: {len(questoes_encontradas)}")