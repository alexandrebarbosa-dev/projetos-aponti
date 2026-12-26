# 🌳 Módulo 7: Árvore de Decisão Explicável, Lift e Cobertura — PRF 2025

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-brightgreen?style=for-the-badge)

* **Trilha:** Data Analytics com Dados Abertos da PRF
* **Tema:** Acidentes em rodovias federais brasileiras — 2025 (`dados_prf.csv`)
* **Entregável Final Consolidado:** `Relatório Analítico_ EDA vs. Árvore de Decisão (PRF 2025).docx`

Esta pasta documenta o desenvolvimento completo da **Unidade 7 (Módulo 7)**, que utiliza **Árvores de Decisão Explicáveis**, **Confiança**, **Lift** e **Cobertura** para aprofundar os achados da Análise Exploratória de Dados (EDA) e do Dashboard em Power BI, culminando no relatório comparativo final.

---

## 🎯 Problema Central e Variável-Alvo

> **Pergunta analítica:** *"Quais fatores estão associados a acidentes com vítimas fatais em rodovias federais brasileiras?"*

* **Variável-alvo (`acidente_fatal`):**
  * `1` quando `mortos >= 1`
  * `0` quando `mortos = 0`
* **Base de referência (PRF 2025):** `72.529` acidentes registrados, sendo `5.210` fatais (**taxa global = `7,18%`**, denominador de todos os Lifts).

> **Propósito analítico:** O objetivo deste módulo **não é construir uma caixa-preta preditiva**, mas empregar a árvore de decisão como **instrumento analítico** para extrair combinações interpretáveis de fatores (regras *SE → ENTÃO*) associadas à maior gravidade relativa.

---

## 📂 Estrutura da Pasta (Entregas da Unidade 07)

```text
├── atividade-01/
│   └── Atividade-1.ipynb                                         # Auditoria da base modelável e prevenção de data leakage
├── atividade-02/
│   ├── Atividade-2.ipynb                                         # Codificação One-Hot e treinamento da árvore explicável (v1, v2 e v3)
│   └── metricas_iniciais_atividade_2.csv                         # Métricas iniciais de treino das versões comparadas
├── atividade-03/
│   └── Atividade-3.ipynb                                         # Avaliação no teste, matriz de confusão e armadilha da acurácia
├── atividade-04/
│   └── Atividade-4.ipynb                                         # Extração das 14 folhas, Cobertura, Confiança, Lift e tradução analítica
├── atividade-05/
│   └── Atividade-5.ipynb                                         # Confronto sistemático EDA vs. Regras da Árvore (quadro de 4 colunas)
├── Relatório Analítico_ EDA vs. Árvore de Decisão (PRF 2025).docx # Entregável final consolidado da Unidade 07
└── README.md                                                     # Documentação geral da unidade
```

---

## 🗺️ Resumo das Atividades Entregues

### 1. Atividade Prática 1 — Auditoria da Base Modelável (`Atividade-1.ipynb`)
* **Escopo:** Padronização da base (`72.529` linhas), checagem de duplicidades (`0`), criação de variáveis interpretáveis (`mes`, `faixa_horaria`, `br_formatada`, `tracado_principal`) e auditoria coluna a coluna.
* **Prevenção de *data leakage*:** Remoção das contagens de desfecho (`mortos`, `feridos`, `feridos_leves`, `feridos_graves`, `ilesos`, `ignorados`), de `pessoas` (vazamento indireto comprovado em `94,7%` das linhas) e de `classificacao_acidente` (vazamento disfarçado: `'COM VÍTIMAS FATAIS'` reunia `5.209` dos `5.210` fatais).
* **Resultado:** Tabela de auditoria (`variável | decisão | justificativa`) e separação segura de `X` (**13 variáveis explicativas**) e `y` (`acidente_fatal`), validada por `assert`.

### 2. Atividade Prática 2 — Treinar a Primeira Árvore (`Atividade-2.ipynb`)
* **Escopo:** Codificação categórica via `OneHotEncoder(min_frequency=100)` gerando **204 colunas binárias**, seguida de divisão estratificada **70% treino (`50.770`) / 30% teste (`21.759`)** com `random_state=42`.
* **Comparação de modelos:** Avaliação de `v1` (prof. 4, sem peso), `v2` (prof. 3, `balanced`) e `v3` (prof. 4, `balanced`), todas com `min_samples_leaf=300` e `min_samples_split=600`.
* **Resultado:** Seleção da **`v3`** (**4 níveis, 14 folhas**) como árvore principal pelo equilíbrio entre legibilidade e detalhamento de combinações. A importância agregada das variáveis confirmou o protagonismo de `tipo_acidente` (**`81,4%`**), seguido por `uso_solo` (`9,4%`), `tipo_pista` (`5,9%`) e `fase_dia` (`2,7%`).

