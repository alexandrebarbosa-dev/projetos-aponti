# Dashboard Interativo e Navegável (Power BI) — PRF 2025

Esta fase do projeto **Acidentes nas Rodovias Federais do Brasil — 2025** documenta a configuração de filtros, interações entre visuais e recursos de usabilidade no **Power BI Desktop** (`Projeto-PRF.pbix`), garantindo que qualquer usuário consiga explorar os dados de fatalidade por local, tempo, causa e tipo de forma intuitiva e sem necessidade de orientação externa.

* **Objetivo:** Configurar filtros, interações e navegação entre páginas.
* **Produto esperado:** Dashboard interativo e navegável para exploração autônoma da fatalidade.

---

## 🛠️ Passo a Passo Executado

1. **Adição de segmentadores obrigatórios** nas páginas do relatório (Estados e Municípios; BR; Tipo de Acidente; Causa).
2. **Teste de filtros** por UF, BR e mês (utilizando o painel de filtros e os segmentadores em tela).
3. **Verificação de responsividade dos cartões** de KPIs diante dos contextos de filtro aplicados.
4. **Ajuste de interações entre gráficos**, garantindo que seleções em barras, linhas ou mapas filtrem dinamicamente os demais visuais da página.
5. **Estruturação da navegação** entre as páginas analíticas do relatório (`Visão Geral`, `Acidentes Fatais`, `Distribuição Geográfica`, `Distribuição Temporal`, `Fatores associados: causas e tipos`, `Fatores associados à gravidade`, `Relação com acidente fatal`, `Segmentos Críticos` e `Hipóteses`).
6. **Inclusão de textos curtos e títulos claros** para contextualizar os indicadores críticos e orientar a leitura do usuário.

---

## 🧪 Evidência de Teste de Filtro (Painel de Filtros)

Na captura de tela da página **Acidentes Fatais**, foi validada a resposta dinâmica dos indicadores ao aplicar o filtro de página **`data_inversa - Mês = fevereiro`**:

| Indicador (Cartão) | Sem Filtro (Global 2025) | Com Filtro (`Mês = fevereiro`) |
| :--- | :--- | :--- |
| **`Total de Acidentes Fatais`** | `5.210` | `362` |
| **`Taxa de Acidentes Fatais`** | `7,18%` | `6,85%` |
| **`Média de mortos por acidente fatal`** | `1,16` | `1,14`[cite: 13, 20] |

Além dos cartões, o **mapa coroplético** (`Total de Acidentes Fatais por estado`) e os **rankings em barras horizontais** (por estado, por BR, por tipo de acidente e por causa) recalcularam automaticamente seus valores e escalas para o mês selecionado, confirmando o funcionamento adequado dos relacionamentos no modelo dimensional (`dCalendario`, `dLocalidade`, `dRodovia`, `dTipo_acidente`, `dCausa`, `dCondicoes` e `fAcidentes`)[cite: 11, 20].

---

## 🧭 Recursos de Exploração e Usabilidade

* **Segmentadores em tela:** Acesso rápido para recortes por **Estados e Municípios** e **BR**, além de **Tipo de Acidente** e **Causa** nas páginas correspondentes[cite: 11, 12, 20].
* **Painel lateral de Filtros:** Permite refinar a análise por hierarquia temporal (`Ano`, `Trimestre`, `Mês`, `Dia`) via `dCalendario[data_inversa]` ou aplicar filtros globais em todas as páginas[cite: 20].
* **Páginas organizadas por fluxo narrativo:** Navegação sequencial que conduz o usuário do panorama global (Visão Geral) até o aprofundamento de causas, cruzamentos, segmentos críticos e hipóteses explicativas[cite: 15, 20].
