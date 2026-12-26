# Primeira Versão das Páginas do Dashboard (Power BI) — PRF 2025

Esta fase do projeto **Acidentes nas Rodovias Federais do Brasil — 2025** documenta a construção da primeira versão funcional das quatro páginas analíticas do painel no **Power BI Desktop** (`Projeto-PRF.pbix`), conectando as medidas DAX e o modelo dimensional (`fAcidentes`, `dCausa`, `dCondicoes`, `dLocalidade`, `dRodovia`, `dTipo_acidente`, `dUnidade_PRF` e `Medidas PRF`) para responder a perguntas analíticas específicas.

* **Objetivo:** Construir páginas funcionais para visão geral, fatalidade, geografia e tempo.
* **Produto esperado:** Quatro páginas funcionais no Power BI, cada uma respondendo a pelo menos uma pergunta analítica clara.

---

## 🛠️ Passo a Passo Executado

1. Criação da página **Visão Geral** com cartões de KPIs globais e gráfico de linhas mensal.
2. Criação da página **Acidentes Fatais** focada no recorte de mortalidade por estado, rodovia (BR), tipo e causa.
3. Criação da página **Distribuição Geográfica** combinando mapa coroplético e rankings por estado e município.
4. Criação da página **Distribuição Temporal** com gráficos combinados (colunas e linhas) por mês, trimestre, fase do dia e dia da semana.
5. Adição de **segmentadores básicos** em todas as páginas para permitir exploração interativa e filtros cruzados[cite: 11, 12, 13, 14].

---

## 📊 Estrutura das Páginas do Dashboard

### 1. Visão Geral
* **Pergunta analítica:** *Qual é o panorama global dos acidentes e da fatalidade nas rodovias federais em 2025 e como esses volumes evoluem mês a mês?*
* **Cartões de KPIs:** `Total de Acidentes` (`72.529`), `Total de Mortos` (`6.043`), `Total de Acidentes Fatais` (`5.210`), `Taxa de Acidentes Fatais` (`7,18%`) e `Mortos por 100 acidentes` (`8,33%`).
* **Visual principal:** Gráfico de linhas exibindo a evolução mensal de **Total de Acidentes** e **Total de Acidentes Fatais** (janeiro a dezembro).
* **Segmentador:** Estados e Municípios[cite: 14].

### 2. Acidentes Fatais
* **Pergunta analítica:** *Onde e em quais dinâmicas (tipos e causas) se concentra o maior número absoluto de acidentes fatais?*
* **Cartões de KPIs:** `Total de Acidentes Fatais` (`5.210`), `Taxa de Acidentes Fatais` (`7,18%`) e `Média de mortos por acidente fatal` (`1,16`).
* **Visuais:**
  * **Mapa:** `Total de Acidentes Fatais por estado`.
  * **Rankings em barras horizontais:** `Acidentes Fatais por estado` (liderado por MG com `647`, PR com `511` e BA com `476`), `Total de Acidentes Fatais por BR` (BR-101 com `682`, BR-116 com `638`, BR-153 com `226`), `Total de Acidentes Fatais por Tipo de Acidente` (Colisão frontal com `1.396` e Atropelamento de Pedestre com `902`) e `Total de Acidentes Fatais por causa_acidente` (Ausência de reação do condutor com `779` e Transitar na contramão com `736`).
* **Segmentadores:** Estados e Municípios; BR[cite: 13].

### 3. Distribuição Geográfica
* **Pergunta analítica:** *Quais estados e municípios concentram o maior volume total de ocorrências rodoviárias no país?*
* **Cartões de KPIs:** `Total de Acidentes` (`72.529`), `Total de Acidentes Fatais` (`5.210`), `Total de Mortos` (`6.043`), `Total de Feridos` (`83.550`) e `Taxa de Acidentes Fatais` (`7,18%`).
* **Visuais:**
  * **Mapa:** `Total de Acidentes` por UF.
  * **Rankings em barras horizontais:** `Estados com mais acidentes` (MG `9,6 Mil`, SC `8,2 Mil`, PR `7,6 Mil`) e `Municípios com mais acidentes` (Brasília `1.011`, Duque de Caxias `847`, São José `761`).
* **Segmentadores:** Estados; BR; Tipo de Acidente; Causa[cite: 12].

### 4. Distribuição Temporal
* **Pergunta analítica:** *Em quais meses, trimestres, dias da semana e fases do dia os acidentes ocorrem com maior frequência e qual é a variação da taxa de fatalidade em cada recorte?*
* **Cartões de KPIs:** `Total de Acidentes` (`72.529`), `Total de Acidentes Fatais` (`5.210`), `Total de Mortos` (`6.043`) e `Taxa de Acidentes Fatais` (`7,18%`).
* **Visuais (gráficos combinados de colunas agrupadas + linha de taxa):**
  * `Acidentes, acidentes fatais e taxa de acidentes fatais por mês` (pico de volume em dezembro com `6.788` e pico de taxa em maio com `8,27%`).
  * `Acidentes, acidentes fatais e taxa de acidentes fatais por trimestre` (crescimento de volume de `16.775` no Qtr 1 para `19.249` no Qtr 4).
  * `Acidentes, acidentes fatais e taxa de acidentes fatais por fase do dia` (`Pleno dia` lidera em volume com `40.375` e taxa de `5,07%`, enquanto `Amanhecer` e `Plena Noite` superam `10%` de fatalidade).
  * `Acidentes, acidentes fatais e taxa de acidentes fatais por dia da semana` (sábado lidera em volume com `11.554` e taxa de `8,25%`; domingo apresenta a maior taxa com `8,87%`).
* **Segmentadores:** Estados e Municípios; BR; Tipo de Acidente; Causa[cite: 11].

---

## 🗂️ Modelo de Dados Visualizado

As páginas consomem a tabela fato **`fAcidentes`**, a tabela de medidas **`Medidas PRF`** e seis dimensões:
* `dCausa` (`causa_acidente`)
* `dCondicoes` (`condicao_metereologica`, `fase_dia`, `sentido_via`, `tipo_pista`, `tracado_via`, `uso_solo`)
* `dLocalidade`
* `dRodovia`
* `dTipo_acidente`
* `dUnidade_PRF`[cite: 11]
