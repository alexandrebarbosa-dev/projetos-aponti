# 📏 Atividade Prática 4: Extrair e Ranquear Regras (Cobertura, Confiança e Lift) — PRF 2025

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge)
![Status](https://img.shields.io/badge/Entrega-Atividade--4.ipynb-brightgreen?style=for-the-badge)

* **Trilha:** Data Analytics com Dados Abertos da PRF — Módulo 7 (Árvore de Decisão Explicável, Lift e Cobertura)
* **Base de dados:** Acidentes em rodovias federais brasileiras — 2025 (`dados_prf.csv` — `72.529` acidentes; `5.210` fatais; taxa global de `7,18%`)
* **Entregável:** `Atividade-4.ipynb` (notebook autossuficiente, com reprodutibilidade garantida via `random_state = 42`)

Esta atividade transforma os caminhos da **Árvore de Decisão `v3`** (`max_depth=4`, `min_samples_leaf=300`, `min_samples_split=600`, `class_weight="balanced"`) em regras **SE → ENTÃO** legíveis, ranqueadas pela combinação de força relativa (**Lift**) e volume (**Cobertura**), traduzidas para linguagem analítica e acompanhadas de cautelas metodológicas.

---

## 🎯 Objetivos e Produto Esperado

1. **Extrair:** Percorrer `arvore.tree_` da raiz até as 14 folhas, convertendo cada ramo em uma regra SE → ENTÃO.
2. **Calcular:** Contabilizar registros e fatais em cada folha (`arvore.apply()`) e calcular **Cobertura**, **Confiança**, **Lift** (base completa) e **Lift no teste** (estabilidade).
3. **Filtrar:** Aplicar o piso de cobertura mínima de **`1%`** (≈ `725` acidentes), definido antes da inspeção dos resultados, para evitar regras instáveis.
4. **Ordenar:** Ranquear as regras válidas em ordem decrescente de **Lift** e verificar a consistência entre base completa e conjunto de teste.
5. **Interpretar:** Traduzir cada regra do formato técnico para linguagem analítica clara e registrar suas respectivas cautelas.

* **Produto esperado:** Tabela consolidada contendo **`regra`**, **`registros`**, **`fatais`**, **`cobertura`**, **`confiança`**, **`lift`**, **`interpretação`** e **`cautelas`**.

---

## 📐 Fórmulas Aplicadas

* **Cobertura:** `registros da regra ÷ total de registros (72.529)`
* **Confiança (taxa fatal da regra):** `fatais da regra ÷ registros da regra`
* **Lift:** `Confiança ÷ taxa global de fatalidade (7,18%)`

### Exemplo Numérico — Regra nº 1 (Folha 11)
* **Regra:** `tipo_acidente = ATROPELAMENTO DE PEDESTRE E fase_dia ≠ PLENO DIA E uso_solo ≠ SIM`
* **Cobertura:** `885 ÷ 72.529 = 1,22%`
* **Confiança:** `409 ÷ 885 = 46,2%`
* **Lift:** `46,2% ÷ 7,18% = 6,43`
* **Leitura:** O subgrupo representa ~1,2% dos acidentes, mas nele a proporção de ocorrências fatais é **6,43 vezes** a média nacional.

---

## 🔎 Filtro de Cobertura Mínima e Regra Agregada (`A`)

Das **14 regras** extraídas da árvore `v3`, **8 atingiram cobertura ≥ 1%**. Entre as 6 regras abaixo do piso, destacam-se duas folhas "irmãs" de altíssimo risco que compartilham o mesmo nó pai:

| Folha | Condição Específica | Registros | Fatais | Cobertura | Confiança | Lift | Lift (teste) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **26** | Colisão frontal + Rural + Contramão + **Plena Noite** | `535` | `260` | `0,74%` | `48,6%` | `6,77` | `6,54` |
| **25** | Colisão frontal + Rural + Contramão + **Fora da Plena Noite** | `582` | `260` | `0,80%` | `44,7%` | `6,22` | `6,32` |

Isoladamente, cada folha fica abaixo do piso de `1%`. Porém, **agregadas em seu nó pai (Regra `A`)** — *Colisão frontal em trecho rural com causa registrada "Transitar na contramão"* — somam **`1.117` registros** (`1,54%` de cobertura), **`520` fatais**, **`46,6%` de confiança** e **Lift `6,48`**, formando um padrão relevante e estável.

---

## 📋 Tabela Final de Regras Ranqueadas (Produto Esperado)

| # | Regra (Saída da Árvore) | Registros | Fatais | Cobertura | Confiança | Lift | Lift (teste) | Interpretação Analítica | Cautelas |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **1** | `tipo_acidente = ATROPELAMENTO DE PEDESTRE E fase_dia ≠ PLENO DIA E uso_solo ≠ SIM` | `885` | `409` | `1,22%` | `46,2%` | `6,43` | `6,40` | Atropelamento de pedestre fora do pleno dia, em trecho rural | Associação, não causa; visibilidade e velocidade não estão na base. |
| **2** | `tipo_acidente = COLISÃO FRONTAL E uso_solo = NÃO E causa_acidente ≠ TRANSITAR NA CONTRAMÃO E faixa_horaria ≠ 18H-20H` | `1.722` | `536` | `2,37%` | `31,1%` | `4,33` | `4,13` | Colisão frontal em trecho rural (causa ≠ contramão, fora das 18h-20h) | Associação, não causa; a exclusão 18h-20h tem pouco valor gerencial. |
| **3** | `tipo_acidente = ATROPELAMENTO DE PEDESTRE E uso_solo = SIM E fase_dia ≠ PLENO DIA` | `1.133` | `321` | `1,56%` | `28,3%` | `3,94` | `4,03` | Atropelamento de pedestre fora do pleno dia, em trecho urbano | Proporção menor que a da regra 1 (rural); a explicação da diferença é hipótese. |
| **4** | `tipo_acidente = COLISÃO FRONTAL E uso_solo ≠ NÃO E causa_acidente ≠ TRANSITAR NA CONTRAMÃO` | `871` | `110` | `1,20%` | `12,6%` | `1,76` | `1,54` | Colisão frontal em trecho urbano (causa ≠ contramão) | Lift moderado; prioridade inferior. |
| **5** | `uso_solo = NÃO E tipo_pista = SIMPLES E tipo_acidente ≠ COLISÃO FRONTAL / ATROPELAMENTO DE PEDESTRE` | `20.092` | `1.457` | `27,70%` | `7,3%` | `1,01` | `1,02` | Trecho rural + pista simples + demais tipos de acidente | Muita cobertura e risco médio: frequência ≠ risco. |
| **A** | `tipo_acidente = COLISÃO FRONTAL E uso_solo = NÃO E causa_acidente = TRANSITAR NA CONTRAMÃO` | `1.117` | `520` | `1,54%` | `46,6%` | `6,48` | *estável* | Colisão frontal em trecho rural, com causa registrada "transitar na contramão" | Nó intermediário (folhas 25 + 26), não folha; a causa é registrada após a apuração. |

---

## 💡 Principais Sínteses da Etapa

* **Estabilidade comprovada:** Os valores de `lift` na base completa e `lift_teste` no conjunto de teste permanecem muito próximos em todas as regras do top 5 (ex.: `6,43` vs. `6,40` na regra 1; `3,94` vs. `4,03` na regra 3), reforçando que os padrões não são artefatos de sobreajuste.
* **Prioridade gerencial:** As regras **1**, **2**, **3** e a agregada **A** combinam Lift elevado (`3,94` a `6,48`) com cobertura relevante (`1,22%` a `2,37%`), concentrando cenários de altíssimo risco à vida (atropelamentos fora do pleno dia e colisões frontais em áreas rurais).
* **Frequência ≠ Risco:** A regra **5** concentra `27,70%` de toda a base (`20.092` acidentes), mas tem Lift de apenas `1,01` (`7,3%` de fatalidade) — um lembrete prático de que volume absoluto elevado não implica gravidade relativa acima da média.

---

## 🚀 Como Executar

1. Mantenha `dados_prf.csv` na mesma pasta de `Atividade-4.ipynb` (ou ajuste `CANDIDATOS` na célula de configuração).
2. Abra o notebook no **Google Colab** ou **Jupyter Notebook**.
3. Execute todas as células em ordem para extrair as 14 folhas, aplicar o filtro de cobertura mínima (`1%`), calcular Confiança/Lift e gerar a tabela final interpretada (com opção comentada no código para exportação em Excel via `tabela_final.to_excel("regras_ranqueadas.xlsx", index=False)`).
