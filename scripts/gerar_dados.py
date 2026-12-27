
import pandas as pd
import random
from pathlib import Path

random.seed(42)

# Quantidade de simulações
quantidade = 500

dados = []

for i in range(1, quantidade + 1):

    taxa_simulada = round(random.uniform(1.2, 3.5), 2)
    taxa_ofertada = round(
        taxa_simulada + random.uniform(-0.2, 1.0), 2
    )

    diferenca = round(taxa_ofertada - taxa_simulada, 2)

    if diferenca > 0.4:
        status = random.choices(
            ["Desistiu", "Contratou"],
            weights=[75, 25]
        )[0]
    else:
        status = random.choices(
            ["Desistiu", "Contratou"],
            weights=[25, 75]
        )[0]

    dados.append({
        "id_simulacao": i,
        "taxa_simulada": taxa_simulada,
        "taxa_ofertada": taxa_ofertada,
        "diferenca_taxa": diferenca,
        "status": status
    })

# Criando a tabela com Pandas
df = pd.DataFrame(dados)

# Salvando o arquivo CSV na pasta data
pasta_projeto = Path(__file__).resolve().parent.parent
caminho_arquivo = pasta_projeto / "data" / "simulacoes_credito.csv"

df.to_csv(caminho_arquivo, index=False, encoding="utf-8-sig")

print("Base de dados criada com sucesso!")
print(f"Total de simulações: {len(df)}")
print(f"Arquivo salvo em: {caminho_arquivo}")
print(df.head())
# Criando banco de dados SQLite
import sqlite3

conexao = sqlite3.connect(
    pasta_projeto / "data" / "analytics.db"
)

df.to_sql(
    "simulacoes_credito",
    conexao,
    if_exists="replace",
    index=False
)

conexao.close()

print("Dados enviados para o banco SQLite!")