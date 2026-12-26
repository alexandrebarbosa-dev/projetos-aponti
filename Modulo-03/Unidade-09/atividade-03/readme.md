# ⚖️ Atividade 03: Revisão das Regras Explicáveis — PRF 2025

![Módulo 03](https://img.shields.io/badge/M%C3%B3dulo-03-6C63FF?style=for-the-badge)
![Unidade 09](https://img.shields.io/badge/Unidade-09%20(AP3)-0078D4?style=for-the-badge)
![Excel](https://img.shields.io/badge/Excel-217346?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-4%20Regras%20Priorizadas-brightgreen?style=for-the-badge)

* **Módulo:** Módulo 03 — Unidade 09 (Projeto Prático Final · AP3)
* **Pasta de referência:** `07_arvore_regras/`
* **Base de dados:** Datatran PRF 2025 (`72.529` acidentes; `5.210` fatais — taxa global de `7,18%`)
* **Entregáveis:**
  * `M9_AP3_Revisao_das_Regras_PRF_2025.docx` — Documento executivo com a tabela final de regras priorizadas, interpretação gerencial e auditoria das 14 folhas originais.
  * `regras_priorizadas.xlsx` — Planilha estruturada em 3 abas (`Regras_Priorizadas`, `Interpretacao_Gerencial` e `Revisao_14_Regras`).

Esta atividade realiza a **revisão crítica e priorização final das 14 regras** extraídas da Árvore de Decisão (`max_depth = 4`), consolidando **4 regras principais não sobrepostas (`R1` a `R4`)** que concentram **`7,41%` de todos os acidentes** (`5.377` registros) e **`36,7%` de todos os acidentes fatais** (`1.910` ocorrências) registrados nas rodovias federais em 2025.

---

## 🎯 Critérios de Seleção Aplicados

Os critérios abaixo foram definidos antes da leitura do ranking para garantir robustez estatística e utilidade prática:
* **Cobertura mínima:** `>= 1%` da base (≈ `725` acidentes).
* **Força relativa:** `Lift >= 3`.
* **Estabilidade:** Consistência do Lift no conjunto de teste.
* **Clareza gerencial:** Condição compreensível e acionável (agrupando folhas irmãs frágeis ou cortes artificiais em seus nós pai).

---

## 📊 1. Tabela Final de Regras Priorizadas (`R1` a `R4`)

| # | Regra (`SE ... ENTÃO proporção fatal alta`) | Registros | Fatais | Cobertura | Confiança (IC 95%) | Lift | Lift no Teste | % dos Fatais |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **R1** | Colisão frontal E trecho rural E transitar na contramão | `1.117` | `520` | `1,54%` | `46,6%` (`43,6–49,5`) | `6,48` | `6,43` | `10,0%` |
| **R2** | Atropelamento de pedestre E fora do pleno dia E trecho rural | `885` | `409` | `1,22%` | `46,2%` (`43,0–49,5`) | `6,43` | `6,40` | `7,9%` |
| **R3** | Colisão frontal E trecho rural E outra causa registrada | `2.242` | `660` | `3,09%` | `29,4%` (`27,6–31,4`) | `4,10` | `3,90` | `12,7%` |
| **R4** | Atropelamento de pedestre E fora do pleno dia E trecho urbano | `1.133` | `321` | `1,56%` | `28,3%` (`25,8–31,0`) | `3,94` | `4,03` | `6,2%` |
| **—** | **Conjunto das 4 regras** | **`5.377`** | **`1.910`** | **`7,41%`** | **`35,5%`** | **`4,95`** | **`4,86`** | **`36,7%`** |

> **Nota estatística (IC 95% — método de Wilson):** Os intervalos de confiança de `R1` (`43,6%–49,5%`) e `R2` (`43,0%–49,5%`) quase coincidem; portanto, as duas regras devem ser tratadas como **tecnicamente empatadas** no topo do risco relativo.

---

## 💼 2. Interpretação Gerencial e Registro Obrigatório

| # | O que dizer ao gestor | O que avaliar | Limitação |
| :---: | :--- | :--- | :--- |
| **R1** | Quando um veículo na contramão resulta em colisão frontal em trecho rural, **47 em cada 100** acidentes têm morte, contra 7 em cada 100 no geral. | Separação de fluxos, sinalização de ultrapassagem e fiscalização nos trechos com repetição. | A causa é atribuída após a apuração (*ex-post*). |
| **R2** | Em trecho rural e fora do pleno dia, **46 em cada 100** atropelamentos de pedestre têm morte. | Travessias, iluminação e velocidade perto de povoados. | A base não informa iluminação nem velocidade. |
| **R3** | Mesmo sem contramão registrada, **29 em cada 100** colisões frontais em trecho rural têm morte. É a regra com mais casos fatais (`660`). | Mesmas medidas da `R1`, começando pelos trechos com maior volume. | `'Outra causa'` reúne situações diferentes. |
| **R4** | No trecho urbano, **28 em cada 100** atropelamentos fora do pleno dia têm morte: menos que no rural, mas quase quatro vezes a média. | Passarelas, iluminação e acessos urbanos às rodovias. | `'Urbano'` é a classificação do trecho na ocorrência. |

> **Registro obrigatório:** As regras descrevem **associação** nos acidentes registrados em 2025. Elas não provam que uma condição causa mortes, nem medem a probabilidade de um acidente ocorrer.

---

## 🔍 3. Auditoria Completa das 14 Regras Originais da Árvore

| # | Regra Original (Folha da Árvore) | Registros | Cobertura | Lift | Sinal | Decisão |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **1** | Frontal, rural, contramão, plena noite | `535` | `0,74%` | `6,77` | Frágil | Reunir com a 3 → **`R1`** |
| **2** | Atropelamento, fora do pleno dia, rural | `885` | `1,22%` | `6,43` | Forte | **`R2`** |
| **3** | Frontal, rural, contramão, fora da plena noite | `582` | `0,80%` | `6,22` | Frágil | Reunir com a 1 → **`R1`** |
| **4** | Frontal, rural, sem contramão, fora das `18h–20h` | `1.722` | `2,37%` | `4,33` | Forte | Reunir com a 6 → **`R3`** |
| **5** | Atropelamento, fora do pleno dia, urbano | `1.133` | `1,56%` | `3,94` | Forte | **`R4`** |
| **6** | Frontal, rural, sem contramão, `18h–20h` | `520` | `0,72%` | `3,32` | Frágil | Reunir com a 4 → **`R3`** |
| **7** | Frontal, urbano, contramão | `509` | `0,70%` | `2,90` | Frágil | Não priorizar; acompanhar |
| **8** | Atropelamento, pleno dia, pista dupla | `510` | `0,70%` | `2,43` | Frágil | Não priorizar; acompanhar |
| **9** | Atropelamento, pleno dia, outras pistas | `529` | `0,73%` | `2,18` | Frágil | Não priorizar; acompanhar |
| **10** | Frontal, urbano, sem contramão | `871` | `1,20%` | `1,76` | Moderada | Não priorizar: Lift abaixo de 3 |
| **11** | Rural, pista simples, demais tipos | `20.092` | `27,70%` | `1,01` | Sem força | Descartar: igual à média |
| **12** | Urbano, plena noite, demais tipos | `8.704` | `12,00%` | `0,56` | Abaixo da média | Descartar como prioridade |
| **13** | Rural, pista dupla ou múltipla, demais tipos | `16.757` | `23,10%` | `0,53` | Abaixo da média | Descartar como prioridade |
| **14** | Urbano, fora da plena noite, demais tipos | `19.180` | `26,44%` | `0,34` | Abaixo da média | Descartar como prioridade |

---

## 📂 Estrutura da Planilha (`regras_priorizadas.xlsx`)

* **`Regras_Priorizadas`:** Tabela consolidada de `R1` a `R4` + linha de totalização do conjunto (`5.377` registros; `1.910` fatais; `36,7%` de todos os fatais).
* **`Interpretacao_Gerencial`:** Tradução executiva, ações a avaliar e limitações metodológicas de cada regra.
* **`Revisao_14_Regras`:** Auditoria completa das 14 folhas originais da árvore, com classificação de sinal e decisão de agrupamento ou descarte.

---

## 👤 Autor

* **Alexandre de Souza Barbosa** — Módulo 03 / Unidade 09 (PRF 2025).
````[cite: 63]
