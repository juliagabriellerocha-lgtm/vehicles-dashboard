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

## 📫 Contato

[LinkedIn](https://www.linkedin.com/in/juliarocha-comercial) | juliagabriellerocha@outlook.com
