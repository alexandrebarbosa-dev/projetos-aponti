# 🏁 Unidade 09: Projeto Prático Final — Integração, Auditoria e Defesa (PRF 2025)

![Módulo 03](https://img.shields.io/badge/M%C3%B3dulo-03-6C63FF?style=for-the-badge)
![Unidade 09](https://img.shields.io/badge/Unidade-09-0078D4?style=for-the-badge)
![CRISP-DM](https://img.shields.io/badge/Metodologia-CRISP--DM-217346?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge)
![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-brightgreen?style=for-the-badge)

* **Trilha:** Data Analytics com Dados Abertos da PRF — Módulo 03
* **Repositório consolidado:** `projeto_prf_2025_grupo01/`
* **Base de referência:** Datatran PRF 2025 (`72.529` acidentes; `5.210` fatais; `6.043` mortos — taxa global de `7,18%`)
* **Foco:** Auditar todos os artefatos do projeto ao longo do CRISP-DM, certificar a integridade das bases sem *data leakage*, priorizar as regras explicáveis finais, empacotar a entrega reprodutível (`.zip`) e estruturar a apresentação executiva de defesa.

Esta pasta reúne as **cinco atividades da Unidade 09**, que encerram a trilha de Data Analytics com a entrega integrada, validada e defensável do projeto **Acidentes nas Rodovias Federais do Brasil — 2025**.

---

## 📂 Estrutura da Pasta (Entregas da Unidade 09)

```text
unidade-09/
├── atividade-01/
│   ├── Checklist_Inventario_PRF_2025.docx                        # Inventário e auditoria dos 13 artefatos do projeto
│   └── README.md
├── atividade-02/
│   ├── M9_AP2_Auditoria_das_Bases_PRF_2025.docx                  # Quadro de verificação e prova empírica de data leakage
│   ├── auditoria_bases_prf_2025.py                               # Script automatizado de validação (assert)
│   ├── Script_de_Validação_PRF_2025.ipynb                        # Notebook de verificação interativa (Colab)
│   └── README.md
├── atividade-03/
│   ├── M9_AP3_Revisao_das_Regras_PRF_2025.docx                   # Revisão crítica das 14 folhas e 4 regras priorizadas
│   ├── regras_priorizadas.xlsx                                   # Planilha em 3 abas (R1–R4, gestão e auditoria)
│   └── README.md
├── atividade-04/
│   ├── M9_AP4_Guia_Fechamento_e_Apresentacao_PRF_2025.docx       # Guia de fechamento, checklist de 12 itens e validação BI
│   ├── Projeto_Final_PRF_2025.zip                                # Pacote final completo compactado e reprodutível
│   └── README.md
├── atividade-05/
│   ├── apresentacao_prf_2025.pdf                                 # Apresentação executiva final (10 slides · ~10 min)
│   └── README.md
└── README.md                                                     # Documentação geral da Unidade 09
```

---

## 🗺️ Resumo das Atividades Entregues

### 1. Atividade 01 — Inventário e Auditoria de Artefatos (`Checklist_Inventario_PRF_2025.docx`)
* **Escopo:** Mapeamento completo dos **13 artefatos essenciais** do repositório `projeto_prf_2025_grupo01/` ao longo das fases do CRISP-DM.
* **Diagnóstico inicial:** Identificação do estado de maturidade (`6` completos, `5` incompletos e `2` ausentes) e definição de um **plano de ação priorizado** para regularizar scripts SQL/Python, bases tratadas, dashboard em Power BI, relatório gerencial e apresentação executiva.

### 2. Atividade 02 — Auditoria das Bases e Verificação de Vazamento (`M9_AP2_Auditoria_das_Bases_PRF_2025.docx` · `auditoria_bases_prf_2025.py`)
* **Escopo:** Validação automatizada entre a **Base Analítica** (`base_analitica_prf_2025.csv` — `72.529 × 39`) e a **Base Modelável** (`base_modelavel_prf_2025.csv` — `72.529 × 14`, sendo `13` explicativas + alvo).
* **Controles certificados:**
  * `0` IDs duplicados, `0` violações da regra do alvo (`mortos >= 1`) e correção da leitura decimal em `km` (`decimal=","`, eliminando `26.675` nulos).
  * Exclusão integral das **11 variáveis proibidas** por *data leakage* (`mortos`, `feridos`, `feridos_leves`, `feridos_graves`, `ilesos`, `ignorados`, `pessoas`, `total_vitimas`, `indice_gravidade`, `acidente_grave` e `classificacao_acidente`).
  * **Prova empírica no teste (`21.759` acidentes):** A árvore correta atinge `AUC = 0,742` (`Recall 71,7%`, `Precisão 13,4%`), enquanto a inclusão de `classificacao_acidente` infla artificialmente para `AUC = 1,000` (`100%` / `100%`).

### 3. Atividade 03 — Revisão das Regras Explicáveis (`M9_AP3_Revisao_das_Regras_PRF_2025.docx` · `regras_priorizadas.xlsx`)
* **Escopo:** Auditoria das **14 folhas originais** da Árvore de Decisão (`max_depth=4`, `balanced`, `random_state=42`) aplicando critérios prévios de seleção (**Cobertura ≥ 1%**, **Lift ≥ 3**, estabilidade no teste e clareza gerencial).
* **Consolidação final:** Agrupamento de folhas irmãs frágeis em **4 regras priorizadas não sobrepostas (`R1` a `R4`)** que, juntas, representam **`7,41%` dos acidentes (`5.377`)** e concentram **`36,7%` de todos os acidentes fatais (`1.910`)** — Confiança conjunta de `35,5%` e Lift de `4,95` (`4,86` no teste).

| # | Regra Priorizada (`SE ... ENTÃO proporção fatal alta`) | Registros | Fatais | Cobertura | Confiança (IC 95%) | Lift | Lift Teste | % dos Fatais |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **R1** | Colisão frontal E trecho rural E transitar na contramão | `1.117` | `520` | `1,54%` | `46,6%` (`43,6–49,5`) | `6,48` | `6,43` | `10,0%` |
| **R2** | Atropelamento de pedestre E fora do pleno dia E trecho rural | `885` | `409` | `1,22%` | `46,2%` (`43,0–49,5`) | `6,43` | `6,40` | `7,9%` |
| **R3** | Colisão frontal E trecho rural E outra causa registrada | `2.242` | `660` | `3,09%` | `29,4%` (`27,6–31,4`) | `4,10` | `3,90` | `12,7%` |
| **R4** | Atropelamento de pedestre E fora do pleno dia E trecho urbano | `1.133` | `321` | `1,56%` | `28,3%` (`25,8–31,0`) | `3,94` | `4,03` | `6,2%` |
| **—** | **Conjunto das 4 regras** | **`5.377`** | **`1.910`** | **`7,41%`** | **`35,5%`** | **`4,95`** | **`4,86`** | **`36,7%`** |

### 4. Atividade 04 — Fechamento, Validação e Pacote Compactado (`M9_AP4_Guia_Fechamento_e_Apresentacao_PRF_2025.docx` · `.zip`)
* **Escopo:** Consolidação do **Projeto Final Completo Compactado (`.zip`)**, seguindo cronograma de fechamento de 90 minutos e **checklist final de 12 itens com prova objetiva** (do plano analítico inicial ao README reprodutível).
* **Reconciliação do Dashboard (Power BI):** Validação cruzada de 7 recortes obrigatórios de referência (`Sem filtro`: `72.529` / `7,18%`; `MG`: `9.570` / `6,76%`; `MA`: `1.262` / `18,70%`; `Colisão frontal`: `4.739` / `29,46%`; `Atropelamento de pedestre`: `3.057` / `29,51%`; `Plena noite`: `24.781` / `10,18%`; `maio`: `6.096` / `8,27%`).

### 5. Atividade 05 — Apresentação de Defesa e Resultados (`apresentacao_prf_2025.pdf`)
* **Escopo:** Deck executivo ilustrativo de **10 slides (~10 minutos)** estruturado na narrativa **problema → dados → método → achados → recomendações → limites**, integrando gráficos da EDA, prova visual de *data leakage*, validação do Power BI e diagrama das regras `R1` a `R4`.
* **Defesa técnica:** Preparo objetivo para questionamentos da banca sobre causalidade vs. associação, precisão da árvore explicável (`~13%`), exclusão de variáveis pós-evento, interpretação territorial (Maranhão vs. fluxo de veículos), critério de cobertura mínima (`1%`) e próximos passos analíticos.

---

## ⚠️ Registro Metodológico Obrigatório

* **Associação não é causalidade:** Todos os resultados — da EDA ao Dashboard e às 4 regras priorizadas — expressam **associações estatísticas** nos acidentes registrados pela PRF em 2025.
* **Limites da base:** A ausência de dados de exposição (fluxo de veículos por trecho), velocidade praticada, iluminação real e tempo de atendimento médico impede afirmações causais diretas ou comparações absolutas de risco entre rodovias e estados.
* **Natureza *ex-post*:** Variáveis como `causa_acidente` são atribuídas após a apuração da ocorrência e devem ser interpretadas com cautela gerencial.

---

## ✅ Checklist de Encerramento da Unidade 09

* [x] Inventário dos 13 artefatos auditado e plano de fechamento documentado (AP1).
* [x] Bases analítica e modelável validadas automaticamente sem *data leakage* (AP2).
* [x] 14 regras originais revisadas e consolidadas em 4 regras priorizadas `R1`–`R4` com IC 95% (AP3).
* [x] Pacote final compactado (`.zip`) reconciliado com os valores de referência do Power BI (AP4).
* [x] Apresentação executiva de defesa (10 slides) produzida e alinhada aos números finais (AP5).

---

## 👤 Autor

* **Alexandre de Souza Barbosa** — Módulo 03 / Unidade 09 (Projeto Prático Final — PRF 2025).
````[cite: 38, 39, 40, 41, 42, 43]
