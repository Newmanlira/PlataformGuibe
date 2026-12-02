import os

# Configurações da Tela
LARGURA = 800
ALTURA = 600
FPS = 60

# Física
GRAVIDADE = 1.3
FORCA_PULO = -23
VELOCIDADE_JOGADOR = 8

# Dash
VELOCIDADE_DASH = 22
DURACAO_DASH = 10
COOLDOWN_DASH = 40

# Cores
COR_PLATAFORMA = (50, 70, 50)

# Caminhos dos Arquivos
DIRETORIO_ATUAL = os.path.dirname(__file__)
CAMINHO_FUNDO = os.path.join(DIRETORIO_ATUAL, "fundo_floresta.png")
CAMINHO_SPRITE = os.path.join(DIRETORIO_ATUAL, "AnimationSheet.png")
CAMINHO_BOSS = os.path.join(DIRETORIO_ATUAL, "boss.png")
CAMINHO_CHAO = os.path.join(DIRETORIO_ATUAL, "chao.png")

# --- NOVAS IMAGENS ---
CAMINHO_CARTOLA = os.path.join(DIRETORIO_ATUAL, "cartola sem fundo.png")
CAMINHO_ITEM_PULO = os.path.join(DIRETORIO_ATUAL, "Pulo duplo1.png")