import matplotlib.pyplot as plt
from PIL import Image
import requests
from io import BytesIO

def exibir_logo_intel_do_link(url_logo):
    """
    Baixa o logo da Intel de uma URL e o exibe usando Matplotlib e Pillow.
    
    :param url_logo: A URL da imagem do logo.
    """
    
    print(f"Buscando a imagem do logo da Intel em: {url_logo}")

    try:
        # 1. Buscar a imagem usando a biblioteca requests
        response = requests.get(url_logo)
        # Levanta um erro para códigos de status ruins (4xx ou 5xx)
        response.raise_for_status() 

        # 2. Carregar a imagem para o Pillow (PIL) a partir do conteúdo binário
        # Usamos BytesIO para tratar o conteúdo como um arquivo em memória
        imagem = Image.open(BytesIO(response.content))

        # 3. Exibir a imagem usando Matplotlib
        
        # Cria uma figura e um eixo (Figure e Axes)
        fig, ax = plt.subplots(figsize=(8, 4))
        
        # Exibe a imagem no eixo. 'imagem' é convertida para um array numpy.
        ax.imshow(imagem)
        
        # Remove os eixos e ticks para uma visualização limpa da imagem
        ax.axis('off') 
        
        # Título da figura
        plt.title("Logo da Intel", fontsize=14)
        
        # Ajusta o layout para garantir que nada seja cortado
        plt.tight_layout()
        
        # Mostra a janela com a imagem
        plt.show()

    except requests.exceptions.RequestException as e:
        print(f"\n❌ ERRO ao baixar a imagem: Verifique o link ou sua conexão.")
        print(f"Detalhes do erro: {e}")
    except Exception as e:
        print(f"\n❌ Ocorreu um erro ao processar ou exibir a imagem.")
        print(f"Detalhes do erro: {e}")

# --- URL do Logo da Intel ---
# Um link de exemplo para um logo moderno da Intel. URLs de imagens podem mudar.
URL_INTEL_LOGO = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRtGx05O1Jr9TmMAQm_LZc0KWr7y_LVTb7WaQ&s"

# Executa a função
exibir_logo_intel_do_link(URL_INTEL_LOGO)

print("\n✅ O programa terminou a execução.")