# 🗂️ Atividade 2: Montar o Esqueleto do Relatório — PRF 2025

![Storytelling Analítico](https://img.shields.io/badge/Storytelling-Anal%C3%ADtico-0078D4?style=for-the-badge)
![PRF 2025](https://img.shields.io/badge/Base-PRF%202025-217346?style=for-the-badge)
![Status](https://img.shields.io/badge/Entrega-Conclu%C3%ADda-brightgreen?style=for-the-badge)

* **Módulo:** Módulo 03 — Unidade 08 (Relatório e Storytelling Analítico)
* **Tema:** Acidentes nas Rodovias Federais do Brasil — 2025 (`72.529` acidentes; `5.210` fatais; `6.043` mortos; taxa global = `7,18%`)
* **Entregável:** `Sumário Comentado do Relatório PRF 2025.docx`
* **Tempo estimado:** 35–40 minutos

Esta atividade documenta o **esqueleto estrutural (sumário comentado)** do relatório analítico final antes da redação completa, definindo previamente o objetivo, as evidências visuais/tabulares e a mensagem central de cada seção para evitar que o texto seja escrito sem direção analítica.

---

## 🎯 Objetivos, Instruções e Critério de Qualidade

1. Criar o **sumário do relatório** em sequência lógica.
2. Definir o **objetivo** de cada seção.
3. Escolher os **indicadores, gráficos e tabelas** que sustentam cada parte.
4. Selecionar pelo menos **uma regra explicativa da árvore de decisão**.
5. Redigir a **mensagem principal** de cada seção.

* **Critério de qualidade:** Coerência com a pergunta central, sequência lógica e seleção criteriosa de evidências.

---

## 📋 Estrutura do Sumário Comentado (6 Seções)

### 1. Sumário Executivo
* **Objetivo:** Apresentar rapidamente a pergunta central do projeto, a dimensão da base analisada e o principal achado estratégico para quem não lerá o relatório completo.
* **Evidências selecionadas:** Cartões de KPI (`72.529` acidentes, `5.210` fatais, `6.043` mortos e taxa global de `7,18%`) e quadro-síntese comparando os 3 principais recortes de volume vs. os 3 principais de letalidade relativa.
* **Mensagem principal:** O maior volume de ocorrências nas rodovias federais não coincide com a maior proporção de mortes; decisões de segurança viária baseadas apenas em *"onde há mais acidentes"* deixam de fora os cenários de maior risco relativo à vida.

---

### 2. Contexto, Base de Dados e Metodologia
* **Objetivo:** Estabelecer transparência sobre a origem dos dados, a criação da variável-alvo (`acidente_fatal`), os critérios de filtragem (cobertura mínima de `1%` na árvore; mínimos de `100`/`500` registros na EDA) e os limites da análise.
* **Evidências selecionadas:** Tabela de dicionário das variáveis selecionadas vs. variáveis proibidas (*data leakage*, como `mortos` e `classificacao_acidente`), fluxograma de limpeza (`0` duplicidades, nulos como `IGNORADO`, criação de `faixa_horaria` e `tracado_principal`) e nota metodológica sobre os parâmetros da árvore (`max_depth=4`, `min_samples_leaf=300`, `class_weight="balanced"`).
* **Mensagem principal:** Todos os resultados do relatório expressam associação estatística dentro de uma base observacional de acidentes registrados, sem variáveis de exposição (fluxo de veículos) ou velocidade praticada.

---

### 3. Panorama da EDA: Volume vs. Gravidade Relativa
* **Objetivo:** Demonstrar descritivamente como a fatalidade varia entre tipos de acidente, causas, ambientes, períodos do dia e recortes territoriais, evidenciando o descompasso entre frequência e proporção fatal.
* **Evidências selecionadas:**
  * Tabela e gráfico de barras duplos: Top 10 BRs por volume vs. `% fatal` (BR-101 com `13.014` casos / `5,24%` vs. BR-423 com `183` casos / `21,86%`).
  * Gráfico de barras por `tipo_acidente` (*Colisão traseira*: `14.360` casos / `4,3%` vs. *Atropelamento de pedestre*: `29,5%` e *Colisão frontal*: `29,5%`).
  * Série temporal horária (volume vs. `% fatal`) e barras por `fase_dia` (*Pleno dia*: `5,1%` vs. *Plena noite*: `10,2%` e *Amanhecer*: `11,2%`).
  * Tabela resumida de `uso_solo` (rural: `9,1%` vs. urbano: `4,6%`) e `tipo_pista` (simples: `9,9%` vs. dupla: `4,9%`).
* **Mensagem principal:** Atropelamentos de pedestres, colisões frontais, trechos rurais, pistas simples e horários fora do pleno dia concentram as maiores taxas relativas de morte, em contraste com o alto volume diurno e de colisões traseiras.

---

### 4. Regras da Árvore de Decisão: Onde os Fatores se Combinam
* **Objetivo:** Apresentar como a árvore de decisão transforma múltiplos fatores isolados em regras *SE → ENTÃO* acionáveis, mensurando Cobertura, Confiança e Lift (base completa e conjunto de teste).
* **Evidências selecionadas:** Diagrama visual da árvore (`max_depth=4`), tabela das 5 regras principais (cobertura ≥ `1%`) + Regra agregada `A` (folhas 25 + 26) e gráfico comparando Lift completo vs. Lift no teste.
* **Regra explicativa selecionada (destaque):**
  > **Regra 1 (folha 11):** `SE tipo_acidente = ATROPELAMENTO DE PEDESTRE E fase_dia ≠ PLENO DIA E uso_solo ≠ SIM (rural)` → `885` acidentes (cobertura: `1,22%`), `409` fatais, **Confiança: `46,2%`**, **Lift: `6,43`** (Lift no teste: `6,40`).
* **Mensagem principal:** A combinação de fatores revela patamares de risco que a análise isolada não mostra: enquanto o atropelamento tem `29,5%` de fatalidade na média, em trecho rural fora do pleno dia ele alcança `46,2%` — mais de seis vezes a taxa global.

---

### 5. Convergências, Divergências e Efeito de Confusão (EDA x Árvore)
* **Objetivo:** Cruzar criticamente os achados da EDA com as regras da árvore para identificar padrões robustos, refinamentos multivariados e achados frágeis ou ausentes no modelo.
* **Evidências selecionadas:** Quadro comparativo de 4 colunas (`achado da EDA | regra da árvore relacionada | interpretação conjunta | cautela metodológica`), destacando a convergência em atropelamento/colisão frontal, o alerta da **Regra 5** (rural + pista simples + demais tipos com `27,7%` da base e Lift `1,01`) e as variáveis de alto Lift na EDA fora dos 4 níveis da árvore (`UF`, `BR`, neblina e domingo).
* **Mensagem principal:** A convergência entre os dois métodos fortalece a evidência sobre atropelamentos e colisões frontais em trecho rural; ao mesmo tempo, a Regra 5 evita o erro de tratar pista simples como fator letal uniforme para qualquer tipo de acidente.

---

### 6. Limitações, Hipóteses e Recomendações para Decisão
* **Objetivo:** Traduzir as evidências em próximos passos úteis para gestão e fiscalização, separando explicitamente o que os dados provam (associação) do que ainda precisa ser testado (hipóteses).
* **Evidências selecionadas:** Matriz de transição em 3 colunas (`O que os dados mostram [Associação] | O que pode explicar [Hipótese] | O que não pode ser afirmado [Causalidade]`) e lista priorizada de investigações adicionais (fluxo/tráfego por km, velocidade praticada, iluminação e tempo de atendimento médico).
* **Mensagem principal:** O relatório orienta a priorização de recursos para trechos e horários críticos (especialmente colisões frontais e atropelamentos rurais fora do pleno dia), mas qualquer intervenção causal depende de dados complementares de exposição e infraestrutura.

---

## 👤 Autor

* **Alexandre de Souza Barbosa** — Módulo 03 / Unidade 08 (PRF 2025).
