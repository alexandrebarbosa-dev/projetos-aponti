```markdown
# 🛣️ Dashboard Interativo e Navegável: Acidentes nas Rodovias Federais (PRF 2025)

![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-0078D4?style=for-the-badge&logo=microsoft&logoColor=white)
![Power Query](https://img.shields.io/badge/Power%20Query-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)
![Status](https://img.shields.io/badge/Status-Concluído-brightgreen?style=for-the-badge)

Este repositório documenta a concepção, modelagem e entrega final do dashboard analítico do projeto **Acidentes nas Rodovias Federais do Brasil — 2025**, construído no **Power BI Desktop** (`Projeto-PRF-produto-final.pbix`) a partir dos **72.529 registros** oficiais da Polícia Rodoviária Federal (PRF).

O projeto transforma os resultados da Análise Exploratória de Dados (EDA) em uma solução de **comunicação visual interativa e navegável**, permitindo explorar os fatores associados à fatalidade viária por local, tempo, causa, tipo de acidente e infraestrutura sem necessidade de orientação externa.

---

## 📑 Sumário

1. [Problema Central e Panorama Global](#-problema-central-e-panorama-global)
2. [Stack Tecnológica e Arquitetura do Modelo](#-stack-tecnológica-e-arquitetura-do-modelo)
3. [Estrutura do Repositório](#-estrutura-do-repositório)
4. [Passo a Passo da Construção (Atividades 1 a 6)](#-passo-a-passo-da-construção-atividades-1-a-6)
   - [Atividade 1 — Planejamento Estratégico de Analytics](#atividade-1--planejamento-estratégico-de-analytics)
   - [Atividade 2 — Importação Validada da Base Analítica](#atividade-2--importação-validada-da-base-analítica)
   - [Atividade 3 — Medidas DAX Essenciais](#atividade-3--medidas-dax-essenciais)
   - [Atividade 4 — Primeira Versão das Páginas do Dashboard](#atividade-4--primeira-versão-das-páginas-do-dashboard)
   - [Atividade 5 — Páginas Analíticas Orientadas ao Alvo](#atividade-5--páginas-analíticas-orientadas-ao-alvo)
   - [Atividade 6 — Navegabilidade, Filtros e Interatividade](#atividade-6--navegabilidade-filtros-e-interatividade)
5. [Principais Achados Analíticos](#-principais-achados-analíticos)
6. [Entregável Final](#-entregável-final)
7. [Como Executar](#-como-executar)
8. [Limitações e Boas Práticas de Leitura](#-limitações-e-boas-práticas-de-leitura)
9. [Autor](#-autor)

---

## 🎯 Problema Central e Panorama Global

> **"Quais fatores estão associados a acidentes com vítimas fatais nas rodovias federais brasileiras?"**

A arquitetura analítica do painel evidencia o achado central do estudo: a **dissociação entre volume absoluto de ocorrências e gravidade relativa**. Os estados, rodovias, horários e tipos de acidente que concentram mais registros não coincidem necessariamente com aqueles que apresentam maior risco relativo de morte.

### Baseline Global (PRF 2025)
| Indicador | Valor (2025) |
| :--- | :--- |
| **Período analisado** | 1º de janeiro a 31 de dezembro de 2025 |
| **Total de acidentes** | `72.529` |
| **Acidentes fatais (`acidente_fatal = 1`)** | `5.210` |
| **Taxa de acidentes fatais (referência global)** | `7,18%` |
| **Total de pessoas mortas** | `6.043` |
| **Mortos por 100 acidentes** | `8,33%` |
| **Média de mortos por acidente fatal** | `1,16` |
| **Total de feridos** | `83.550` |
| **Total de ilesos** | `76.406` |
| **Total de veículos envolvidos** | `144.922` |
| **Total de pessoas envolvidas** | `188.346` |

---

## 🛠️ Stack Tecnológica e Arquitetura do Modelo

* **Ferramenta Central:** **Power BI Desktop**
  * **Power Query (M):** Importação do CSV tratado, conferência de tipos, limpeza de colunas e padronização estrutural.
  * **Modelagem Dimensional (Esquema Estrela):**
    * **Tabela Fato:** `fAcidentes`
    * **Dimensões:** `dCalendario`, `dCausa`, `dCondicoes`, `dLocalidade` (incluindo `Nome_UF`), `dRodovia` (incluindo `Faixa KM`), `dTipo_acidente` e `dUnidade_PRF`.
    * **Tabela de Medidas:** `Medidas PRF`.
  * **DAX:** Medidas dinâmicas de volume, letalidade, taxas percentuais e médias condicionais.
  * **Mapa Vetorial:** TopoJSON dos estados brasileiros (`brazil.states.topo.json`).
* **Base Analítica Prévia:** Relatório de Análise Exploratória de Dados (EDA) elaborado em Python (`Relatorio_Analitico_EDA.docx`).
* **Extensão Opcional (Ponte Pedagógica):** Plotly Dash com Python para replicação de visões-chave em ambiente web.

---

## 📂 Estrutura do Repositório

```text
├── 01_planejamento/
│   └── Planejamento_Estrategico_Geral_PRF.docx.pdf   # Atividade 1: 9 blocos + Matriz de Perguntas
├── 02_eda/
│   └── Relatorio_Analitico_EDA.docx                  # Diagnóstico exploratório (baseline)
├── 03_powerbi/
│   ├── Projeto-PRF.pbix                              # Versão inicial (Atividades 2 a 5)
│   ├── Medidas PRF - DAX.txt                         # Atividade 3: Documentação das medidas DAX
│   └── Projeto-PRF-produto-final.pbix                # Entrega final consolidada (Atividades 1 a 6)
└── README.md                                         # Documentação completa do projeto

