# 🌳 Atividade Prática 2: Treinar a Primeira Árvore — PRF 2025

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)
![Status](https://img.shields.io/badge/Entrega-Atividade--2.ipynb-brightgreen?style=for-the-badge)

* **Trilha:** Data Analytics com Dados Abertos da PRF — Módulo 7 (Árvore de Decisão Explicável, Lift e Cobertura)
* **Base de dados:** Acidentes em rodovias federais brasileiras — 2025 (`dados_prf.csv`)
* **Entregáveis:** `Atividade-2.ipynb` e `metricas_iniciais_atividade_2.csv`

Esta atividade documenta o treinamento da primeira **Árvore de Decisão Explicável** sobre a base auditada da PRF 2025, com foco em separar grupos de acidentes com proporções distintas de fatalidade (`acidente_fatal`), mantendo total interpretabilidade e reprodutibilidade (`random_state = 42`).

---

## 🎯 Objetivos, Produto Esperado e Critério de Qualidade

1. **Separar `X` e `y` e codificar categorias:** Aplicar *One-Hot Encoding* nas 13 variáveis explicativas aprovadas na Atividade 1.
2. **Separar treino e teste:** Realizar divisão estratificada para preservar a taxa global de fatalidade (`7,18%`).
3. **Treinar árvore com profundidade controlada:** Comparar modelos rasos (`max_depth` 3 e 4) com e sem balanceamento de classes.
4. **Visualizar e salvar métricas iniciais:** Gerar visualização interpretável da árvore (com `n`, taxa real e Lift) e exportar as métricas iniciais de treino.

* **Produto esperado:** Árvore treinada e visualização interpretável, com comentários explicando cada etapa do código.
* **Critério de qualidade:** Árvore compreensível e livre de variáveis com vazamento de informação (*data leakage*).

---

## 🛠️ Passo a Passo Executado no Notebook

### Pré-requisito Integrado (Fases 0 e 1)
O notebook é autossuficiente e reproduz de forma compacta a preparação da base (`72.529` acidentes; `5.210` fatais; taxa global de `7,18%`) e a trava contra vazamento (`assert` garantindo que nenhuma coluna de `PROIBIDAS` entre nas 13 variáveis de `X_COLS`).

---

### 1. Codificação de Variáveis Categóricas (`2.1`)
Como a árvore de decisão do `scikit-learn` aceita apenas valores numéricos, aplicou-se **One-Hot Encoding** às 13 variáveis categóricas:

```python
enc = OneHotEncoder(
    handle_unknown="ignore",
    min_frequency=100,
    sparse_output=False
)
```

* **`min_frequency=100`:** Agrupa categorias raras para evitar regras construídas sobre amostras minúsculas.
* **`handle_unknown="ignore"`:** Evita erros caso surjam categorias inéditas fora do treino.
* **Resultado:** **204 colunas binárias (`0`/`1`)** após a codificação.

---

### 2. Separação Estratificada de Treino e Teste (`2.2`)
A base foi dividida em **70% treino / 30% teste** com `stratify=y` e `random_state=42`, mantendo exatamente a proporção global de `7,18%` de acidentes fatais nos dois conjuntos. O *encoder* foi ajustado (`fit_transform`) **exclusivamente no treino** para impedir vazamento de dados do teste.

| Conjunto | Registros | Acidentes Fatais (`y = 1`) | Proporção |
| :--- | :---: | :---: | :---: |
| **Treino (70%)** | `50.770` | `3.647` | `7,18%` |
| **Teste (30%)** | `21.759` | `1.563` | `7,18%` |
| **Base Completa** | `72.529` | `5.210` | `7,18%` |

---

### 3. Parâmetros de Complexidade e Comparação de Versões (`2.3` e `2.4`)
Foram fixados limites de complexidade comuns (`min_samples_leaf=300`, `min_samples_split=600`, `random_state=42`) e treinadas **3 versões** da árvore, com métricas iniciais no treino salvas em `metricas_iniciais_atividade_2.csv`:

| Versão | Folhas | Profundidade | Acurácia (treino) | Precisão classe 1 | Recall classe 1 | F1 classe 1 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`v1` — prof. 4, sem peso** | `14` | `4` | `0.928` | `0.000` | `0.000` | `0.000` |
| **`v2` — prof. 3, balanced** | `8` | `3` | `0.884` | `0.296` | `0.444` | `0.355` |
| **`v3` — prof. 4, balanced** *(principal)* | `14` | `4` | `0.648` | `0.135` | `0.723` | `0.228` |

#### Por que a `v3` foi escolhida como árvore principal?
* **Sem `class_weight="balanced"` (`v1`):** Devido ao desbalanceamento (`7,18%` fatais), a árvore atinge `92,8%` de acurácia prevendo **sempre "não fatal"** (recall `0,000`), sem utilidade analítica.
* **`v3` vs. `v2`:** Embora a `v2` apresente F1 maior (`0,355` vs. `0,228`) — sendo mais equilibrada caso o objetivo fosse classificação pura —, o objetivo deste módulo é **explicar padrões**. Com 4 níveis e **14 folhas** (contra 8 da `v2`), a `v3` combina até 4 condições por regra e oferece maior riqueza interpretativa para a extração de regras na Atividade 4. *(A avaliação formal no conjunto de teste ocorre na Atividade 3.)*

---

### 4. Visualização Interpretada e Importância das Variáveis (`2.5`)
O notebook gera duas visualizações para a **Árvore `v3`**:
1. **Saída padrão (`plot_tree`):** Estrutura nativa do `scikit-learn` com rótulos legíveis (`variável = categoria`).
2. **Árvore interpretada (customizada em Matplotlib):** Exibe em cada nó o volume (`n`), a **taxa real de fatalidade** e o **Lift** calculados na base completa (`72.529` registros), com escala de cores (`RdYlBu_r`) destacando nós acima (vermelho) e abaixo (azul) da taxa global de `7,18%`.

#### Importância das Variáveis (agrupada por variável original)
A importância das 204 colunas *One-Hot* foi somada de volta para cada variável original:

| Variável | Importância Relativa |
| :--- | :---: |
| **`tipo_acidente`** | **`81,4%`** |
| **`uso_solo`** | **`9,4%`** |
| **`tipo_pista`** | **`5,9%`** |
| **`fase_dia`** | **`2,7%`** |
| **`causa_acidente`** | **`0,4%`** |
| **`faixa_horaria`** | **`0,1%`** |

* **Leitura principal:** O `tipo_acidente` domina a separação inicial da árvore (*Colisão Frontal* e *Atropelamento de Pedestre* no topo, ambos com ~29,5% de fatalidade e Lift > 4,1), enquanto `uso_solo`, `tipo_pista`, `fase_dia`, `causa_acidente` e `faixa_horaria` refinam os subgrupos de maior risco.

---

## ✅ Conferência Automática de Reprodutibilidade

A última célula do notebook valida automaticamente a aderência aos resultados de referência:

```python
assert (N, F) == (72529, 5210)
assert len(feat) == 204 and (len(X_tr), len(X_te)) == (50770, 21759)
assert arvore.get_n_leaves() == 14 and round(importancia["tipo_acidente"], 2) == 0.81
```

---

## 🚀 Como Executar

1. Mantenha `dados_prf.csv` na mesma pasta de `Atividade-2.ipynb` (ou ajuste `CANDIDATOS` na célula de configuração).
2. Abra o notebook no **Google Colab** ou **Jupyter Notebook**.
3. Execute todas as células em sequência para treinar as 3 versões, exportar `metricas_iniciais_atividade_2.csv`, plotar as árvores e confirmar o bloco de conferência automática.
