# Análise Exploratória de Dados (EDA): Acidentes nas Rodovias Federais do Brasil — 2025

As atividades de 1 a 5 deste repositório documentam a construção e os resultados do **Relatório Analítico de Análise Exploratória de Dados (EDA)** referente aos acidentes rodoviários registrados pela Polícia Rodoviária Federal (PRF) no ano de 2025. O estudo foi elaborado por **Alexandre Barbosa** para a **Aponti**[cite: 1].

## 📌 Contexto do Projeto PRF 2025

O objetivo principal do projeto é investigar os padrões associados à **ocorrência** (volume) e à **fatalidade** (gravidade relativa) dos acidentes nas rodovias federais brasileiras[cite: 1]. 

* **Base de dados:** Registros oficiais da Polícia Rodoviária Federal (PRF)[cite: 1].
* **Período analisado:** 1º de janeiro a 31 de dezembro de 2025[cite: 1].
* **Volume de registros:** 72.529 acidentes analisados[cite: 1].
* **Variável-alvo (`acidente_fatal`):** Indicador binário construído para identificar ocorrências com pelo menos uma morte (`1` quando `mortos >= 1`, e `0` caso contrário)[cite: 1].

### Panorama Global (Baseline)
Para todas as comparações do projeto, utilizou-se a taxa global de fatalidade como referência:
* **Total de acidentes:** 72.529[cite: 1]
* **Acidentes fatais:** 5.210 (**7,18%** — taxa de referência)[cite: 1]
* **Total de pessoas mortas:** 6.043[cite: 1]
* **Total de feridos:** 83.550 (sendo 20.018 graves)[cite: 1]

---

## 🛠️ Passo a Passo da Construção do Relatório

A construção do relatório seguiu um roteiro estruturado em 7 etapas analíticas, garantindo rigor metodológico e clareza na distinção entre **onde há mais acidentes (volume)** e **onde os acidentes são mais graves (proporção fatal)**[cite: 1]:

### 1. Preparação e Tratamento dos Dados
* **Tratamento de ausentes:** Valores categóricos ausentes foram preenchidos com a categoria `Ignorado`, preservando os registros na base analítica[cite: 1].
* **Criação do alvo:** Engenharia da variável `acidente_fatal` (`mortos >= 1`)[cite: 1].
* **Estabilidade estatística:** Aplicação de limiares mínimos de volume (principalmente 30 ou 100 ocorrências) nos rankings e cruzamentos para evitar distorções de percentuais calculados sobre amostras muito pequenas[cite: 1].

### 2. Estatística Descritiva e Indicadores Globais
* Cálculo de medidas de tendência central (média e mediana), dispersão e assimetria das variáveis quantitativas (`pessoas`, `mortos`, `feridos_leves`, `feridos_graves`, `ilesos`, `feridos`, `veiculos`, `km`)[cite: 1].
* **Decisão metodológica:** A identificação de forte assimetria positiva (cauda longa à direita — ex.: `ilesos` com 14,44 e `pessoas` com 11,79) e a presença de valores extremos mostraram que a média isolada não representa bem o fenômeno. Por isso, todo o relatório foi estruturado exibindo sempre **volume absoluto + proporção fatal**[cite: 1].

### 3. Rankings e Distribuição Espacial/Categórica
Análise comparativa entre líderes em volume absoluto e líderes em letalidade relativa em cinco recortes:
* **Por UF e Região:** Comparação do volume nacional versus taxa de fatalidade estadual/regional[cite: 1].
* **Por Tipo de Acidente:** Identificação das configurações mais letais (filtro mínimo de 100 registros)[cite: 1].
* **Por Causa do Acidente:** Mapeamento das causas registradas com maior proporção de mortes (filtro mínimo de 100 registros)[cite: 1].
* **Por Rodovia (BR):** Separação entre as rodovias de maior volume (ex.: BR-101, BR-116) e as de maior proporção fatal (ex.: BR-423), destacando rodovias críticas que combinam alto volume e taxa acima da média global (ex.: BR-153, BR-262)[cite: 1].

### 4. Séries Temporais
Avaliação da evolução dos acidentes e da taxa de fatalidade ao longo do tempo, sempre com a linha tracejada da taxa global (7,18%) como referência[cite: 1]:
* **Série Mensal:** Tendência de crescimento de volume ao longo de 2025 (de 5.528 em jan para 6.788 em dez), contrastando com a estabilidade relativa da taxa fatal (entre 6% e 8%)[cite: 1].
* **Dia da Semana e Hora do Dia:** Identificação de picos de volume nos horários comerciais (7h e 18h) versus picos de letalidade nos fins de semana e na madrugada (2h às 5h)[cite: 1].

