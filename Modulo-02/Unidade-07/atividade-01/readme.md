# 🔍 Atividade Prática 1: Auditoria da Base Modelável — PRF 2025

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge)
![Status](https://img.shields.io/badge/Entrega-Atividade--1.ipynb-brightgreen?style=for-the-badge)

* **Trilha:** Data Analytics com Dados Abertos da PRF — Módulo 7 (Árvore de Decisão Explicável, Lift e Cobertura)
* **Base de dados:** Acidentes em rodovias federais brasileiras — 2025 (`dados_prf.csv`)
* **Entregável:** `Atividade-1.ipynb` (notebook autossuficiente, com reprodutibilidade garantida via `random_state = 42`)

Esta atividade tem como objetivo auditar todas as colunas disponíveis na base da PRF 2025 antes de qualquer modelagem, garantindo que **nenhuma variável derivada direta ou indiretamente do desfecho (*data leakage*)** permaneça entre as variáveis explicativas (`X`).

---

## 🎯 Objetivos e Produto Esperado

1. **Carregar e conferir:** Importar a base modelável e inspecionar tipos e cardinalidade de todas as colunas disponíveis.
2. **Confirmar e remover:** Validar a variável-alvo (`acidente_fatal`) e eliminar variáveis com vazamento óbvio, vazamento disfarçado ou inadequação analítica.
3. **Separar `X` e `y`:** Definir o conjunto final de variáveis explicativas (`X`) e o alvo (`y`), travando a auditoria com verificação automática (`assert`).

* **Produto esperado:** Tabela de auditoria com três colunas — **`variável`**, **`decisão` (`Manter` / `Remover` / `Transformar`)** e **`justificativa`** — assegurando que nenhuma variável derivada do desfecho permaneça em `X`.

---

## 🛠️ Passo a Passo Executado no Notebook

### Parte 1 — Fase 0: Preparação Comum dos Dados
O notebook reproduz integralmente a preparação da base para rodar de forma independente do início ao fim:

1. **Carga do arquivo (`0.1`):** Leitura de `dados_prf.csv` com `sep=";"`, `encoding="latin-1"` e `decimal=","`, totalizando **72.529 registros e 30 colunas**.
2. **Checagem de duplicidades (`0.2`):** Confirmados `0` IDs repetidos e `0` linhas duplicadas exatas.
3. **Conversão de tipos e variáveis de tempo (`0.3`):** Conversão numérica dos campos quantitativos, validação do período (`2025-01-01` a `2025-12-31`) e criação de `mes`, `hora` e `faixa_horaria` (blocos de 3 horas, de `00h-02h` a `21h-23h`).
4. **Padronização de textos e nulos (`0.4`):** Remoção de espaços, conversão para `MAIÚSCULAS`, preenchimento de nulos categóricos com `"IGNORADO"` e de nulos em `mortos` com `0`.
5. **Campos especiais (`0.5`):**
   * `br` → `br_formatada` (formato categórico textual, ex.: `BR-116` ou `BR-IGNORADA`).
   * `tracado_via` → `tracado_principal` (extração do 1º elemento do campo multivalorado, reduzindo de **605 combinações** para **12 categorias**).
6. **Criação e validação do alvo (`0.6`):** Definição de `acidente_fatal = 1` quando `mortos >= 1` e `0` caso contrário, com teste lógico (`assert`):
   * **Total de acidentes:** `72.529`
   * **Acidentes fatais (`1`):** `5.210`
   * **Acidentes não fatais (`0`):** `67.319`
   * **Taxa global de fatalidade:** **`7,18%`** (denominador de todos os Lifts do módulo).

---

### Parte 2 — Fase 1: Auditoria da Base Modelável

#### 1. Inspeção Completa (`1.1`)
Listagem de tipos e quantidade de valores distintos das **36 colunas** (30 originais + 6 derivadas), aplicando a pergunta-guia: *"Esta informação existiria antes de sabermos se houve morte?"*

#### 2. Vazamento Óbvio e Indireto (`1.2`)
Remoção das contagens de desfecho (`mortos`, `feridos`, `feridos_leves`, `feridos_graves`, `ilesos`, `ignorados`) e de `pessoas`.
* **Evidência empírica:** Em **94,7%** das linhas da base, `pessoas` equivale exatamente à soma de `mortos + feridos_leves + feridos_graves + ilesos + ignorados` (vazamento indireto). Eventuais indicadores derivados do Módulo 4 (`total_vitimas`, `indice_gravidade`, `acidente_grave`) também são bloqueados.

#### 3. Teste de Vazamento "Disfarçado" (`1.3`)
Cruzamento via `pd.crosstab(df["classificacao_acidente"], df["acidente_fatal"])`:

| `classificacao_acidente` | `acidente_fatal = 0` | `acidente_fatal = 1` |
| :--- | :---: | :---: |
| **COM VÍTIMAS FATAIS** | `0` | `5.209` |
| **COM VÍTIMAS FERIDAS** | `56.181` | `0` |
| **SEM VÍTIMAS** | `11.138` | `0` |
| **IGNORADO** | `0` | `1` |

* **Diagnóstico:** `COM VÍTIMAS FATAIS` concentra 5.209 dos 5.210 acidentes fatais e nenhum não fatal (o único caso restante veio sem classificação no CSV). Na prática, trata-se do próprio alvo com outro nome — **removida**.

#### 4. Remoções por Outros Motivos (`1.4`)
Exclusão de identificadores (`id`), campos de alta cardinalidade (`municipio` com `1.844` categorias), localização contínua com risco de memorização (`km`, `latitude`, `longitude`), divisões administrativas redundantes com `uf` (`regional`, `delegacia`, `uop`), campos substituídos por versões interpretáveis (`data_inversa`, `horario`, `tracado_via`) e `veiculos` (decisão conservadora).

---

## 📋 Tabela de Auditoria das Variáveis (Produto Esperado)

| Variável | Decisão | Justificativa |
| :--- | :--- | :--- |
| `mortos` | **Remover** | Vazamento: o alvo é definido a partir dela (`mortos >= 1`). |
| `feridos`, `feridos_leves`, `feridos_graves` | **Remover** | Vazamento: consequências do acidente, conhecidas só depois do desfecho. |
| `ilesos`, `ignorados` | **Remover** | Vazamento: contam o resultado de cada pessoa envolvida. |
| `pessoas` | **Remover** | Vazamento indireto: soma de `mortos + feridos + ilesos + ignorados` (94,7% das linhas). |
| `classificacao_acidente` | **Remover** | Vazamento: `'COM VÍTIMAS FATAIS'` reúne 5.209 dos 5.210 fatais e nenhum não fatal. |
| `total_vitimas`, `indice_gravidade`, `acidente_grave` | **Remover (se existirem)** | Indicadores do Módulo 4 derivados de mortos/feridos. |
| `veiculos` | **Remover** | Registrada após o evento; decisão conservadora, igual à do Módulo 4. |
| `id` | **Remover** | Identificador sem significado analítico. |
| `data_inversa`, `horario` | **Transformar** | Substituídas por `mes`, `dia_semana` e `faixa_horaria`. |
| `km`, `latitude`, `longitude` | **Remover** | Localização contínua e muito específica; risco de memorizar trechos. |
| `municipio` | **Remover** | Alta cardinalidade (`1.844` categorias); gera regras de subgrupos minúsculos. |
| `regional`, `delegacia`, `uop` | **Remover** | Divisões administrativas da PRF, redundantes com `uf`. |
| `tracado_via` | **Transformar → `tracado_principal`** | Campo multivalorado (`605` combinações); mantido o 1º elemento (`12` categorias). |
| `uf`, `br_formatada` | **Manter** | Contexto territorial. |
| `mes`, `dia_semana`, `faixa_horaria` | **Manter** | Contexto temporal, conhecido antes do desfecho. |
| `fase_dia`, `condicao_metereologica` | **Manter** | Condições ambientais no momento do acidente. |
| `tipo_pista`, `tracado_principal`, `uso_solo`, `sentido_via` | **Manter** | Características estruturais da via. |
| `tipo_acidente` | **Manter** | Dinâmica do evento: fator explicativo central. |
| `causa_acidente` | **Manter, com cautela** | Registrada após a apuração; algumas causas quase descrevem o tipo de acidente. |
| `acidente_fatal` | **`y` (alvo)** | `1` = ao menos uma morte; `0` = sem mortes. |

---

## 🔒 Separação Final (`X` e `y`) e Trava contra Vazamento

Ao final da auditoria (`1.6`), a base modelável é separada em **13 variáveis explicativas (`X`)** e na variável-alvo (`y`), protegidas por verificação automática:

```python
X_COLS = [
    "uf", "br_formatada", "mes", "dia_semana", "faixa_horaria",
    "fase_dia", "causa_acidente", "tipo_acidente", "condicao_metereologica",
    "tipo_pista", "tracado_principal", "uso_solo", "sentido_via"
]

PROIBIDAS = [
    "mortos", "feridos", "feridos_leves", "feridos_graves", "ilesos",
    "ignorados", "pessoas", "total_vitimas", "indice_gravidade",
    "acidente_grave", "classificacao_acidente"
]

assert not set(PROIBIDAS) & set(X_COLS), "Data leakage detectado"

X = df[X_COLS].astype(str)
y = df["acidente_fatal"]
```

* **Dimensão final:** `X` com `(72.529, 13)` | `y` com `(72.529,)` | Taxa de fatais em `y`: `7,18%`.

---

## 🚀 Como Executar

1. Garanta que o arquivo `dados_prf.csv` esteja na mesma pasta do notebook `Atividade-1.ipynb` (ou ajuste a lista `CANDIDATOS` na célula de configuração).
2. Abra o arquivo no **Google Colab** ou **Jupyter Notebook**.
3. Execute todas as células em ordem (**Ambiente de execução > Executar tudo**) para reproduzir integralmente a preparação, os testes de vazamento e a tabela de auditoria.
