import pandas as pd

# --- EXTRAÇÃO ---
df = pd.read_csv('sdw_2026_users.csv')

# --- TRANSFORMAÇÃO ---
def gerar_mensagem(row):
    return f"Olá {row['Nome']}, vimos que seu limite é R${row['Limite']}. Que tal investir?"

# Criando a nova coluna com a transformação
df['Mensagem'] = df.apply(gerar_mensagem, axis=1)

# --- CARREGAMENTO ---
df.to_csv('sdw_2026_output.csv', index=False)
print("Fluxo ETL concluído com sucesso!")