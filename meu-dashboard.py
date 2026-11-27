import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html

# PARTE 1: ler o arquivo CSV
df = pd.read_csv("ecommerce_estatistica.csv")

# PARTE 2: criar os gráficos
grafico1 = px.histogram(df, x="Preço", title="Distribuição dos preços")

grafico2 = px.scatter(df, x="Preço", y="Nota", title="Preço x Nota")

marcas = df["Marca"].value_counts().head(10).reset_index()
marcas.columns = ["Marca", "Quantidade"]
grafico3 = px.bar(marcas, x="Marca", y="Quantidade", title="10 marcas com mais produtos")

temporadas = df["Temporada"].value_counts().reset_index()
temporadas.columns = ["Temporada", "Quantidade"]
grafico4 = px.pie(temporadas, names="Temporada", values="Quantidade", title="Produtos por temporada")

grafico5 = px.box(df, x="Gênero", y="Preço", title="Preço por gênero")

correlacao = df[["Nota", "N_Avaliações", "Desconto", "Preço"]].corr()
grafico6 = px.imshow(correlacao, text_auto=".2f", title="Correlação entre variáveis")

# PARTE 3: montar a página
app = Dash(__name__)

app.layout = html.Div([
    html.H1("Dashboard E-commerce"),
    dcc.Graph(figure=grafico1),
    dcc.Graph(figure=grafico2),
    dcc.Graph(figure=grafico3),
    dcc.Graph(figure=grafico4),
    dcc.Graph(figure=grafico5),
    dcc.Graph(figure=grafico6),
])

if __name__ == "__main__":
    app.run(debug=True)