### 3. Atividade Prática 3 — Avaliar o Modelo (`Atividade-3.ipynb`)
* **Escopo:** Geração de previsões exclusivamente no conjunto de teste, matriz de confusão e métricas por classe (`0` não fatal vs. `1` fatal).
* **Diagnóstico:** Demonstração da **armadilha da acurácia** — a árvore `v1` (sem peso) atinge `92,3%` de acurácia apenas acompanhando a classe majoritária, mas com *recall* irrisório para fatais. Já a `v3` alcança ~`72%` de *recall* para a classe fatal, sem sobreajuste entre treino e teste (`F1` estável), ao custo de maior volume de falsos positivos (precisão ~`14%`), reforçando que métricas de classificação sozinhas não bastam para validar regras explicáveis.

### 4. Atividade Prática 4 — Extrair e Ranquear Regras (`Atividade-4.ipynb`)
* **Escopo:** Conversão dos 14 caminhos folha da árvore `v3` em regras *SE → ENTÃO*, com cálculo de **Cobertura**, **Confiança**, **Lift** (base completa) e **Lift no teste**.
* **Priorização:** Aplicação do piso pré-definido de **cobertura mínima ≥ `1%`** (≈ `725` acidentes), retendo **8 regras válidas** e destacando o **Top 5 por Lift** (`6,43`, `4,33`, `3,94`, `1,76` e `1,01`), além da **Regra agregada `A`** (nó pai das folhas irmãs 25 e 26, com Lift **`6,48`**).

### 5. Atividade Prática 5 — EDA versus Regras da Árvore (`Atividade-5.ipynb`)
* **Escopo:** Recálculo dos Lifts isolados da EDA (mínimo de `500` registros) e construção do **quadro comparativo de 4 colunas** (`achado da EDA | regra relacionada | interpretação conjunta | cautela metodológica`).
* **Rigor interpretativo:** Separação explícita entre **associação** (o que os dados mostram), **hipótese** (explicações plausíveis ainda não medidas) e **causalidade** (que não pode ser afirmada).

---

## 📄 Entregável Final: `Relatório Analítico_ EDA vs. Árvore de Decisão (PRF 2025).docx`

O documento **`Relatório Analítico_ EDA vs. Árvore de Decisão (PRF 2025).docx`** consolida os resultados técnicos das 5 atividades respondendo de forma estruturada às cinco perguntas-guia do módulo:

### 1. O que apareceu na EDA?
* **Dissociação volume vs. gravidade:** *Colisão traseira* lidera em volume (`14.360`; `4,3%` fatais), mas *Atropelamento de Pedestre* (`29,5%`; Lift `4,11`) e *Colisão frontal* (`29,5%`; Lift `4,10`) lideram em letalidade.
* **Causas, ambiente e tempo:** Destaques para *Pedestre andava na pista* (`41,3%`; Lift `5,74`), *Entrada inopinada do pedestre* (`30,4%`; Lift `4,24`), *Transitar na contramão* (`29,7%`; Lift `4,14`), trechos rurais (`9,1%` vs. `4,6%` urbano), pistas simples (`9,9%` vs. `4,9%` dupla), *Plena noite* (`10,2%`), *Amanhecer* (`11,2%`), madrugada (`2h–5h`: `12,3%` a `13,7%`) e domingo (`8,9%`).
* **Território e clima:** Taxas isoladas elevadas em MA (`18,7%`), PA (`17,3%`), BR-423 (`21,9%`), BR-222 (`18,2%`), BR-010 (`17,0%`) e *Nevoeiro/Neblina* (`10,8%`).

### 2. O que apareceu na Árvore de Decisão?
Com cobertura mínima de `1%`, emergiram **5 regras principais** (todas com estabilidade confirmada no conjunto de teste) e a **Regra agregada `A`**:

