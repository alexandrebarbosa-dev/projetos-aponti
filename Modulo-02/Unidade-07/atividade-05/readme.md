# 🔄 Atividade Prática 5: Comparar Árvore com Análise Exploratória (EDA vs. Regras) — PRF 2025

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge)
![Status](https://img.shields.io/badge/Entrega-Atividade--5.ipynb-brightgreen?style=for-the-badge)

* **Trilha:** Data Analytics com Dados Abertos da PRF — Módulo 7 (Árvore de Decisão Explicável, Lift e Cobertura)
* **Base de dados:** Acidentes em rodovias federais brasileiras — 2025 (`dados_prf.csv` — `72.529` acidentes; `5.210` fatais; taxa global de `7,18%`)
* **Entregável:** `Atividade-5.ipynb` (notebook autossuficiente, com reprodutibilidade garantida via `random_state = 42`)

Esta atividade confronta os achados da **Análise Exploratória de Dados (EDA — Módulo 5)** com as **regras extraídas da Árvore de Decisão `v3` (Atividade 4)**. Quando um padrão aparece nos dois caminhos, ganha robustez interpretativa; quando surge apenas em um deles, é tratado com cautela e registrado como hipótese para investigação futura.

---

## 🎯 Por que Comparar EDA e Árvore de Decisão?

| Abordagem | O que observa | Papel na análise |
| :--- | :--- | :--- |
| **EDA (Módulo 5)** | Variáveis isoladas e cruzamentos bivariados | Identifica frequência e proporção fatal por categoria individual. |
| **Árvore de Decisão (Módulo 7)** | Combinações simultâneas de condições (ex.: tipo + uso do solo + fase do dia) | Revela interações que potencializam ou diluem o risco relativo (Lift). |

---

## 🛠️ Passo a Passo Executado no Notebook

1. **Preparação comum e pré-requisitos (`Fase 0` + `Atividades 1, 2 e 4`):** Carga limpa de `dados_prf.csv`, separação de `X` e `y` sem vazamento, treinamento da árvore `v3` (`max_depth=4`, `class_weight="balanced"`) e extração das 5 regras principais com cobertura mínima ≥ `1%` (além da regra agregada `A`, nó pai das folhas 25 e 26).
2. **Recálculo dos achados da EDA (`5.1`):** Cálculo de registros, fatais, taxa de fatalidade e Lift isolado por categoria (exigindo mínimo de `500` registros) para `tipo_acidente`, `causa_acidente`, `uso_solo`, `tipo_pista`, `fase_dia`, `faixa_horaria`, `dia_semana`, `condicao_metereologica` e `uf`.
3. **Frequência das variáveis nas regras (`5.2`):** Contagem de aparições no top 5 de regras — `tipo_acidente` (5), `uso_solo` (5), `fase_dia` (2), `causa_acidente` (2) e `faixa_horaria` (1).
4. **Identificação de convergências (`5.3`):** Confronto do Lift isolado (EDA) com o Lift combinado (Árvore), cuidando para distinguir a presença da *variável* `uso_solo` (5 regras) da presença da *categoria rural* (regras 1, 2 e 5).
5. **Identificação de novidades e divergências (`5.4`):** Destaque para os saltos de gravidade nas combinações da árvore e mapeamento de categorias fortes na EDA que não entraram nas 5 regras principais (`uf`, `br_formatada`, `condicao_metereologica` e `dia_semana`).
6. **Construção do quadro comparativo (`5.5`) e síntese rigorosa (`5.6`):** Consolidação em 4 colunas distinguindo explicitamente **associação**, **hipótese** e **causalidade**.

---

## 📋 Quadro Comparativo: EDA vs. Regras da Árvore (Produto Esperado)

| Achado da EDA | Regra da Árvore Relacionada | Interpretação Conjunta | Cautela Metodológica |
| :--- | :--- | :--- | :--- |
| **Atropelamento de pedestre:** `29,5%` (Lift `4,11`) | Regra 1, rural (Lift `6,43`) e Regra 3, urbana (Lift `3,94`), ambas fora do pleno dia | **Convergência:** proporção alta nos dois métodos, e ainda maior na combinação com trecho rural fora do pleno dia. | Associação. Visibilidade e velocidade não estão na base: são hipóteses. |
| **Colisão frontal:** `29,5%` (Lift `4,10`) | Regra 2, rural (Lift `4,33`), Regra 4, urbana (Lift `1,76`) e Regra A, rural + contramão (Lift `6,48`) | **Convergência:** a proporção de fatais é maior em trecho rural, sobretudo com contramão registrada. | Associação. A causa é registrada após a apuração; a exclusão `18h-20h` da regra 2 tem pouco valor gerencial. |
| **Trecho rural:** `9,1%` (Lift `1,27`); **urbano:** `4,6%` (Lift `0,64`) | Rural nas regras 1, 2 e 5; urbano nas regras 3 e 4 | **Convergência:** para o mesmo tipo de acidente, as regras rurais têm Lift maior que as urbanas. | Velocidade e tempo de socorro são hipóteses. Rural sozinho não basta: a regra 5 tem Lift próximo de 1. |
| **Plena noite:** `10,2%` (Lift `1,42`); **pleno dia:** `5,1%` (Lift `0,71`) | Regras 1 e 3 (`fase_dia ≠ PLENO DIA`) | **Convergência parcial:** fora do pleno dia, o atropelamento está associado a maior proporção de fatais. | `'Fora do pleno dia'` inclui amanhecer e anoitecer, não só a noite. Associação, não causa. |
| **Pista simples:** `9,9%` (Lift `1,37`) | Regra 5: rural + pista simples + demais tipos (Lift `1,01`; `27,7%` da base) | **Divergência parcial:** sem colisão frontal e atropelamento, o grupo fica praticamente na média nacional. | Frequência não é risco: muitos acidentes, proporção de fatais média. |
| **MA:** `18,7%` (Lift `2,60`); **neblina:** `10,8%` (Lift `1,51`); **domingo:** `8,9%` (Lift `1,23`) | Nenhuma: `UF`, `BR`, clima e dia da semana não entram nas regras | **Divergência:** o padrão aparece apenas na EDA. | Hipótese a investigar. A árvore é rasa (4 níveis); não entrar nela não prova ausência de associação. |

---

## 🧭 Respostas às Perguntas-Guia

* **O que apareceu na EDA?** Alto risco isolado em *Atropelamento de Pedestre* (`29,5%`), *Colisão Frontal* (`29,5%`), trecho rural (`9,1%`), *Plena Noite* (`10,2%`), pista simples (`9,9%`), além de recortes territoriais, climáticos e de fim de semana (`MA` `18,7%`, `PA` `17,3%`, `BR-222` `18,2%`, `BR-010` `17,0%`, `Nevoeiro/Neblina` `10,8%` e `Domingo` `8,9%`).
* **O que apareceu na árvore?** Combinações hierárquicas dominadas por `tipo_acidente` e `uso_solo`, refinadas por `fase_dia`, `causa_acidente`, `tipo_pista` e `faixa_horaria`.
* **Quais padrões se repetem (convergências)?** *Atropelamento de pedestre*, *colisão frontal*, *trecho rural* e *períodos fora do pleno dia* aparecem com força nos dois métodos.
* **Quais padrões são novos?** A árvore quantifica o salto de gravidade das **combinações**: o atropelamento de pedestre sobe de `29,5%` (EDA isolada) para **`46,2%`** (Lift `6,43`) quando ocorre fora do pleno dia em trecho rural; já a colisão frontal em trecho rural com contramão (Regra `A`) chega a Lift **`6,48`**.
* **Quais padrões parecem frágeis ou exigem cautela?**
  * A exclusão de `faixa_horaria ≠ 18H-20H` na Regra 2 (pouco valor gerencial prático).
  * A Regra 5 (pista simples + rural + demais tipos), que tem enorme volume (`27,7%` da base), mas Lift `1,01` (risco médio).
  * Fatores que ficaram fora da árvore (`UF`, `BR`, clima e dia da semana), cuja ausência pode refletir apenas a profundidade limitada da árvore (4 níveis) ou sobreposição com `tipo_acidente` e `uso_solo`.

---

## 🗣️ Rigor Linguístico na Síntese

| Nível | O que é | Exemplo adequado |
| :--- | :--- | :--- |
| **Associação** | O que os dados efetivamente mostram | *"Os dados indicam associação entre estes fatores e maior proporção de acidentes fatais."* |
| **Hipótese** | Explicação plausível, ainda não testada | Velocidade maior em trecho rural; pouca visibilidade à noite; maior tempo de socorro. |
| **Causalidade** | **Não pode ser afirmada** | Evitar: *"este fator causa mortes"*. |

> **Síntese final:** EDA e árvore convergem para colisão frontal e atropelamento de pedestre, com proporção de fatais ainda maior em trecho rural. No atropelamento, a proporção também é maior fora do pleno dia. A árvore acrescenta as combinações: Lift de `6,43` na Regra 1 e de `6,48` na Regra agregada `A`. `UF`/`BR`, neblina e domingo aparecem apenas na EDA e merecem investigação adicional. Tudo isso é **associação**; explicações como velocidade, visibilidade e tempo de socorro permanecem como **hipóteses**.

---

## ✅ Conferência Automática de Reprodutibilidade

A última célula do notebook valida automaticamente a aderência ao roteiro:

```python
assert [round(v, 2) for v in top5["lift"]] == [6.43, 4.33, 3.94, 1.76, 1.01]
assert round(taxa_por_categoria("tipo_acidente").loc["ATROPELAMENTO DE PEDESTRE", "taxa"], 3) == 0.295
assert round(taxa_por_categoria("uso_solo").loc["NÃO", "taxa"], 3) == 0.091
assert quadro.shape == (6, 4) and round(lift_A, 2) == 6.48
assert rural == [1, 2, 5]
```

---

## 🚀 Como Executar

1. Mantenha `dados_prf.csv` na mesma pasta de `Atividade-5.ipynb` (ou ajuste `CANDIDATOS` na célula de configuração).
2. Abra o notebook no **Google Colab** ou **Jupyter Notebook**.
3. Execute todas as células em ordem para recalcular os indicadores da EDA, confrontar com as regras da árvore `v3`, exibir o quadro comparativo e validar a célula de conferência automática.
