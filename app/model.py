import pandas as pd
from scipy.sparse import csr_matrix
from sklearn.neighbors import NearestNeighbors
import streamlit as st
from pathlib import Path

@st.cache_data
def carregar_dados():
    """Lê a matriz de E-commerce usando caminho absoluto dinâmico."""
    diretorio_atual = Path(__file__).parent
    caminho_csv = diretorio_atual.parent / 'data' / 'matriz_recomendacao_final.csv'
    
    return pd.read_csv(caminho_csv, index_col='product_name')

@st.cache_resource
def treinar_modelo(_df):
    """Instancia e treina o modelo KNN usando a matriz esparsa."""
    matriz_esparsa = csr_matrix(_df.values)
    modelo = NearestNeighbors(metric='cosine', algorithm='brute')
    modelo.fit(matriz_esparsa)
    return modelo