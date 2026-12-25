import pandas as pd
import streamlit as st

from joblib import load

from notebooks.src.config import DADOS_TRATADOS, MODELO_FINAL

@st.cache_data
def carregar_dados():
    return pd.read_parquet(DADOS_TRATADOS)


@st.cache_resource
def carregar_modelo():
    return load(MODELO_FINAL)


df = carregar_dados()
modelo = carregar_modelo()

st.title("Previsão de atrito")

with st.container(border=True):
    st.write("### Informações pessoais")

    #a fazer

with st.container(border=True):
    st.write("### Rotina na empresa")

    #a fazer