### 5. Análise Bivariada (Associação com a Variável-Alvo)
Cruzamento direto da variável-alvo (`acidente_fatal`) com dimensões específicas:
* **Temporais:** Fase do dia, dia da semana e hora[cite: 1].
* **Condições do Acidente:** Tipo de acidente e condição meteorológica[cite: 1].
* **Contextuais:** Uso do solo (área rural vs. urbana), condição meteorológica × fase do dia e dia da semana × fase do dia[cite: 1].
* **Estruturais:** Tipo de pista (simples, dupla, múltipla), sentido da via e traçado da via[cite: 1].

### 6. Combinações de Fatores e Correlação
Análise multivariada e de interação para entender como fatores se potencializam:
* **`fase_dia` × `tipo_pista`:** Avaliação do risco combinado de baixa luminosidade em pistas sem separação física[cite: 1].
* **`fase_dia` × `tipo_acidente`:** Distinção entre acidentes letais em qualquer horário (ex.: colisão frontal) e aqueles fortemente sensíveis à luminosidade (ex.: atropelamento de pedestre)[cite: 1].
* **`causa_acidente` × `tipo_acidente`:** Uso de *heatmaps* e gráficos comparativos para demonstrar que a mesma causa gera fatalidades distintas dependendo da dinâmica do impacto[cite: 1].
* **Matriz de Correlação de Pearson:** Verificação das relações lineares entre variáveis numéricas e o alvo, identificando redundâncias estruturais (como `mortos` × `acidente_fatal`, $r = 0,88$)[cite: 1].

### 7. Síntese, Hipóteses e Limitações
Consolidação dos achados no formato estruturado:
> **Achado → Evidência → Comparação com a taxa global → Hipótese (a investigar) → Limitação**[cite: 1]

---

## 💡 Principais Achados

O achado central do estudo é a **dissociação entre quantidade absoluta de acidentes e gravidade relativa**[cite: 1]:

1. **Território:** MG lidera em volume (9.570 acidentes; 6,76% fatais), mas MA (18,70%), PA (17,28%) e RR (16,20%) lideram em proporção fatal. Regionalmente, Sudeste e Sul concentram mais da metade das ocorrências (com letalidade < 6%), enquanto Norte (11,12%) e Nordeste (10,46%) têm as maiores taxas[cite: 1].
2. **Rodovias:** BR-101 (13.014; 5,24%) e BR-116 (11.021; 5,79%) somam 33,14% dos acidentes, mas ficam abaixo da taxa global. Já a BR-423 (183; 21,86%) tem mais de 4x a letalidade da BR-101[cite: 1].
3. **Tempo:** Horários de pico (18h com 5.398 ocorrências e 7,04% fatais) diferem dos horários mais letais (madrugada de 2h às 5h, superando 12%, com pico às 3h em 13,70%). As 19h representam um ponto crítico de encontro entre alto volume (4.646) e alta letalidade (9,69%)[cite: 1].
4. **Tipo de acidente:** Colisão traseira tem o maior volume (14.360; 4,31%), mas **Atropelamento de Pedestre (29,51%)** e **Colisão Frontal (29,46%)** apresentam taxas mais de 4x acima da média nacional[cite: 1].
5. **Infraestrutura e ambiente:** Áreas rurais (9,11%) têm quase o dobro da letalidade urbana (4,62%). Pistas simples (9,86%) têm cerca de 2x a taxa de pistas duplas (4,88%), saltando para **14,64%** no Amanhecer e **13,15%** na Plena Noite[cite: 1].
6. **Interação crítica:** A letalidade do atropelamento de pedestre salta de **16,55%** (Pleno dia) para **46,81%** (Amanhecer), enquanto a colisão frontal se mantém alta em todas as fases (27,07% a 35,59%)[cite: 1].

---

## ⚠️ Limitações e Boas Práticas de Leitura

* **Ausência de denominador de exposição:** A base não contempla volume de tráfego (VDM) nem extensão da malha por trecho/BR, impedindo o cálculo de risco por veículo-km percorrido[cite: 1].
* **Associação vs. Causalidade:** Trata-se de uma análise descritiva e associativa; os cruzamentos geram hipóteses e não comprovam causalidade isolada[cite: 1].
* **Subjetividade de registro:** Campos como `causa_acidente` e `tipo_acidente` dependem do preenchimento da ocorrência no local[cite: 1].
* **Atenção ao volume:** Evite tirar conclusões robustas apenas a partir de percentuais em categorias com poucos registros[cite: 1].

---

## 👤 Autor

* **Alexandre Barbosa** — Relatório Analítico elaborado para **Aponti**[cite: 1].
