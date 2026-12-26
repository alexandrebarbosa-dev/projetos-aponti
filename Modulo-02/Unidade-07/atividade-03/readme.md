# 📊 Atividade Prática 3: Avaliar o Modelo — PRF 2025

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)
![Status](https://img.shields.io/badge/Entrega-Atividade--3.ipynb-brightgreen?style=for-the-badge)

* **Trilha:** Data Analytics com Dados Abertos da PRF — Módulo 7 (Árvore de Decisão Explicável, Lift e Cobertura)
* **Base de dados:** Acidentes em rodovias federais brasileiras — 2025 (`dados_prf.csv`)
* **Entregável:** `Atividade-3.ipynb` (notebook autossuficiente, com reprodutibilidade via `random_state = 42`)

Esta atividade documenta a avaliação da **Árvore de Decisão** no **conjunto de teste** (30% dos dados, nunca vistos no treinamento), comparando o desempenho entre as classes `0` (*não fatal*) e `1` (*fatal*), desmontando a armadilha da acurácia em bases desbalanceadas e interpretando criticamente os resultados.

---

## 🎯 Objetivos e Passos Executados

1. **Gerar previsões no conjunto de teste:** Aplicar a árvore treinada exclusivamente sobre `Xte` para evitar avaliações otimistas.
2. **Calcular a matriz de confusão:** Identificar Verdadeiros Positivos (`VP`), Falsos Positivos (`FP`), Falsos Negativos (`FN`) e Verdadeiros Negativos (`VN`).
3. **Calcular métricas de classificação:** Acurácia, Precisão, Recall e F1-score.
4. **Comparar resultados para as classes `0` e `1`:** Confrontar as três versões do modelo (`v1`, `v2` e `v3`) e expor a armadilha da acurácia.
5. **Escrever interpretação curta:** Responder às quatro perguntas analíticas orientadoras e verificar a ausência de sobreajuste (*overfitting*).

> **Nota sobre a amostra executada:** Na execução registrada neste notebook, a base carregada contou com **57.556 registros** (`4.432` fatais e `53.124` não fatais; taxa global de `7,70%`), resultando em um conjunto de teste estratificado com **17.267 acidentes** (`15.937` não fatais e `1.330` fatais).

---

## 📈 Resultados no Conjunto de Teste

### 1. Matriz de Confusão — Árvore `v3` (`max_depth=4`, `class_weight="balanced"`)

| Real \ Previsto | Previsto: `0` (Não Fatal) | Previsto: `1` (Fatal) |
| :--- | :---: | :---: |
| **Real: `0` (Não Fatal)** | `10.018` (`VN`) | `5.919` (`FP`) |
| **Real: `1` (Fatal)** | `370` (`FN`) | `960` (`VP`) |

* **Precisão (classe 1):** `960 ÷ (960 + 5.919) = 14,0%`
* **Recall (classe 1):** `960 ÷ (960 + 370) = 72,2%`
* **F1-score (classe 1):** `0,234` (Treino: `0,237` | Teste: `0,234` — valores praticamente idênticos, indicando **ausência de sobreajuste**).

---

### 2. Comparação entre Versões e Classes (`0` vs. `1`)

| Versão | Folhas | Acurácia | Precisão (`1`) | Recall (`1`) | F1 (`1`) | Precisão (`0`) | Recall (`0`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`v1` — prof. 4, sem peso** | `13` | `92,3%` | `47,8%` | `4,8%` | `0,087` | `92,6%` | `99,6%` |
| **`v2` — prof. 3, balanced** | `8` | `88,2%` | `31,5%` | `45,2%` | `0,371` | `95,3%` | `91,8%` |
| **`v3` — prof. 4, balanced** | `13` | `63,6%` | `14,0%` | `72,2%` | `0,234` | `96,4%` | `62,9%` |

---

### 3. A Armadilha da Acurácia (`3.4`)
* Um modelo ingênuo que **chuta sempre "não fatal"** atinge **`92,3%` de acurácia** no teste.
* A árvore **`v1` (sem peso)** alcança exatamente os mesmos **`92,3%` de acurácia**, mas identifica apenas **`4,8%`** dos acidentes fatais reais (`64` acertos contra `1.266` falsos negativos).
* Isso comprova que, em bases desbalanceadas, **acurácia alta não significa utilidade analítica**.

---

## 💬 Interpretação Crítica (Respostas às Perguntas do Roteiro)

1. **O modelo identifica bem acidentes fatais?**
   A árvore `v3` encontra **72,2%** dos acidentes fatais reais (bom *recall*), mas gera muitos alarmes falsos (precisão de **14,0%**).
2. **Ele erra muito? Em qual direção?**
   Sim — erra sobretudo em **falsos positivos (`FP = 5.919`)**. Com `class_weight="balanced"`, toda folha cuja taxa de fatalidade supera a média global passa a ser classificada como `"fatal"`, inclusive folhas muito grandes com taxa próxima à média (como *rural + pista simples + demais tipos*). Para classificação equilibrada, a **`v2`** apresenta melhor balanço (`F1 = 0,371`).
3. **A métrica é suficiente para confiar nas regras?**
   **Não.** Métricas globais de classificação não bastam para validar regras explicáveis; é indispensável avaliar **Cobertura e Lift** (Atividade 4) e confrontar os padrões com a **EDA** (Atividade 5).
4. **O que ainda precisa ser verificado?**
   Validação cruzada, ajuste do limiar de decisão (*threshold*), teste em dados de outros anos e investigação de variáveis ausentes na base da PRF (como velocidade praticada, fiscalização, fluxo de veículos e condições reais de iluminação).

---

## ✅ Conferência Automática de Reprodutibilidade

A célula final do notebook valida automaticamente os números calculados no conjunto de teste:

```python
assert (tp, fp, fn, tn) == (960, 5919, 370, 10018)
assert round(tabela_metricas.loc["v1 — prof. 4, sem peso", "acurácia"], 3) == 0.923
assert round(tabela_metricas.loc["v2 — prof. 3, balanced", "F1 (1)"], 3) == 0.371
```

---

## 🚀 Como Executar

1. Mantenha `dados_prf.csv` na mesma pasta de `Atividade-3.ipynb` (ou ajuste `CANDIDATOS` na célula de configuração).
2. Abra o arquivo no **Google Colab** ou **Jupyter Notebook**.
3. Execute todas as células em ordem para reproduzir a preparação, a matriz de confusão, a tabela comparativa de métricas e a conferência automática.
