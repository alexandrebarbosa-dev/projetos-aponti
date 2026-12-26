# Dashboard Interativo: Fatores Associados a Acidentes Fatais nas Rodovias Federais (PRF 2025)

Esta etapa do projeto **PRF 2025** tem como foco transformar os resultados da Análise Exploratória de Dados (EDA) em uma solução de **comunicação visual interativa**, permitindo que gestores, analistas e o público em geral explorem os dados de forma dinâmica.

---

## 🎯 Problema Central

> **"Quais fatores estão associados a acidentes com vítimas fatais nas rodovias federais brasileiras?"**

A partir da base de 72.529 acidentes registrados pela Polícia Rodoviária Federal em 2025 (com 5.210 acidentes fatais e taxa global de **7,18%**), o dashboard responde a essa pergunta desmistificando a relação entre **volume absoluto** (onde ocorrem mais acidentes) e **gravidade relativa** (onde a proporção de mortes é maior).

---

## 🛠️ Stack Tecnológica e Arquitetura

* **Ferramenta Central:** **Power BI Desktop**
  * **Power Query (M):** ETL, limpeza, tratamento de nulos (padronização para `"Ignorado"`), tipagem de dados e criação da variável-alvo (`acidente_fatal`).
  * **DAX (Data Analysis Expressions):** Modelagem de métricas dinâmicas, taxas globais de referência e comparativos percentuais.
* **Extensão Opcional (Ponte Pedagógica):** **Plotly Dash (Python)**
  * Replicação de visões-chave do painel utilizando `pandas` e `plotly` em Python, servindo como ponte didática entre a análise exploratória em notebook e a construção de aplicações web interativas de BI.

---

## 📦 O que é entregue nesta etapa

1. **Arquivo do Dashboard (`.pbix`):** Painel interativo completo, com navegação intuitiva e filtros cruzados.
2. **Base de Dados Tratada:** Conjunto de dados limpo e padronizado via Power Query, pronto para consumo analítico.
3. **Documentação de Medidas (DAX):** Dicionário contendo a fórmula, o contexto de filtro e a interpretação de cada indicador criado.
4. **Aplicação Dash (Opcional):** Script Python (`app.py`) com os principais gráficos interativos do estudo.

---

## 📊 Estrutura Sugerida do Dashboard (Páginas)

Para traduzir a narrativa da EDA em storytelling visual, o painel está organizado em visões complementares:

1. **Visão Geral (Executive Summary)**
   * Cartões de KPIs globais: Total de Acidentes (`72.529`), Acidentes Fatais (`5.210`), Mortos (`6.043`) e Taxa de Fatalidade (`7,18%`).
   * Série temporal mensal comparando a evolução do volume vs. estabilidade da proporção fatal.
2. **Onde Acontece (Recorte Territorial)**
   * Mapa/ranking por **UF e Região** (Sudeste/Sul liderando em volume; Norte/Nordeste com maiores taxas).
   * Comparativo de **BRs**: volume absoluto (ex.: BR-101, BR-116) vs. taxa fatal (ex.: BR-423) e identificação de rodovias críticas (ex.: BR-153, BR-262).
3. **Quando Acontece (Recorte Temporal)**
   * Distribuição por **hora do dia** e **dia da semana**, destacando os picos de volume (7h e 18h) contra os picos de fatalidade (madrugada de 2h às 5h e fins de semana).
   * Segmentação por **fase do dia** (Pleno dia, Amanhecer, Anoitecer e Plena Noite).
4. **Como e Por Que Acontece (Fatores Associados)**
   * **Tipo de acidente** vs. **Causa do acidente** (destaque para Atropelamento de Pedestre e Colisão Frontal).
   * **Fatores estruturais e ambientais:** Tipo de pista (Simples vs. Dupla/Múltipla), uso do solo (Rural vs. Urbana), traçado da via e condição meteorológica.
   * **Cruzamentos críticos:** Matriz de calor (`fase_dia` × `tipo_acidente` e `fase_dia` × `tipo_pista`).

---

## 📐 Documentação de Medidas DAX (Exemplos Principais)

Todas as medidas utilizam como coluna-base a variável binária `acidente_fatal` (`1` quando `mortos >= 1`, `0` caso contrário).

```dax
// Contagem total de ocorrências
Total de Acidentes = 
COUNTROWS(prf_2025)

// Contagem apenas de acidentes com pelo menos uma morte
Acidentes Fatais = 
CALCULATE(
    COUNTROWS(prf_2025),
    prf_2025[acidente_fatal] = 1
)

// Soma total de vítimas fatais
Total de Mortos = 
SUM(prf_2025[mortos])

// Proporção de acidentes fatais (Taxa de Fatalidade)
Taxa de Fatalidade (%) = 
DIVIDE(
    [Acidentes Fatais],
    [Total de Acidentes],
    0
)

// Referência fixa global para linhas tracejadas nos gráficos (7,18%)
Taxa Global Referencia = 
CALCULATE(
    [Taxa de Fatalidade (%)],
    ALL(prf_2025)
)

// Diferença em pontos percentuais em relação à média nacional
Desvio vs Taxa Global (p.p.) = 
([Taxa de Fatalidade (%)] - [Taxa Global Referencia]) * 100
