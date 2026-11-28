# Análisis de vehículos usados

Aplicación web creada con Streamlit para explorar anuncios de vehículos usados.

## Funcionalidades

- Vista previa de los datos.
- Histograma del odómetro.
- Gráfico de dispersión del precio frente al odómetro.
- Casillas para mostrar u ocultar cada gráfico.

Los gráficos excluyen los anuncios sin datos de odómetro.

## Herramientas

Python, pandas, Plotly y Streamlit.

## Archivos principales

- `app.py`: aplicación web.
- `vehicles_us.csv`: datos de los anuncios.
- `notebooks/EDA.ipynb`: análisis exploratorio.
- `requirements.txt`: dependencias de la aplicación.

## Ejecución local

Desde la carpeta del proyecto, con un entorno virtual activo:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
## Aplicación publicada

[Ver aplicación en Render](https://proyecto-vehiculos-alexis.onrender.com/)