```

---

## 🗺️ Passo a Passo da Construção (Atividades 1 a 6)

### Atividade 1 — Planejamento Estratégico de Analytics

* **Objetivo:** Transformar o problema real em um plano de analytics estruturado antes de abrir qualquer ferramenta.
* **Entrega:** `Planejamento_Estrategico_Geral_PRF.docx.pdf` (9 blocos + Matriz de Perguntas Analíticas).
* **Principais definições:**
* **Decisão apoiada:** Migrar o foco de segurança viária do volume absoluto para a letalidade, orientando patrulhamento (PRF), obras de infraestrutura (DNIT/Concessionárias) e campanhas segmentadas (Comunicação).
* **Perguntas analíticas (P1 a P8):** Distribuição geográfica (P1), características estruturais da via (P2), picos temporais e luminosidade (P3), dinâmicas de impacto (P4), causas e comportamentos (P5), fatores meteorológicos (P6), interações críticas (P7) e rodovias prioritárias por volume × letalidade (P8).
* **Mapeamento de dados e entregas:** 7 blocos de dados (D1 a D7), 5 indicadores-chave (I1 a I5) e 6 entregas planejadas (E1 a E6), com registro explícito de riscos (ex.: falta de denominador de fluxo/exposição) e premissas (ex.: agrupamento de nulos em `"Ignorado"` e limiares mínimos de volume).



---

### Atividade 2 — Importação Validada da Base Analítica

* **Objetivo:** Carregar a base tratada no Power BI com tipos e campos conferidos, sem erros de leitura.
* **Etapas executadas:**
1. Abertura do Power BI Desktop e criação do modelo inicial (`Projeto-PRF.pbix`).
2. Importação do CSV tratado da base analítica completa da PRF 2025.
3. Conferência de tipagem no Power Query (inteiros para contagens e indicador binário `acidente_fatal`, decimais para `km`, datas e textos padronizados).
4. Renomeação pontual de campos e remoção de colunas desnecessárias.
5. Carga no modelo e reconciliação integral dos totais globais com Python/EDA (`72.529` acidentes, `5.210` fatais, `6.043` mortos, `83.550` feridos e `7,18%` de taxa fatal).



---

### Atividade 3 — Medidas DAX Essenciais

* **Objetivo:** Criar e validar o conjunto mínimo de indicadores na tabela `Medidas PRF`, testados em cartões e responsivos a filtros.
* **Documentação (`Medidas PRF - DAX.txt`):**

```dax
// 1. Contagem única de ocorrências registradas
Total de Acidentes = 
DISTINCTCOUNT(fAcidentes[id])

