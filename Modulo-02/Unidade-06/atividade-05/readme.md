# Páginas Analíticas Orientadas ao Alvo (Power BI) — PRF 2025

Esta fase do projeto **Acidentes nas Rodovias Federais do Brasil — 2025** documenta a construção das páginas analíticas orientadas à variável-alvo (`acidente_fatal`) no **Power BI Desktop** (`Projeto-PRF.pbix`), expandindo a análise descritiva para distinguir **volume absoluto**, **proporção relativa**, **associações entre fatores** e **hipóteses explicativas**.

* **Objetivo:** Construir páginas que explorem fatores associados a acidentes fatais.
* **Produto esperado:** Quatro páginas analíticas adicionais (+ página de hipóteses), distinguindo volume, proporção, associação e hipótese explicativa.

---

## 🛠️ Passo a Passo Executado

1. Criação da página **Fatores associados: causas e tipos** combinando volume total e percentual de fatalidade.
2. Criação da página **Fatores associados à gravidade** analisando proporções fatais e feridos graves por tipo, causa, condição meteorológica e tipo de pista.
3. Montagem de **cruzamentos matriciais** com formatação condicional entre variáveis categóricas.
4. Criação da página **Relação com acidente fatal** destacando interações de fatores com as ocorrências fatais.
5. Criação da página **Segmentos Críticos** utilizando a coluna calculada `Faixa KM` (`dRodovia`) para ranquear os trechos mais perigosos.
6. Registro formal de **5 hipóteses analíticas** na aba **Hipóteses** para investigação futura no Módulo 7.

---

## 📊 Estrutura das Páginas Analíticas

### 1. Fatores associados: causas e tipos
* **Cartões de KPIs:** `Total de Acidentes Fatais` (`5.210`), `Total de Acidentes` (`72.529`), `Total de Mortos` (`6.043`) e `Taxa de Acidentes Fatais` (`7,18%`).
* **Segmentadores:** Estados e Municípios; BR.
* **Visuais (gráficos combinados de colunas + linha de taxa):**
  * **Por Tipo de Acidente:** Compara volume total, acidentes fatais e taxa percentual de fatalidade (evidenciando o contraste entre *Colisão traseira* em volume e *Atropelamento de Pedestre* / *Colisão frontal* em taxa).
  * **Por Causa do Acidente:** Cruza `Total de Acidentes`, `Total de Acidentes Fatais` e `Taxa de Acidentes Fatais` por `causa_acidente`, destacando picos percentuais como *Suicídio (presumido)* (`55,79%`), *Pedestre andava na pista* (`41,25%`) e *Entrada inopinada do pedestre* (`30,43%`)[cite: 19].

### 2. Fatores associados à gravidade
* **Cartões de KPIs:** `Total de Acidentes` (`72.529`), `Total de Acidentes Fatais` (`5.210`), `Total de Mortos` (`6.043`), `Feridos Graves` (`16.354`) e `Taxa de Acidentes Fatais` (`7,18%`).
* **Segmentadores:** BR; Estados.
* **Visuais:**
  * **Gravidade por tipo de acidente:** Ranking em barras horizontais por taxa fatal (*Atropelamento de Pedestre* `29,51%`, *Colisão frontal* `29,46%`, *Colisão lateral sentido oposto* `9,85%`).
  * **Gravidade por causa de acidente:** Ranking percentual (*Suicídio (presumido)* `55,79%`, *Pedestre andava na pista* `41,25%`, *Entrada inopinada do pedestre* `30,43%`, *Transitar na contramão* `29,74%`).
  * **Gravidade por condição meteorológica:** *Nevoeiro/Neblina* (`10,85%`), *Ignorado* (`9,90%`), *Vento* (`8,65%`) e *Céu Claro* (`7,37%`).
  * **Gravidade por tipo de pista:** Gráfico combinado comparando `Feridos Graves` e `Taxa de Acidentes Fatais` — *Simples* (`9.003` feridos graves), *Dupla* (`6.052` / `4,88%` fatal) e *Múltipla* (`1.299` / `4,06%` fatal).
  * **Mapa:** Distribuição geográfica de `Total de Acidentes`[cite: 18].

### 3. Relação com acidente fatal (Cruzamentos)
* **Cartões de KPIs:** `Total de Acidentes Fatais` (`5.210`), `Taxa de Acidentes Fatais` (`7,18%`) e `Média de mortos por acidente fatal` (`1,16`).
* **Segmentadores:** Estados e Municípios; BR.
* **Visuais (Matrizes com escala de cores / Heatmap):**
  * **Cruzamento 1 — `tipo_acidente` × `fase_dia`:** Evidencia concentrações críticas como *Colisão frontal* na *Plena Noite* (`612`) e *Pleno dia* (`607`), e *Atropelamento de Pedestre* na *Plena Noite* (`628`).
  * **Cruzamento 2 — `causa_acidente` × `condicao_metereologica`:** Mapeia a frequência de acidentes fatais sob diferentes condições climáticas (ex.: *Ausência de reação do condutor* com *Céu Claro* `550` e *Chuva* `56`)[cite: 17].

### 4. Segmentos Críticos
* **Cartões de KPIs:** `Total de Acidentes` (`72.529`), `Total de Acidentes Fatais` (`5.210`), `Total de Mortos` (`6.043`), `Feridos Graves` (`16.354`) e `Taxa de Acidentes Fatais` (`7,18%`).
* **Segmentadores:** Estados; Município.
* **Visuais:**
  * **Ranking de BRs:** Volume de acidentes fatais por rodovia (liderado por BR-101 com `682`, BR-116 com `638` e BR-153 com `226`).
  * **Ranking dos segmentos críticos (por faixa):** Distribuição por `Faixa KM` (ex.: `0-9`, `20-29`, `40-49`, `60-69`, `10-19`) para apoiar a priorização territorial de fiscalização e infraestrutura[cite: 16].

---

## 💡 Hipóteses Registradas (para o Módulo 7)

1. A gravidade dos acidentes varia de acordo com suas características e configurações, sendo maior em determinados tipos de ocorrência, como colisões frontais e atropelamentos de pedestres.
2. Acidentes ocorridos em períodos de menor luminosidade, especialmente durante a madrugada, a noite e o amanhecer, apresentam maior proporção de acidentes fatais.
3. Acidentes ocorridos em rodovias de pista simples apresentam maior proporção de fatalidade do que aqueles registrados em pistas duplas ou múltiplas.
4. A combinação entre fatores temporais e características da via está associada a diferentes níveis de gravidade, com algumas combinações apresentando proporções de acidentes fatais significativamente superiores à taxa global.
5. As condições territoriais e ambientais estão associadas à gravidade dos acidentes, com maior proporção de fatalidade em contextos rurais e em determinadas combinações entre condições meteorológicas e fase do dia[cite: 15].

---

## 🗂️ Atualizações no Modelo de Dados

Nesta etapa, o modelo `Projeto-PRF.pbix` passou a contar com novos campos e dimensões auxiliares:
* **`dCalendario`** (tabela calendário)
* **`dLocalidade[Nome_UF]`** (coluna calculada)
* **`dRodovia[Faixa KM]`** (coluna calculada para agrupamento de trechos rodoviários)
* **`Medidas PRF[Feridos Graves]`** (medida DAX dedicada à gravidade não fatal)[cite: 15]
