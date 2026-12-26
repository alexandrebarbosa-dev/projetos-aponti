"""
Auditoria das Bases — Projeto PRF 2025 (M9 · AP2)
Valida integridade, criação da variável-alvo e ausência de vazamento de dados (data leakage)
entre a base analítica e a base modelável.
"""

import pandas as pd

AN_PATH = "dados_tratados/base_analitica_prf_2025.csv"
MOD_PATH = "dados_tratados/base_modelavel_prf_2025.csv"

an = pd.read_csv(AN_PATH, sep=";", decimal=",", encoding="utf-8-sig", low_memory=False)
mod = pd.read_csv(MOD_PATH, sep=";", encoding="utf-8-sig")

# 1. Mesmo número de linhas e nenhuma ocorrência repetida
assert len(an) == len(mod) == 72529 and an["id"].is_unique, "Erro: contagem de linhas ou IDs duplicados."

# 2. Alvo correto nas duas bases
assert ((an["mortos"] >= 1) == (an["acidente_fatal"] == 1)).all(), "Erro: violação na regra do alvo."
assert an["acidente_fatal"].sum() == mod["acidente_fatal"].sum() == 5210, "Erro: total de fatais divergente."

# 3. Nenhuma variável de desfecho na base modelável (11 proibidas)
proibidas = {
    "mortos", "feridos", "feridos_leves", "feridos_graves", "ilesos", "ignorados",
    "pessoas", "total_vitimas", "indice_gravidade", "acidente_grave", "classificacao_acidente"
}
assert not (proibidas & set(mod.columns)), f"Data leakage detectado: {proibidas & set(mod.columns)}"

# 4. Campos numéricos sem perda na conversão (km com vírgula decimal)
assert an["km"].notna().all(), f"Erro: {an['km'].isna().sum()} valores nulos em km."

print("Bases aprovadas!")
print(f"Base analítica: {an.shape[0]:,} linhas x {an.shape[1]} colunas")
print(f"Base modelável: {mod.shape[0]:,} linhas x {mod.shape[1]} colunas")
print(f"Alvo: {int(an['acidente_fatal'].sum()):,} fatais ({an['acidente_fatal'].mean():.2%})")
