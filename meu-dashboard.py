
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

# PARTE 1: ler o arquivo CSV
df = pd.read_csv("ecommerce_estatistica.csv")

# PARTE 2: montar a página
app = Dash(__name__)

app.layout = html.Div([
    html.H1("Dashboard E-commerce"),

    html.H3("Filtrar por gênero"),

    dcc.Dropdown(
        id="filtro-genero",
        options=[
            {"label": "Todos", "value": "Todos"}
        ] + [
            {"label": genero, "value": genero}
            for genero in sorted(df["Gênero"].dropna().unique())
        ],
        value="Todos",
        clearable=False
    ),

    dcc.Graph(id="grafico1"),
    dcc.Graph(id="grafico2"),
    dcc.Graph(id="grafico3"),
    dcc.Graph(id="grafico4"),
    dcc.Graph(id="grafico5"),
    dcc.Graph(id="grafico6"),
])


# PARTE 3: criar a interatividade com callback

@app.callback(
    Output("grafico1", "figure"),
    Output("grafico2", "figure"),
    Output("grafico3", "figure"),
    Output("grafico4", "figure"),
    Output("grafico5", "figure"),
    Output("grafico6", "figure"),

    Input("filtro-genero", "value")
)

def atualizar_graficos(genero):

    # Filtrar os dados
    if genero == "Todos":
        dados = df
    else:
        dados = df[df["Gênero"] == genero]

    # Gráfico 1: distribuição dos preços
    grafico1 = px.histogram(
        dados,
        x="Preço",
        title="Distribuição dos preços"
    )

    # Gráfico 2: preço x nota
    grafico2 = px.scatter(
        dados,
        x="Preço",
        y="Nota",
        title="Preço x Nota"
    )

    # Gráfico 3: 10 marcas com mais produtos
    marcas = dados["Marca"].value_counts().head(10).reset_index()
    marcas.columns = ["Marca", "Quantidade"]

    grafico3 = px.bar(
        marcas,
        x="Marca",
        y="Quantidade",
        title="10 marcas com mais produtos"
    )

    # Gráfico 4: produtos por temporada
    temporadas = dados["Temporada"].value_counts().reset_index()
    temporadas.columns = ["Temporada", "Quantidade"]

    grafico4 = px.pie(
        temporadas,
        names="Temporada",
        values="Quantidade",
        title="Produtos por temporada"
    )

    # Gráfico 5: preço por gênero
    grafico5 = px.box(
        dados,
        x="Gênero",
        y="Preço",
        title="Preço por gênero"
    )

    # Gráfico 6: correlação entre variáveis
    correlacao = dados[
        ["Nota", "N_Avaliações", "Desconto", "Preço"]
    ].corr()

    grafico6 = px.imshow(
        correlacao,
        text_auto=".2f",
        title="Correlação entre variáveis"
    )

    return (
        grafico1,
        grafico2,
        grafico3,
        grafico4,
        grafico5,
        grafico6
    )


if __name__ == "__main__":
    app.run(debug=True)
