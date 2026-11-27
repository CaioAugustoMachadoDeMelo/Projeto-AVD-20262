# [IA] Copilot SDK - Apoio na construcao do dashboard Streamlit
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "parte_especifica" / "BankChurners_tratado.csv"
COMMON_OUT = ROOT / "out" / "parte_comum"

st.set_page_config(
    page_title="AVD - Clientes e evasao",
    page_icon="",
    layout="wide",
)

@st.cache_data
def load_data():
    df = pd.read_csv(DATA)
    df["Faixa_Etaria"] = pd.cut(
        df["Customer_Age"],
        bins=[20, 30, 40, 50, 60, 70, 80],
        labels=["20-29", "30-39", "40-49", "50-59", "60-69", "70-79"],
        include_lowest=True,
    )
    df["Faixa_Renda"] = df["Income_Category"]
    return df


df = load_data()

st.title("Perfil e comportamento dos clientes")

st.caption(
    "Pergunta de pesquisa: existe relação entre idade, renda, "
    "estado civil e categoria do cartão de crédito?"
)

with st.sidebar:
    st.header("Filtros")
    cards = st.multiselect(
        "Categoria do cartão",
        sorted(df["Card_Category"].unique()),
        default=sorted(df["Card_Category"].unique()),
    )
    genders = st.multiselect(
        "Sexo",
        sorted(df["Gender"].unique()),
        default=sorted(df["Gender"].unique()),
    )
    income = st.multiselect(
        "Faixa de renda",
        sorted(df["Income_Category"].unique()),
        default=sorted(df["Income_Category"].unique()),
    )
    age_range = st.slider(
        "Faixa etária",
        int(df["Customer_Age"].min()),
        int(df["Customer_Age"].max()),
        (int(df["Customer_Age"].min()), int(df["Customer_Age"].max())),
    )

filtered = df[
    df["Card_Category"].isin(cards)
    & df["Gender"].isin(genders)
    & df["Income_Category"].isin(income)
    & df["Customer_Age"].between(age_range[0], age_range[1])
]

tab_specific, tab_common = st.tabs(["Parte específica", "Parte comum"])

