import pygame
from .entity import Entity


class Player(Entity):
    def __init__(self, x, y):
        super().__init__(x, y, 40, 50, (0, 255, 0))
        self.speed = 5
        self.jump_force = -12
        self.gravity = 0.5
        self.on_ground = False
        self.vx = 0

        #  Sprite do jogador
        self.spritesheet = pygame.image.load('./asset/Slime2.png').convert_alpha()

        quantidade_de_colunas = 6
        largura_corte = self.spritesheet.get_width() // quantidade_de_colunas
        altura_corte = self.spritesheet.get_height() // 4

        self.frames = []
        y_corte = 0  # olhando para frente

        for i in range(quantidade_de_colunas):
            local_do_corte = pygame.Rect(i * largura_corte, y_corte, largura_corte, altura_corte)
            frame_recortado = self.spritesheet.subsurface(local_do_corte)

            frame_recortado = pygame.transform.scale(frame_recortado, (80, 80))
            self.frames.append(frame_recortado)

        self.frame_atual = 0
        self.velocidade_animacao = 0.15

    def handle_input(self, keys):
        self.vx = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vx = -self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vx = self.speed

        if (keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]) and self.on_ground:
            self.vy = self.jump_force
            self.on_ground = False

    def update_physics(self, platforms):
        # Aplica gravidade
        self.vy += self.gravity
        if self.vy > 10:
            self.vy = 10

        # Movimento e colisão horizontal com as bordas da janela
        self.rect.x += self.vx
        if self.rect.left < 0: self.rect.left = 0
        if self.rect.right > 800: self.rect.right = 800

        # Movimento vertical
        self.rect.y += self.vy
        self.on_ground = False

        # Chão básico da tela
        if self.rect.bottom >= 560:
            self.rect.bottom = 560
            self.vy = 0
            self.on_ground = True

        # Colisão com plataformas elevadas
        for plat in platforms:
            if self.rect.colliderect(plat.rect):
                # Se o jogador estiver caindo em cima de uma plataforma
                if self.vy > 0 and self.rect.bottom <= plat.rect.top + self.vy + 1:
                    self.rect.bottom = plat.rect.top
                    self.vy = 0
                    self.on_ground = True

    def draw(self, screen):
        # Avança a animação em loop
        self.frame_atual += self.velocidade_animacao
        if self.frame_atual >= len(self.frames):
            self.frame_atual = 0

        # Pega a imagem do frame atual do Slime
        imagem_atual = self.frames[int(self.frame_atual)]

        screen.blit(imagem_atual, self.rect)