// 2. Contagem de acidentes com pelo menos uma morte
Total de Acidentes Fatais = 
CALCULATE([Total de acidentes], fAcidentes[mortos] > 0)

// 3. Soma total de vítimas fatais
Total de Mortos = 
SUM(fAcidentes[mortos])

// 4. Proporção de acidentes fatais sobre o total de ocorrências
Taxa de Acidentes Fatais = 
DIVIDE([Total de Acidentes Fatais], [Total de Acidentes], 0)

// 5. Relação de pessoas mortas por acidente registrado
Mortos por 100 acidentes = 
DIVIDE([Total de mortos], [Total de acidentes], 0)

// 6. Média de vítimas fatais nos acidentes com óbito
Média de mortos por acidente fatal = 
CALCULATE(
    AVERAGE(fAcidentes[mortos]),
    fAcidentes[mortos] > 0
)

```

> *Complementos no modelo:* Também foram incorporadas as medidas `Total de Feridos` (`83.550`) e `Feridos Graves` (`16.354`) para ampliar a leitura de gravidade não fatal.

---

### Atividade 4 — Primeira Versão das Páginas do Dashboard

Construção das 4 páginas funcionais de base, cada uma com cartões de KPIs e segmentadores:

1. **Visão Geral**
* **Cartões:** `Total de Acidentes` (`72.529`), `Total de Mortos` (`6.043`), `Total de Acidentes Fatais` (`5.210`), `Taxa de Acidentes Fatais` (`7,18%`) e `Mortos por 100 acidentes` (`8,33%`).
* **Visual:** Gráfico de linhas mensal comparando a evolução de acidentes totais e acidentes fatais (janeiro a dezembro).


2. **Acidentes Fatais**
* **Cartões:** `Total de Acidentes Fatais` (`5.210`), `Taxa de Acidentes Fatais` (`7,18%`) e `Média de mortos por acidente fatal` (`1,16`).
* **Visuais:** Mapa coroplético de acidentes fatais por estado e rankings em barras horizontais por UF (MG `647`, PR `511`, BA `476`), BR (BR-101 `682`, BR-116 `638`, BR-153 `226`), tipo (*Colisão frontal* `1.396`, *Atropelamento de Pedestre* `902`) e causa (*Ausência de reação do condutor* `779`, *Transitar na contramão* `736`).


3. **Distribuição Geográfica**
* **Cartões:** `Total de Acidentes`, `Total de Acidentes Fatais`, `Total de Mortos`, `Total de Feridos` (`83.550`) e `Taxa de Acidentes Fatais`.
* **Visuais:** Mapa nacional de ocorrências totais e rankings por estado (MG `9,6 Mil`, SC `8,2 Mil`, PR `7,6 Mil`) e por município (Brasília `1.011`, Duque de Caxias `847`, São José `761`).


4. **Distribuição Temporal**
* **Visuais (gráficos combinados de colunas + linha de taxa):** Acidentes, acidentes fatais e taxa fatal por **mês** (pico de volume em dezembro com `6.788` e pico de taxa em maio com `8,27%`), **trimestre**, **fase do dia** (`Pleno dia` com `5,07%` vs. `Plena Noite` `10,18%` e `Amanhecer` `11,20%`) e **dia da semana** (domingo com pico de `8,87%`).



---

### Atividade 5 — Páginas Analíticas Orientadas ao Alvo

Expansão do painel com foco em proporção, associações entre variáveis, trechos críticos e registro de hipóteses:

1. **Fatores associados: causas e tipos**
* Gráficos combinados (colunas + linha de taxa) cruzando volume total, acidentes fatais e taxa percentual por `tipo_acidente` e `causa_acidente`.


2. **Fatores associados à gravidade**
* Rankings percentuais por tipo (*Atropelamento de Pedestre* `29,51%`, *Colisão frontal* `29,46%`), causa (*Suicídio (presumido)* `55,79%`, *Pedestre andava na pista* `41,25%`, *Entrada inopinada do pedestre* `30,43%`, *Transitar na contramão* `29,74%`), condição meteorológica (*Nevoeiro/Neblina* `10,85%`, *Vento* `8,65%`) e gráfico combinado de `Feridos Graves` × `Taxa de Acidentes Fatais` por tipo de pista (*Simples*, *Dupla* e *Múltipla*).


3. **Relação com acidente fatal (Cruzamentos)**
* Matrizes com formatação condicional (heatmap) cruzando **`tipo_acidente` × `fase_dia`** (destaque para *Atropelamento de Pedestre* na *Plena Noite* com `628` fatais e *Colisão frontal* na *Plena Noite* com `612` e *Pleno dia* com `607`) e **`causa_acidente` × `condicao_metereologica`**.


4. **Segmentos Críticos**
* Ranking de BRs e ranking de trechos rodoviários pela coluna calculada **`dRodovia[Faixa KM]`** (ex.: faixas `0-9`, `20-29`, `40-49`, `60-69`, `10-19`) para apoiar priorização territorial.


5. **Hipóteses (para aprofundamento no Módulo 7)**
1. A gravidade dos acidentes varia conforme suas configurações, sendo maior em colisões frontais e atropelamentos de pedestres.
2. Acidentes em períodos de menor luminosidade (madrugada, noite e amanhecer) apresentam maior proporção de acidentes fatais.
3. Acidentes em rodovias de pista simples apresentam maior proporção de fatalidade do que em pistas duplas ou múltiplas.
4. A combinação entre fatores temporais e características da via está associada a diferentes níveis de gravidade, com combinações significativamente acima da taxa global.
5. Condições territoriais e ambientais associam-se à gravidade, com maior letalidade em contextos rurais e em combinações de clima e fase do dia.



---

### Atividade 6 — Navegabilidade, Filtros e Interatividade

* **Segmentadores em tela:** Filtros de acesso direto por **Estados e Municípios**, **BR**, **Tipo de Acidente** e **Causa**, adaptados ao propósito de cada página.
* **Interações cruzadas:** Seleção em barras, linhas, matrizes ou estados no mapa recalcula dinamicamente os cartões e demais visuais.
* **Painel lateral de Filtros:** Recortes temporais hierárquicos (`Ano`, `Trimestre`, `Mês`, `Dia`) via `dCalendario[data_inversa]` e suporte a filtros de página ou globais.
* **Fluxo narrativo:** 9 páginas sequenciais que guiam o usuário do panorama global até cruzamentos críticos e hipóteses.

#### 🧪 Evidência de Validação de Filtros (Página `Acidentes Fatais`)

Teste realizado aplicando o filtro de página **`data_inversa - Mês = fevereiro`**:

| Indicador (Cartão) | Sem Filtro (Global 2025) | Com Filtro (`Mês = fevereiro`) |
| --- | --- | --- |
| **`Total de Acidentes Fatais`** | `5.210` | `362` |
| **`Taxa de Acidentes Fatais`** | `7,18%` | `6,85%` |
| **`Média de mortos por acidente fatal`** | `1,16` | `1,14` |

Todos os rankings e o mapa coroplético responderam simultaneamente ao filtro, confirmando a integridade dos relacionamentos do esquema estrela.

---

## 💡 Principais Achados Analíticos

* **Território:** MG lidera em volume (`9.570` acidentes; `6,76%` fatais), enquanto MA (`18,70%`), PA (`17,28%`) e RR (`16,20%`) lideram em proporção fatal. Regionalmente, Sudeste e Sul concentram mais da metade dos registros (letalidade `< 6%`), enquanto Norte (`11,12%`) e Nordeste (`10,46%`) registram as maiores taxas.
* **Rodovias:** BR-101 (`13.014`; `5,24%`) e BR-116 (`11.021`; `5,79%`) somam `33,14%` dos acidentes, mas ficam abaixo da média nacional; já a BR-423 (`183`; `21,86%`) supera em mais de 4× a taxa da BR-101. BR-153 (`8,10%`) e BR-262 (`8,37%`) combinam alto volume e letalidade acima da média global.
* **Tempo:** Horários de pico (`18h` com `5.398` ocorrências e `7,04%` fatais) contrastam com a madrugada (`2h` às `5h`, acima de `12%`, com pico às `3h` em `13,70%`). Às `19h`, alto volume (`4.646`) e alta letalidade (`9,69%`) se encontram.
* **Infraestrutura e interações:** Áreas rurais (`9,11%`) têm quase o dobro da letalidade urbana (`4,62%`). Pistas simples (`9,86%`) têm ~2× a taxa de pistas duplas (`4,88%`), chegando a `14,64%` no Amanhecer e `13,15%` na Plena Noite. Em atropelamentos de pedestre, a taxa salta de `16,55%` (Pleno dia) para `46,81%` (Amanhecer).

---

## 📦 Entregável Final

* **`Projeto-PRF-produto-final.pbix`** — Arquivo consolidado do Power BI Desktop contendo:
* Modelo dimensional completo (`fAcidentes` + dimensões `d*` + tabela `Medidas PRF`);
* Medidas DAX validadas e reconciliadas com a EDA;
* **9 páginas** interativas e navegáveis (`Visão Geral`, `Acidentes Fatais`, `Distribuição Geográfica`, `Distribuição Temporal`, `Fatores associados: causas e tipos`, `Fatores associados à gravidade`, `Relação com acidente fatal`, `Segmentos Críticos` e `Hipóteses`);
* Segmentadores, filtros hierárquicos e mapa vetorial do Brasil configurados.



---

## 🚀 Como Executar

1. Faça o download do arquivo **`Projeto-PRF-produto-final.pbix`** neste repositório.
2. Abra o arquivo no **Power BI Desktop** (Windows).
3. Para explorar os dados, utilize os segmentadores no topo das páginas, clique diretamente nos elementos gráficos para filtro cruzado ou abra o painel lateral **Filtros** para recortes por mês/período.
4. *(Opcional)* Caso deseje apontar para uma cópia local do CSV tratado, acesse **Transformar Dados > Configurações da fonte de dados** e atualize o caminho do arquivo.

---

## ⚠️ Limitações e Boas Práticas de Leitura

* **Volume vs. Proporção:** Sempre avalie taxas percentuais em conjunto com o volume absoluto de ocorrências para evitar conclusões enviesadas em subgrupos pequenos.
* **Ausência de denominador de exposição:** A base da PRF não inclui volume de tráfego (VDM) nem extensão total da malha por trecho, não permitindo calcular risco por veículo-km.
* **Associação não é causalidade:** Os visuais apresentam padrões descritivos e associativos que fundamentam hipóteses, mas não comprovam relações causais isoladas.
* **Critério de registro:** Campos categóricos como `causa_acidente` e `tipo_acidente` dependem do preenchimento realizado no atendimento da ocorrência.

---

## 👤 Autor

* **Alexandre de Souza Barbosa** — Projeto desenvolvido para a **Aponti**.

```[cite: 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]

```
