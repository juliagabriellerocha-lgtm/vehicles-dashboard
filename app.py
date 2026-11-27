"""Dashboard de anúncios de venda de carros (Projeto Sprint 5 - TripleTen)."""
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title='Anúncios de carros', layout='wide')


@st.cache_data
def load_data(path: str = 'vehicles_us.csv') -> pd.DataFrame:
    """Lê o CSV e cria colunas auxiliares para a análise."""
    df = pd.read_csv(path)
    df['manufacturer'] = df['model'].str.split().str[0]
    df['is_4wd'] = df['is_4wd'].fillna(0).astype(bool)
    return df


car_data = load_data()

st.header('Painel de anúncios de venda de carros nos EUA')
st.write(
    'Explore os anúncios de carros usados: distribuição de quilometragem e '
    'preço, e a relação entre preço, idade e quilometragem dos veículos.'
)

# ----- filtros na barra lateral -----
st.sidebar.header('Filtros')
manufacturers = sorted(car_data['manufacturer'].dropna().unique())
selected = st.sidebar.multiselect('Fabricantes', manufacturers)
price_max = int(car_data['price'].quantile(0.99))
price_range = st.sidebar.slider('Faixa de preço (US$)', 0, price_max, (0, price_max))

filtered = car_data[car_data['price'].between(*price_range)]
if selected:
    filtered = filtered[filtered['manufacturer'].isin(selected)]

col1, col2, col3 = st.columns(3)
col1.metric('Anúncios', f'{len(filtered):,}'.replace(',', '.'))
col2.metric('Preço mediano (US$)', f'{filtered["price"].median():,.0f}'.replace(',', '.'))
col3.metric('Dias médios no site', f'{filtered["days_listed"].mean():.0f}')

if st.checkbox('Mostrar tabela de dados'):
    st.dataframe(filtered.head(100))

# ----- histograma -----
st.subheader('Histograma')
hist_column = st.selectbox('Coluna do histograma', ['odometer', 'price', 'model_year', 'days_listed'])
build_histogram = st.checkbox('Criar um histograma', value=True)
if build_histogram:
    st.write(f'Criando um histograma da coluna {hist_column}')
    fig_hist = px.histogram(filtered, x=hist_column, nbins=50, color='condition')
    st.plotly_chart(fig_hist, width='stretch')

# ----- gráfico de dispersão -----
st.subheader('Gráfico de dispersão')
scatter_button = st.button('Criar gráfico de dispersão (preço x quilometragem)')
if scatter_button:
    st.write('Criando um gráfico de dispersão de preço por quilometragem')
    fig_scatter = px.scatter(
        filtered, x='odometer', y='price', color='condition',
        opacity=0.5, hover_data=['model', 'model_year'],
    )
    st.plotly_chart(fig_scatter, width='stretch')