with tab_specific:
    col1, col2, col3, col4 = st.columns(4)
    churn = (filtered["Attrition_Flag"] == "Attrited Customer").mean()
    col1.metric("Clientes filtrados", f"{len(filtered):,}".replace(",", "."))
    col2.metric("Taxa de evasao", f"{churn:.1%}")
    col3.metric("Transacoes/media", f"{filtered['Total_Trans_Ct'].mean():.1f}")
    col4.metric("Renda desconhecida", f"{(filtered['Income_Category']=='Unknown').mean():.1%}")

    # [IA] ChatGPT - Apoio na integracao dos graficos do EDA
    st.subheader("Resultados da pergunta de pesquisa")

    pasta = ROOT / "out" / "parte_especifica"

    st.caption("Resultados do EDA sobre a base completa, sem os filtros do dashboard.")

    st.image(str(pasta / "associacoes_cramer.png"))
    st.image(str(pasta / "transacoes_por_categoria.png"))

    st.subheader("Exploracao")
    c1, c2 = st.columns(2)
    with c1:
        fig = px.histogram(
            filtered, x="Customer_Age", color="Attrition_Flag", nbins=20,
            barmode="overlay", opacity=0.68,
            title="Distribuicao de idade por status",
            labels={"Customer_Age": "Idade (anos)", "count": "Quantidade"},
        )
        fig.update_layout(legend_title_text="Status")
        st.plotly_chart(fig, width="stretch")
        st.caption(
            "O que mostra: distribuiçao de idade por status; insight: a evasao "
            "esta concentrada em faixas produtivas; escolha: histograma revela "
            "forma da distribuicao e permite comparacao direta."
        )

    with c2:
        fig = px.box(
            filtered, x="Attrition_Flag", y="Total_Trans_Amt",
            color="Attrition_Flag", notched=False,
            title="Valor das transacoes por status",
            labels={"Attrition_Flag": "Status", "Total_Trans_Amt": "Valor total de transacoes"},
        )
        st.plotly_chart(fig, width="stretch")
        st.caption(
            "O que mostra: distribuicao do valor transacionado; insight: clientes "
            "que evadem tendem a movimentar menos; escolha: boxplot compara "
            "mediana e dispersao sem esconder assimetrias."
        )

    c3, c4 = st.columns(2)
    with c3:
        counts = (
            filtered.groupby(["Card_Category", "Attrition_Flag"])
            .size().reset_index(name="Quantidade")
        )
        fig = px.bar(
            counts, x="Card_Category", y="Quantidade", color="Attrition_Flag",
            barmode="group",
            title="Status por categoria do cartao",
            labels={"Card_Category": "Categoria", "Quantidade": "Clientes"},
        )
        st.plotly_chart(fig, width="stretch")
        st.caption(
            "O que mostra: quantidade absoluta por categoria e status; insight: "
            "o cartao Blue concentra a maior parcela da evasao; escolha: barras "
            "sao adequadas para frequencias categorizadas."
        )

    with c4:
        fig = px.scatter(
            filtered.sample(min(2500, len(filtered)), random_state=42),
            x="Total_Trans_Ct", y="Total_Trans_Amt",
            color="Attrition_Flag", hover_data=["Customer_Age", "Card_Category"],
            title="Frequencia versus valor das transacoes",
            labels={"Total_Trans_Ct": "Quantidade de transacoes",
                    "Total_Trans_Amt": "Valor das transacoes"},
        )
        st.plotly_chart(fig, width="stretch")
        st.caption(
            "O que mostra: relacao de duas medidas quantitativas; insight: baixa "
            "frequencia e baixo valor aparecem com maior presença entre evadidos; "
            "escolha: dispersao permite observar combinacoes multivariadas."
        )

    st.subheader("Análise complementar de evasão")
    e1, e2 = st.columns(2)
    with e1:
        usage = (
            filtered.groupby("Attrition_Flag")
            [["Total_Trans_Ct", "Total_Trans_Amt", "Avg_Utilization_Ratio"]]
            .median().reset_index()
        )
        usage["Faixa"] = usage["Attrition_Flag"].replace({
            "Existing Customer": "Cliente ativo",
            "Attrited Customer": "Cliente evasivo",
        })
        fig = px.scatter(
            usage, x="Total_Trans_Ct", y="Total_Trans_Amt",
            size="Avg_Utilization_Ratio", color="Faixa",
            text="Faixa",
            title="Evasão está associada ao menor uso?",
            labels={"Total_Trans_Ct": "Mediana de transacoes",
                    "Total_Trans_Amt": "Mediana do valor"},
        )
        fig.update_traces(textposition="top center")
        st.plotly_chart(fig, width="stretch")
        st.caption(
            "O que mostra: medianas de uso entre clientes ativos e evasivos; "
            "insight: o menor volume financeiro e transacional separa os evadidos "
            "do perfil ativo; escolha: posicao destaca o contraste e tamanho "
            "apresenta a taxa de utilizaçao."
        )

    with e2:
        rate = (
            filtered.assign(evadido=filtered["Attrition_Flag"] == "Attrited Customer")
            .groupby("Faixa_Etaria", observed=True)["evadido"].mean()
            .mul(100).reset_index(name="Taxa")
        )
        fig = px.bar(
            rate, x="Faixa_Etaria", y="Taxa", text="Taxa",
            title="Taxa de evasao por faixa etaria",
            labels={"Faixa_Etaria": "Faixa etaria", "Taxa": "Taxa de evasao (%)"},
            color="Taxa", color_continuous_scale="Reds",
        )
        fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        st.plotly_chart(fig, width="stretch")
        st.caption(
            "O que mostra: proporcao evadida dentro de cada faixa; insight: a "
            "taxa varia por idade e permite priorizar grupos de acompanhamento; "
            "escolha: barras ordenadas destacam a faixa com maior proporcao."
        )

    with st.expander("Dados utilizados"):
        st.dataframe(filtered.head(500), width="stretch", hide_index=True)

with tab_common:
    st.subheader("Parte comum - Wine Quality RED")
    k_livre = COMMON_OUT / "cotovelo_kmeans.csv"
    if k_livre.exists():
        c1, c2 = st.columns(2)
        elbow = pd.read_csv(k_livre)
        fig = px.line(elbow, x="k", y="inertia", markers=True,
                      title="Metodo do Cotovelo",
                      labels={"k": "Numero de clusters", "inertia": "Inercia"})
        c1.plotly_chart(fig, width="stretch")
        fig = px.line(elbow, x="k", y="silhouette", markers=True,
                      title="Indice de silhueta",
                      labels={"k": "Numero de clusters", "silhouette": "Silhueta"})
        c2.plotly_chart(fig, width="stretch")

        livre_png = COMMON_OUT / "clusters_livre.png"
        fixo_png = COMMON_OUT / "clusters_fixo.png"
        cm_livre = COMMON_OUT / "matriz_confusao_livre.png"
        cm_fixo = COMMON_OUT / "matriz_confusao_fixo.png"
        c3, c4 = st.columns(2)
        if livre_png.exists():
            c3.image(str(livre_png), caption="K-Means - passada livre")
        if fixo_png.exists():
            c4.image(str(fixo_png), caption="K-Means - passada fixa")
        c5, c6 = st.columns(2)
        if cm_livre.exists():
            c5.image(str(cm_livre), caption="Matriz de confusao - livre")
        if cm_fixo.exists():
            c6.image(str(cm_fixo), caption="Matriz de confusao - fixa")
    else:
        st.warning("Execute src/parte_comum/kmeans_metricas.py para gerar os resultados da parte comum.")
