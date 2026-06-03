import pygame, sys
from settings import *
from level import Level

pygame.init()
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Dark Forest: Shadow Sentinel")
clock = pygame.time.Clock()

fonte_titulo = pygame.font.SysFont("Arial", 80, bold=True)
fonte_texto = pygame.font.SysFont("Arial", 35, bold=True)
fonte_pequena = pygame.font.SysFont("Arial", 20)

estado = "MENU"
level = Level(tela)
fundo_menu_x = 0

menu_opcoes = ["Continue", "New Game", "Load Game", "Settings", "Credits"]
opcao_selecionada = 1 

# --- VARIÁVEIS DE CONFIGURAÇÃO GLOBAIS ---
config_brilho = 60       # <-- COMEÇA ESCURO AGORA (60%)
config_som_ambiente = 100
config_som_acoes = 100
config_timer = True

opcao_selecionada_settings = 0

while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT: 
            pygame.quit(); sys.exit()
            
        if evento.type == pygame.KEYDOWN:
            if estado == "MENU":
                if evento.key == pygame.K_UP:
                    opcao_selecionada = (opcao_selecionada - 1) % len(menu_opcoes)
                elif evento.key == pygame.K_DOWN:
                    opcao_selecionada = (opcao_selecionada + 1) % len(menu_opcoes)
                elif evento.key == pygame.K_RETURN:
                    selecao = menu_opcoes[opcao_selecionada]
                    if selecao == "New Game" or selecao == "Continue":
                        if selecao == "New Game":
                            level = Level(tela)
                        estado = "JOGANDO"
                        level.mostrar_timer = config_timer 
                    elif selecao == "Settings":
                        estado = "SETTINGS"
                        opcao_selecionada_settings = 0

            elif estado == "SETTINGS":
                if evento.key == pygame.K_UP:
                    opcao_selecionada_settings = (opcao_selecionada_settings - 1) % 5
                elif evento.key == pygame.K_DOWN:
                    opcao_selecionada_settings = (opcao_selecionada_settings + 1) % 5
                
                elif evento.key == pygame.K_LEFT:
                    if opcao_selecionada_settings == 0: 
                        # Limite mínimo agora é 10%
                        config_brilho = max(10, config_brilho - 10) 
                    elif opcao_selecionada_settings == 1: 
                        config_som_ambiente = max(0, config_som_ambiente - 10)
                    elif opcao_selecionada_settings == 2: 
                        config_som_acoes = max(0, config_som_acoes - 10)
                    elif opcao_selecionada_settings == 3: 
                        config_timer = not config_timer
                
                elif evento.key == pygame.K_RIGHT:
                    if opcao_selecionada_settings == 0: 
                        # Limite máximo agora é 140%
                        config_brilho = min(140, config_brilho + 10) 
                    elif opcao_selecionada_settings == 1: 
                        config_som_ambiente = min(100, config_som_ambiente + 10)
                    elif opcao_selecionada_settings == 2: 
                        config_som_acoes = min(100, config_som_acoes + 10)
                    elif opcao_selecionada_settings == 3: 
                        config_timer = not config_timer
                
                elif evento.key == pygame.K_RETURN:
                    if opcao_selecionada_settings == 4: 
                        estado = "MENU"

            elif estado == "JOGANDO":
                if evento.key == pygame.K_ESCAPE:
                    estado = "MENU"

            elif estado == "VITORIA":
                if evento.key == pygame.K_RETURN:
                    estado = "MENU"

    tela.fill((0, 0, 0))

    # --- DESENHO DAS TELAS ---
    if estado == "MENU" or estado == "SETTINGS":
        fundo_menu_x -= 1
        if fundo_menu_x <= -LARGURA: fundo_menu_x = 0
        tela.blit(level.fundo, (fundo_menu_x, 0))
        tela.blit(level.fundo, (fundo_menu_x + LARGURA, 0))
        
        pelicula = pygame.Surface((LARGURA, ALTURA))
        pelicula.set_alpha(180) 
        pelicula.fill((0, 0, 0))
        tela.blit(pelicula, (0, 0))

        if estado == "MENU":
            titulo_sombra = fonte_titulo.render("DARK FOREST", True, (100, 0, 100))
            titulo = fonte_titulo.render("DARK FOREST", True, (255, 105, 180)) 
            tela.blit(titulo_sombra, (LARGURA//2 - titulo.get_width()//2 + 5, 85))
            tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 80))

            for i, opcao in enumerate(menu_opcoes):
                cor = (255, 105, 180) if i == opcao_selecionada else (120, 120, 120)
                texto_final = f"> {opcao} <" if i == opcao_selecionada else opcao
                txt_render = fonte_texto.render(texto_final, True, cor)
                tela.blit(txt_render, (LARGURA//2 - txt_render.get_width()//2, 230 + i * 50))

        elif estado == "SETTINGS":
            titulo_sombra = fonte_titulo.render("CONFIGURAÇÕES", True, (100, 0, 100))
            titulo = fonte_titulo.render("CONFIGURAÇÕES", True, (255, 105, 180)) 
            tela.blit(titulo_sombra, (LARGURA//2 - titulo.get_width()//2 + 5, 55))
            tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 50))

            texto_timer_str = "Ligado" if config_timer else "Desligado"
            opcoes_settings = [
                f"Brilho: {config_brilho}%",
                f"Som Ambiente: {config_som_ambiente}%",
                f"Som de Ações: {config_som_acoes}%",
                f"Timer: {texto_timer_str}",
                "Voltar"
            ]

            for i, opcao in enumerate(opcoes_settings):
                cor = (255, 105, 180) if i == opcao_selecionada_settings else (120, 120, 120)
                if i == opcao_selecionada_settings and i < 4:
                    texto_final = f"<  {opcao}  >" 
                elif i == opcao_selecionada_settings:
                    texto_final = f"> {opcao} <"
                else:
                    texto_final = opcao
                
                txt_render = fonte_texto.render(texto_final, True, cor)
                tela.blit(txt_render, (LARGURA//2 - txt_render.get_width()//2, 200 + i * 60))

    elif estado == "JOGANDO":
        level.run()
        if level.vitoria:
            estado = "VITORIA"

    elif estado == "VITORIA":
        tela.blit(level.fundo, (0, 0)) 
        txt_vitoria = fonte_titulo.render("BOSS DERROTADO!", True, (255, 215, 0))
        tela.blit(txt_vitoria, (LARGURA//2 - txt_vitoria.get_width()//2, ALTURA//2 - 100))
        txt_voltar = fonte_texto.render("Pressione ENTER para Voltar ao Menu", True, (255, 255, 255))
        tela.blit(txt_voltar, (LARGURA//2 - txt_voltar.get_width()//2, ALTURA//2 + 50))

    # ==========================================
    # APLICA O BRILHO (NOVA LÓGICA ATÉ 140%)
    # ==========================================
    if config_brilho < 100:
        # Menor que 100%: Escurece a tela (Preto)
        pelicula_brilho = pygame.Surface((LARGURA, ALTURA))
        pelicula_brilho.fill((0, 0, 0))
        alpha = int(255 * (100 - config_brilho) / 100)
        pelicula_brilho.set_alpha(alpha)
        tela.blit(pelicula_brilho, (0, 0))
        
    elif config_brilho > 100:
        # Maior que 100%: Clareia a tela (Branco)
        pelicula_brilho = pygame.Surface((LARGURA, ALTURA))
        pelicula_brilho.fill((255, 255, 255))
        alpha = int(255 * (config_brilho - 100) / 100)
        pelicula_brilho.set_alpha(alpha)
        tela.blit(pelicula_brilho, (0, 0))

    pygame.display.flip()
    clock.tick(FPS)