# 🛍️ Sistema de Recomendação de E-commerce

Um sistema interativo de recomendação de produtos para e-commerce, com interface visual desenvolvida em Streamlit e motor de recomendação baseado no algoritmo de Machine Learning **KNN (K-Nearest Neighbors)**.

Este projeto foi desenvolvido como parte de um trabalho acadêmico de Machine Learning.

## 🚀 Como Executar o Projeto Localmente

Siga os passos abaixo para rodar a aplicação no seu computador:

### 1. Clonar o Repositório

git clone [https://github.com/JoaoMGDev/Sistema-de-recomenda-o-E-commerce.git](https://github.com/JoaoMGDev/Sistema-de-recomenda-o-E-commerce.git)
cd Sistema-de-recomenda-o-E-commerce

### 2. Instalar as Dependências

Certifique-se de ter o Python instalado e rode o comando:

pip install streamlit pandas pillow scikit-learn scipy

ou

pip install -r requirements.txt

### 3. Rodar a Aplicação

Execute o comando na raiz do projeto:

streamlit run app/view.py

(A aplicação abrirá automaticamente no seu navegador padrão).


### 🏗️ Estrutura do Projeto (MVC)

## O projeto segue uma arquitetura organizada e didática:

    app/model.py: Camada de Dados. Contém a lógica de carregamento da matriz de recomendação e o treinamento do modelo KNN (NearestNeighbors) usando a métrica cosine.

    app/controller.py: Camada de Lógica. Processa os nomes dos produtos, interage com o modelo e faz o mapeamento de fotos e descrições dos produtos.

    app/view.py: Camada de Interface. Desenvolvida em Streamlit, exibe a vitrine de produtos e os detalhes com o modal de recomendação.

    data/: Contém os datasets (CSVs) e as imagens dos produtos.

    .ipynb: Notebooks contendo as etapas obrigatórias do trabalho: pré-processamento, extração de padrões (modelo) e pós-processamento.
