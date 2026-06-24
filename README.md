# macro-data-lab 🇧🇷

Pipeline de coleta e análise de dados macroeconômicos do Brasil, construído como portfólio de research macro com Python.

O objetivo é automatizar a coleta de indicadores econômicos diretamente de APIs públicas, transformar as séries temporais e gerar análises prontas para uso, sem depender de Excel manual.

---

## Motivação

Este projeto nasceu da vontade de desenvolver habilidades de research macro parecido com o que analistas usam no dia a dia. A ideia é evoluir de forma incremental: começando com coleta e transformação de dados, passando por visualizações e chegando a modelos econométricos.

---

## Status atual

✅ Coleta automática de IPCA via Banco Central do Brasil

✅ Coleta automática de SELIC via Banco Central do Brasil

✅ Transformações de séries temporais implementadas

✅ Dados salvos automaticamente em CSV

🚧 Visualizações — em desenvolvimento

🔜 PIB via IBGE/SIDRA

🔜 Câmbio

🔜 Dashboard interativo

---

## Fontes de dados

- **BCB/SGS** — Sistema Gerenciador de Séries Temporais do Banco Central
- **IBGE/SIDRA** — em breve
- **IPEADATA** — em breve

---

## Séries disponíveis

- IPCA mensal (código SGS 433) — desde 2000
- SELIC meta (código SGS 432) — últimos 9 anos

---

## Transformações implementadas

- Variação mensal percentual
- Variação trimestral percentual
- Variação anual percentual
- Acumulado em 12 meses
- Médias móveis de 3, 6 e 12 períodos
- Índice base 100
- Normalização min-max

---

## Estrutura do projeto
```
macro-data-lab/
├── data/
│ ├── raw/ # dados brutos baixados da API
│ ├── processed/ # dados limpos e transformados
│ └── outputs/ # gráficos e tabelas finais
├── src/
│ ├── data_collection/ # scripts de coleta via API
│ ├── data_cleaning/ # limpeza e padronização
│ ├── transformations/ # cálculos econômicos
│ ├── visualization/ # geração de gráficos
│ └── utils/ # configurações e constantes
├── notebooks/ # exploração e análise
├── tests/
├── main.py # ponto de entrada do pipeline
└── requirements.txt
```

---

## Como usar

- Clone o repositório
```
git clone https://github.com/Ygor-RR/macro-data-lab.git
cd macro-data-lab
```

- Crie o ambiente virtual
```
python -m venv .venv
```
- No Windows:
```
.\.venv\Scripts\Activate.ps1
```

## Instale as dependências
- pip install -r requirements.txt
- Execute o pipeline
- python main.py
- Dependências principais
- pandas
- numpy
- python-bcb
- sidrapy
- matplotlib
- plotly
- requests

---