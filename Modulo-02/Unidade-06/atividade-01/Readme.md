# Planejamento Estratégico de Analytics: Acidentes nas Rodovias Federais (PRF 2025)

Este módulo documenta a concepção estratégica do projeto **Acidentes nas Rodovias Federais do Brasil — 2025**, estruturada antes da implementação técnica em ferramentas de análise ou visualização[cite: 2]. O objetivo é transformar um problema real de segurança viária em um plano de analytics claro, composto por **9 blocos estruturantes** e uma **Matriz de Perguntas Analíticas**[cite: 2].

* **Responsável:** Alexandre de Souza Barbosa
* **Data do planejamento:** 23/09/2026
* **Documento de entrega:** `Planejamento_Estrategico_Geral_PRF.docx.pdf`[cite: 2]

---

## 1. Entender: Contexto, Objetivo e Perguntas

### Contexto e Problema
A base de acidentes da Polícia Rodoviária Federal (PRF) de 2025 reúne milhares de registros detalhando localização, período, condições da via, tipo e causa do acidente e número de vítimas[cite: 3]. O desafio é compreender onde, quando e em quais condições os acidentes acontecem com maior frequência e quais características estão presentes nas ocorrências fatais — apoiando motoristas, passageiros, pedestres e órgãos de fiscalização e gestão viária[cite: 3].

### Objetivo e Decisão
O objetivo central é direcionar a estratégia de segurança viária para um modelo **focado na letalidade**, ultrapassando a visão tradicional baseada apenas no volume absoluto de ocorrências[cite: 3]. Os dados visam apoiar:
* O direcionamento otimizado de recursos públicos para fiscalização, infraestrutura e auditorias técnicas nos trechos de maior gravidade real;
* O desenvolvimento de políticas de proteção e campanhas educativas focadas nos fatores e comportamentos que mais matam nas rodovias[cite: 3].

### Perguntas Analíticas (P1 a P8)
* **P1:** Como a proporção de acidentes fatais se distribui geograficamente (por estados e regiões) em comparação com o volume total de ocorrências?
* **P2:** Quais são as características estruturais da via (tipo de pista, traçado geométrico, ambiente urbano ou rural) que mais elevam a chance de um acidente ser fatal?
* **P3:** Em quais horários, dias da semana e fases do dia (luminosidade) o risco relativo de letalidade atinge seus maiores picos?
* **P4:** Quais dinâmicas de impacto (tipos de acidente) apresentam as maiores taxas de fatalidade?
* **P5:** Quais são os comportamentos ou causas registradas que estão mais fortemente associados aos desfechos fatais?
* **P6:** De que forma fatores ambientais, como condições meteorológicas e de visibilidade, influenciam a gravidade das ocorrências?
* **P7:** Quais interações de fatores formam os cenários de maior risco de morte nas rodovias?
* **P8:** Quais rodovias específicas apresentam as combinações mais críticas de alto volume de tráfego (ou ocorrências) e alta letalidade?[cite: 3]

---

## 2. Construir: Dados, Indicadores e Entregas

### Mapeamento de Dados (PRF 2025 — Tratados)
* **D1 (Variável-alvo):** `acidente_fatal` (indicador binário: `1` se houver pelo menos uma morte)
* **D2 (Vítimas e envolvidos):** `pessoas`, `mortos`, `feridos`, `feridos_leves`, `feridos_graves`, `ilesos` e `veiculos`
* **D3 (Localização geográfica):** `uf`, `região`, `BR` e `km`
* **D4 (Tempo e luminosidade):** `Mês`, `dia_semana`, `hora` e `fase_dia` (Amanhecer, Plena Noite, Anoitecer, Pleno dia)
* **D5 (Dinâmica da ocorrência):** `tipo_acidente` e `causa_acidente`
* **D6 (Condições ambientais):** `condicao_metereologica` e `uso_solo` (rural/urbana)
* **D7 (Infraestrutura viária):** `tipo_pista` (Simples, Dupla, Múltipla), `sentido da via` e `tracado_via`[cite: 4, 5]

### Indicadores-Chave (I1 a I5)
* **I1 — Proporção de acidentes fatais:** Percentual fatal / taxa de letalidade do subgrupo
* **I2 — Volume absoluto de acidentes:** Contagem total de registros
* **I3 — Volume de acidentes fatais:** Contagem de ocorrências com `acidente_fatal = 1`
* **I4 — Percentual de acidentes fatais:** Volume fatal do subgrupo dividido pelo total geral (72.529 acidentes) × 100
* **I5 — Mortos por 100 acidentes:** Soma total de pessoas mortas dividida pelo total de acidentes × 100[cite: 4]

