from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

ruta = Path(__file__).parent / "vehicles_us.csv"
car_data = pd.read_csv(ruta)

st.header("Análisis de vehículos usados")

st.write(
    "Explora los precios y la distancia recorrida de los vehículos anunciados."
)

st.dataframe(car_data.head())

datos_grafico = car_data.dropna(subset=["odometer"])

if st.checkbox("Mostrar histograma del odómetro"):
    fig = px.histogram(
        datos_grafico,
        x="odometer",
        nbins=50,
        title="Distribución de la distancia recorrida",
        labels={"odometer": "Odómetro"}
    )
    fig.update_layout(yaxis_title="Cantidad de anuncios")
    st.plotly_chart(fig)
if st.checkbox("Mostrar relación entre odómetro y precio"):
    fig_scatter = px.scatter(
        datos_grafico,
        x="odometer",
        y="price",
        title="Precio según la distancia recorrida",
        labels={
            "odometer": "Odómetro",
            "price": "Precio"
        },
        opacity=0.4
    )
    st.plotly_chart(fig_scatter)