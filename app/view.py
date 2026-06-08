import streamlit as st
from PIL import Image
from pathlib import Path 
from controller import buscar_recomendacoes, obter_detalhes_produto

st.set_page_config(page_title="E-commerce", page_icon="🛍️", layout="wide")

def exibir_imagem_segura(caminho_imagem_str):
    """
    Função à prova de falhas para carregar imagens locais no Windows.
    Garante que o Pillow receba o caminho exato e normalizado.
    """
    try:
        caminho_objeto = Path(caminho_imagem_str)
        imagem = Image.open(caminho_objeto)
        st.image(imagem, use_container_width=True)
    except Exception as e:
        st.warning(f"Erro ao abrir imagem ({str(e)}). Caminho: {caminho_imagem_str}")


@st.dialog("Detalhes do Produto", width="large")
def modal_produto(nome_do_produto):
    detalhes = obter_detalhes_produto(nome_do_produto)

    col_img, col_info = st.columns([1, 1.5])
    
    with col_img:
        exibir_imagem_segura(detalhes["imagem"])
        
    with col_info:
        st.title(detalhes["nome"])
        st.markdown(f"### R$ {detalhes['preco']:.2f}")
        st.success("💳 Em até 10x sem juros | 🚚 Frete Grátis")
        st.write(detalhes["descricao"])
    
    st.divider()
    
    st.subheader("🛒 Quem comprou também levou:")
    
    recomendacoes = buscar_recomendacoes(nome_do_produto, n_recomendacoes=2)
    
    if recomendacoes:
        colunas_ui = st.columns(len(recomendacoes))
        for i, item in enumerate(recomendacoes):
            detalhe_vizinho = obter_detalhes_produto(item['nome'])
            
            with colunas_ui[i]:
                exibir_imagem_segura(detalhe_vizinho["imagem"])
                st.info(f"**{item['nome']}**")
                st.caption(f"🔥 Relevância: {item['similaridade']:.1f}%")
    else:
        st.warning("Produto não encontrado no motor de recomendação.")

st.title("🛍️ E-commerce da Jac")
st.markdown("Bem-vindo! Clique em um produto para ver os detalhes.")
st.write("") 

produtos_vitrine = [
    'Motosserra a Gasolina 50cc',
    'Capa de Edredom Casal Lisa Branca',
    'Base de Refrigeração para Console',
    'Pá Bico Reta com Cabo',
    'Pen Drive 64GB USB 3.0'
]

linha1_col1, linha1_col2, linha1_col3 = st.columns(3)
linha2_col1, linha2_col2, linha2_col3 = st.columns(3)

def renderizar_produto_vitrine(coluna, nome_produto, chave_botao):
    detalhes = obter_detalhes_produto(nome_produto)
    with coluna:
        exibir_imagem_segura(detalhes["imagem"])
        st.write(f"#### {detalhes['nome']}")
        st.write(f"**R$ {detalhes['preco']:.2f}**")
        if st.button("Ver Produto", key=chave_botao, use_container_width=True):
            modal_produto(nome_produto)

renderizar_produto_vitrine(linha1_col1, produtos_vitrine[0], "btn0")
renderizar_produto_vitrine(linha1_col2, produtos_vitrine[1], "btn1")
renderizar_produto_vitrine(linha1_col3, produtos_vitrine[2], "btn2")
renderizar_produto_vitrine(linha2_col1, produtos_vitrine[3], "btn3")
renderizar_produto_vitrine(linha2_col2, produtos_vitrine[4], "btn4")