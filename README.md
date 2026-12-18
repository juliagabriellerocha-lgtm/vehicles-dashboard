# Painel de anúncios de venda de carros

Aplicativo web feito em **Streamlit** e publicado no **Render** para explorar anúncios de carros usados nos EUA (`vehicles_us.csv`, 51.525 anúncios). Projeto do Sprint 5 do curso de Analista de Dados da TripleTen.

**App online:** https://vehicles-dashboard-5ng9.onrender.com

> No plano gratuito do Render o app dorme após um período sem uso; o primeiro acesso pode levar 30 a 60 segundos.

## O que o app faz

- **Filtros** na barra lateral por fabricante e faixa de preço.
- **Indicadores**: número de anúncios, preço mediano e média de dias no site.
- **Histograma** interativo (plotly-express) da coluna escolhida: quilometragem, preço, ano do modelo ou dias anunciado, colorido por condição (caixa de seleção).
- **Gráfico de dispersão** de preço x quilometragem (botão).
- Caixa de seleção para ver a tabela de dados.

## 🚀 Tecnologias

- Python: pandas, plotly-express
- Streamlit (aplicativo web)
- Render (publicação do app)
- Jupyter Notebook (análise exploratória)
- Git e GitHub
- Ambiente: Python 3 com as bibliotecas do `requirements.txt` (pandas, plotly_express e streamlit)

## Estrutura

```
.
├── README.md
├── app.py                 # aplicativo Streamlit
├── vehicles_us.csv        # dados
├── requirements.txt       # pandas, plotly_express, streamlit
├── notebooks
│   └── EDA.ipynb          # análise exploratória com plotly-express
└── .streamlit
    └── config.toml        # configuração para o Render
```

## Como rodar localmente

```bash
pip install -r requirements.txt
streamlit run app.py
```

## ⚠️ Limitações e próximos passos

- Os dados são de anúncios, não de vendas fechadas: o preço anunciado pode ser diferente do preço final.
- O `requirements.txt` ainda não fixa as versões das bibliotecas.
- Próximo passo: fixar as versões no `requirements.txt` e incluir no app uma visão de preço por idade e condição do veículo.

## 📫 Contato

[LinkedIn](https://www.linkedin.com/in/juliarocha-comercial) | juliagabriellerocha@outlook.com
