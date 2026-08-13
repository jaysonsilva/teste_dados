import json
from datetime import datetime

# 1. Simulação da extração de dados de um banco SQL
dados_extraidos = [
    {"transacao_id": 101, "status": "conciliado", "valor": 4500.00},
    {"transacao_id": 102, "status": "pendente", "valor": 320.50},
    {"transacao_id": 103, "status": "erro", "valor": 89.90}
]

# 2. Definição do nome do arquivo com a data de hoje
data_hoje = datetime.now().strftime("%Y-%m-%d")
nome_arquivo = f"dados_extraidos_{data_hoje}.json"

# 3. Criação e salvamento do arquivo JSON
with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
    json.dump(dados_extraidos, arquivo, ensure_ascii=False, indent=4)

print(f"SUCESSO: Arquivo '{nome_arquivo}' gerado e pronto para uso!")