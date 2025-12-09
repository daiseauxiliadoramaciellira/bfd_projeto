import requests
import mysql.connector

cep =  input("Digite o CEP(apenas números): ").strip().replace("-", "")

if not cep.isdigit() or len(cep) !=8:
    print("Erro! O CEP deve conter exatamente 8 números.")
    exit()

print("OK! Conectando o ViaCEP...")

link = f'https://viacep.com.br/ws/{cep}/json/'
requisicao = requests.get(link)
dados = requisicao.json()

    
if "erro" in dados:
    print("CEP não encontrado!")
    exit()

print("Dados recebidos:")
print(dados)

dados["cep"] = dados.get("cep", "").replace("-", "")

try:
    conexao = mysql.connector.connect(
        host="localhost",
        user="root",
        password="37217101",
        database="viacep")

except mysql.connector.Error as erro:
    print("Erro ao conectar ao MySQL:", erro)
    exit()
       
cursor = conexao.cursor()

cursor.execute("select count(*) from dados where cep = %s", (dados["cep"]))
cepex = cursor.fetchone()[0]
    
if cepex > 0:
    print("CEP já cadastrado!")
    conexao.close()
    exit()


valores = (
    dados.get("cep") or "",
    dados.get("logradouro") or "",
    dados.get("bairro") or "",
    dados.get("localidade") or "",
    dados.get("uf") or ""
    )
 
inserir = """insert into dados(cep, logradouro, bairro, localidade, uf) values (%s, %s, %s, %s, %s)"""
     
conexao.commit()
cursor.execute(inserir, valores)


cursor.close()
conexao.close()
       
print("Dados salvos na tabela viacep com sucesso!")