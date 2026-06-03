import pygame
from settings import *

class Boss(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        try:
            self.image = pygame.image.load(CAMINHO_BOSS).convert_alpha()
            self.image = pygame.transform.scale(self.image, (120, 120))
        except:
            self.image = pygame.Surface((120, 120))
            self.image.fill((50, 0, 50))
            
        self.rect = self.image.get_rect(topleft=(x, y))
        self.vivo = True
        
        # --- NOVAS LÓGICAS DO MEGAMAN ---
        # Velocidade que ele vai ficar rebatendo na sala
        self.velocidade_x = 7 
        self.velocidade_y = 7
        self.gravidade_morte = 0

    def morrer(self):
        self.vivo = False

    # Agora o update recebe as plataformas do level para saber onde bater
    def update(self, plataformas):
        if self.vivo:
            # Movimento Horizontal
            self.rect.x += self.velocidade_x
            for p in plataformas:
                if self.rect.colliderect(p.rect):
                    # Se bater na parede, inverte a direção (Rebate)
                    if self.velocidade_x > 0: 
                        self.rect.right = p.rect.left
                    elif self.velocidade_x < 0: 
                        self.rect.left = p.rect.right
                    self.velocidade_x *= -1 

            # Movimento Vertical
            self.rect.y += self.velocidade_y
            for p in plataformas:
                if self.rect.colliderect(p.rect):
                    # Se bater no teto ou no chão, inverte a direção
                    if self.velocidade_y > 0: 
                        self.rect.bottom = p.rect.top
                    elif self.velocidade_y < 0: 
                        self.rect.top = p.rect.bottom
                    self.velocidade_y *= -1 
        else:
            # Animação de cair girando quando morre
            self.gravidade_morte += GRAVIDADE
            self.rect.y += self.gravidade_morte
            self.image = pygame.transform.rotate(self.image, 5)