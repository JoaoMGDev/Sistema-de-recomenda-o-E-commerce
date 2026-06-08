from model import carregar_dados, treinar_modelo
import random
from pathlib import Path

def buscar_recomendacoes(nome_do_produto, n_recomendacoes=3):
    """
    Controla o fluxo: pega o produto, aciona o modelo e formata o resultado.
    """
    df_modelo = carregar_dados()
    modelo_knn = treinar_modelo(df_modelo)
    
    try:
        produto_idx = df_modelo.index.get_loc(nome_do_produto)
    except KeyError:
        return [] 
        
    distancias, vizinhos = modelo_knn.kneighbors(
        df_modelo.iloc[produto_idx, :].values.reshape(1, -1), 
        n_neighbors=n_recomendacoes + 1
    )
    
    recomendacoes = []
    for i in range(1, len(distancias.flatten())):
        nome_vizinho = df_modelo.index[vizinhos.flatten()[i]]
        similaridade = (1 - distancias.flatten()[i]) * 100
        
        recomendacoes.append({
            "nome": nome_vizinho,
            "similaridade": similaridade
        })
        
    return recomendacoes

def obter_detalhes_produto(nome_produto):
    """
    Retorna imagens, descrições e preços mockados, usando Pathlib 
    para garantir que as imagens locais sempre sejam encontradas.
    Inclui normalização de barras para Windows.
    """
    nome_processado = nome_produto.strip().lower()
    
    random.seed(nome_processado)
    preco = random.uniform(49.90, 899.90)
    
    diretorio_atual = Path(__file__).parent
    pasta_imagens = diretorio_atual.parent / 'data' / 'images'
    
    imagens_vitrine = {
        'motosserra a gasolina 50cc': (pasta_imagens / 'motosserra.jpg').as_posix(),
        'capa de edredom casal lisa branca': (pasta_imagens / 'edredom.jpg').as_posix(),
        'base de refrigeração para console': (pasta_imagens / 'base_note.jpg').as_posix(),
        'pá bico reta com cabo': (pasta_imagens / 'pa.jpg').as_posix(),
        'pen drive 64gb usb 3.0': (pasta_imagens / 'pendrive.jpg').as_posix(),
        
        'mangueira expansível 15 metros': (pasta_imagens / 'mangueira.jpg').as_posix(),
        'kit de jardinagem 3 peças': (pasta_imagens / 'kit_jardim.jpg').as_posix(),
        'controle joystick sem fio bluetooth preto': (pasta_imagens / 'joystick.jpg').as_posix(),
        'adaptador wi-fi usb dual band': (pasta_imagens / 'adaptador.jpg').as_posix(),
        'ssd kingston 480gb sata iii': (pasta_imagens / 'ssd.jpg').as_posix(),
        'webcam full hd 1080p com microfone': (pasta_imagens / 'webcam.jpg').as_posix(),
        'manta sofá decorativa cru com franjas': (pasta_imagens / 'manta.jpg').as_posix(),
        'jogo de cama queen 4 peças estampado': (pasta_imagens / 'jogo_cama.jpg').as_posix()
    }
    
    descricoes_vitrine = {
        'motosserra a gasolina 50cc': 'Potência e durabilidade para trabalhos pesados.',
        'mangueira expansível 15 metros': 'Mangueira super prática.',
        'kit de jardinagem 3 peças': 'Kit completo para cuidar das suas plantas.'
    }
    
    caminho_imagem_padrao = (pasta_imagens / 'sem_foto.jpg').as_posix()
    
    imagem_path_string = imagens_vitrine.get(nome_processado, caminho_imagem_padrao)
    
    descricao_padrao = "Excelente produto com ótimo custo-benefício."
    descricao = descricoes_vitrine.get(nome_processado, descricao_padrao)
    
    return {
        "nome": nome_produto, 
        "preco": preco,
        "imagem": imagem_path_string, 
        "descricao": descricao
    }