| Regra | Condição | Registros (Cobertura) | Confiança | Lift (Teste) |
| :--- | :--- | :---: | :---: | :---: |
| **Regra 1** *(folha 11)* | Atropelamento de pedestre + fora do pleno dia + rural | `885` (`1,22%`) | `46,2%` | **`6,43`** (`6,40`) |
| **Regra 2** *(folha 22)* | Colisão frontal + rural + causa ≠ contramão + fora das `18h–20h` | `1.722` (`2,37%`) | `31,1%` | **`4,33`** (`4,13`) |
| **Regra 3** *(folha 12)* | Atropelamento de pedestre + urbano + fora do pleno dia | `1.133` (`1,56%`) | `28,3%` | **`3,94`** (`4,03`) |
| **Regra 4** *(folha 18)* | Colisão frontal + urbano + causa ≠ contramão | `871` (`1,20%`) | `12,6%` | **`1,76`** (`1,54`) |
| **Regra 5** *(folha 8)* | Rural + pista simples + demais tipos de acidente | `20.092` (`27,70%`) | `7,3%` | **`1,01`** (`1,02`) |
| **Regra A** *(folhas 25+26)* | Colisão frontal + rural + causa = transitar na contramão | `1.117` (`1,54%`) | `46,6%` | **`6,48`** *(agregada)* |

### 3. Quais padrões se repetem? (Convergências)
* **Atropelamento de pedestre** e **colisão frontal** confirmam-se como os principais marcadores de gravidade nos dois caminhos.
* **Ambiente rural** mantém taxas consistentemente superiores ao urbano mesmo ao comparar o mesmo tipo de sinistro (Regra 1 `46,2%` vs. Regra 3 `28,3%`; Regra 2 `31,1%` vs. Regra 4 `12,6%`).
* **Períodos fora do pleno dia** elevam substancialmente a letalidade dos atropelamentos.

### 4. Quais padrões são novos?
* **Salto combinado do atropelamento:** Sobe de `29,5%` (EDA isolada) para **`46,2%`** (Lift `6,43`) em trecho rural fora do pleno dia.
* **Contraste rural vs. urbano na colisão frontal sem contramão:** Queda de `31,1%` (Regra 2) para `12,6%` (Regra 4).
* **Efeito de confusão em pista simples + rural:** A Regra 5 mostra que, ao excluir colisões frontais e atropelamentos, os demais acidentes em rodovia rural de pista simples (`27,7%` da base) caem para **`7,3%`** de fatalidade (Lift `1,01`) — praticamente na média nacional.

### 5. Quais padrões parecem frágeis? (Cautelas Metodológicas)
* **Baixa cobertura individual:** Folhas 25 (`0,80%`) e 26 (`0,74%`) exigiram agregação no nó pai (`Regra A`); na EDA, recortes pequenos como BR-423 (`183`) e suicídio presumido (`190`) são mais sensíveis a oscilações.
* **Cortes artificiais do algoritmo:** A exclusão `faixa_horaria ≠ 18H-20H` na Regra 2 aumenta a pureza estatística do nó, mas tem baixo valor gerencial isolado.
* **Variáveis *ex-post*:** `causa_acidente` é registrada após a apuração do sinistro, impedindo uso preditivo prévio ou afirmação de mecanismo causal.
* **Ausência na árvore rasa:** O fato de `UF`, `BR`, neblina e domingo não entrarem nos 4 níveis da árvore não prova ausência de associação, apenas menor poder de separação global diante de `tipo_acidente` e `uso_solo`.
* **Exposição e causalidade:** Velocidade, visibilidade, fadiga e tempo de socorro são hipóteses não medidas na base; sem volume de tráfego (exposição ao risco), os resultados expressam **exclusivamente associação estatística**.

---

## ✅ Checklist da Unidade 07

* [x] Escopo, pergunta central e variável-alvo (`acidente_fatal`) definidos com taxa global de `7,18%`.
* [x] Auditoria completa da base com bloqueio automático (`assert`) contra *data leakage*.
* [x] Treinamento de árvore explicável (`max_depth=4`, `class_weight="balanced"`) e visualização interpretada.
* [x] Avaliação no conjunto de teste com matriz de confusão, métricas por classe e análise da armadilha da acurácia.
* [x] Extração das regras *SE → ENTÃO*, filtro de cobertura mínima (`1%`), ranqueamento por Lift e checagem de estabilidade no teste.
* [x] Confronto EDA vs. Árvore consolidado no entregável final **`Relatório Analítico_ EDA vs. Árvore de Decisão (PRF 2025).docx`**.

---

## 🚀 Próximos Passos na Trilha

A entrega desta unidade alimenta diretamente a narrativa executiva final do projeto:
* **Módulo 8 — Relatório e storytelling analítico:** Integração dos achados da EDA, do Dashboard em Power BI e das regras explicáveis em uma narrativa orientada à decisão.
* **Módulo 9 — Projeto prático final:** Consolidação completa do repositório e apresentação final dos resultados.

---

## 👤 Autor

* **Alexandre de Souza Barbosa** — Projeto desenvolvido na trilha de Data Analytics (PRF 2025).