### Entregas Planejadas (E1 a E6)
* **E1:** Relatório Executivo de Diagnóstico de Letalidade Viária (PDF / Estático)
* **E2:** Dashboard Estratégico de Policiamento e Fiscalização (Power BI / Tableau — foco temporal e comportamental)
* **E3:** Dashboard de Risco de Infraestrutura (Power BI / Tableau — trechos rurais, pistas simples e traçados críticos)
* **E4:** Matriz de Priorização de Rodovias (Dispersão / Planilha cruzando volume × letalidade em BRs como BR-230 e BR-316)
* **E5:** Modelo de Mapeamento de Cenários Críticos (Árvore de Decomposição / Relatório de interações)
* **E6:** Guia de Diretrizes para Campanhas de Prevenção (Apresentação Executiva PPT/PDF)[cite: 4, 5]

---

## 3. Adotar: Público, Riscos, Premissas e Próximos Passos

### Público e Uso
* **PRF:** Planejamento operacional e direcionamento de patrulhamento nos períodos e trechos de maior risco.
* **DNIT / Concessionárias:** Priorização orçamentária de obras estruturais (como duplicação de pistas).
* **Equipes de Comunicação:** Desenho de campanhas preventivas segmentadas em vez de mensagens genéricas[cite: 6].

### Riscos e Premissas
* **Riscos:** Erros ou subjetividade no registro das ocorrências; decisões baseadas apenas em dados descritivos (não causais); confusão entre alto volume e risco real pela falta de dados de tráfego (exposição); e interpretação indevida de correlação como causalidade.
* **Premissas:** A base da PRF representa adequadamente o cenário rodoviário federal de 2025; o critério binário de letalidade é suficiente; o agrupamento de ausentes como `"Ignorado"` preserva a integridade da análise; e filtros mínimos de volume (30 ou 100 ocorrências) garantem estabilidade estatística[cite: 6].

### Próximos Passos
* **Até 2 semanas:** Modelar e desenvolver os protótipos dos dashboards analíticos (E1 a E5) focados em letalidade viária — *Alexandre Barbosa*.
* **Até 3 semanas:** Realizar análises multivariadas controladas para testar hipóteses de interação (ex.: isolar o efeito da luminosidade nos atropelamentos e da pista simples nas colisões frontais) — *Alexandre Barbosa*[cite: 6].

---

## 📊 Matriz de Perguntas Analíticas

| # | Pergunta Analítica | Página / Seção | Indicador Principal | Filtros | Visualização Provável |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | Distribuição geográfica da fatalidade vs. volume total | Visão Regional / Geográfica | Taxa de letalidade (%) e Volume absoluto | Região, UF, Período | Gráfico de dispersão (Volume × Letalidade) |
| **2** | Características estruturais da via que elevam o desfecho fatal | Infraestrutura e Ambiente | % de acidentes fatais | Tipo de pista, Traçado, Uso do Solo, BR | Gráfico de barras agrupadas |
| **3** | Horários, dias da semana e fases do dia com picos de letalidade | Análise Temporal | % de acidentes fatais | Fase do dia, Dia da semana, UF, Tipo de pista | Heatmap (Dias × Horas) e Gráfico de linhas |
| **4** | Tipos de acidente com maiores taxas de fatalidade | Dinâmica de Colisão | % de acidentes fatais por tipo | Fase do dia, Ambiente (Urbano/Rural), UF | Barras horizontais (Letalidade × Volume) |
| **5** | Comportamentos, causas registradas e clima associados às mortes | Fatores Causais e Condições | % de acidentes fatais por causa/clima | Tipo de acidente, Tipo de pista, UF | Gráfico de barras |
| **6** | Influência de condições meteorológicas e visibilidade na gravidade | Condições Ambientais | % de acidentes fatais por clima/visibilidade | Fase do dia, UF, Tipo de pista | Barras ou Colunas empilhadas (100%) |
| **7** | Interações conjuntas de fatores em cenários extremos | Cenários Críticos (Cruzamentos) | % de acidentes fatais nos subgrupos | Múltiplos filtros combinados | Sankey, Árvore de decomposição ou Matriz |
| **8** | Rodovias críticas (alto volume × alta letalidade) | Análise de Rodovias | % de acidentes fatais por BR | Volume por BR, UF, BR, Período | Gráfico de quadrantes (Dispersão) ou Heatmap |[cite: 7, 8]
