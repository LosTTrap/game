import pygame
from .entity import Entity


class Coin(Entity):
    def __init__(self, x, y):
        # Inicializa a entidade base
        super().__init__(x, y, 30, 30, (255, 215, 0))
        self.collected = False

        self.frames = []
        # Carrega as 10 imagens para animação da moeda
        for i in range(1, 11):
            img = pygame.image.load(f'./asset/coin{i}.png').convert_alpha()
            img = pygame.transform.scale(img, (30, 30))
            self.frames.append(img)

        self.frame_atual = 0
        self.velocidade_animacao = 0.2  # Controla a velocidade

    def draw(self, screen):
        if not self.collected:
            self.frame_atual += self.velocidade_animacao
            # Loop
            if self.frame_atual >= len(self.frames):
                self.frame_atual = 0

            imagem_para_desenhar = self.frames[int(self.frame_atual)]

            screen.blit(imagem_para_desenhar, self.rect)

class Enemy(Entity):
    def __init__(self, x, y, width=20, height=20):
        super().__init__(x, y, width, height, (200, 0, 0))

        self.spritesheet = pygame.image.load('./asset/slime enemy.png').convert_alpha()

        quantidade_de_colunas = 6
        largura_corte = self.spritesheet.get_width() // quantidade_de_colunas
        altura_corte = self.spritesheet.get_height() // 4

        self.frames = []

        y_corte = 0

        for i in range(quantidade_de_colunas):
            # Recorta o quadrado do frame
            local_do_corte = pygame.Rect(i * largura_corte, y_corte, largura_corte, altura_corte)
            frame_recortado = self.spritesheet.subsurface(local_do_corte)

            # Redimensiona para o tamanho
            frame_recortado = pygame.transform.scale(frame_recortado, (90, 90))
            self.frames.append(frame_recortado)

        self.frame_atual = 0
        self.velocidade_animacao = 0.1

        # até onde o slime anda
        self.speed = 2
        self.direction = 1
        self.start_x = x
        self.range = 80

    def update(self):
        self.rect.x += self.speed * self.direction
        if self.rect.x > self.start_x + self.range:
            self.direction = -1
        elif self.rect.x < self.start_x - self.range:
            self.direction = 1

    def draw(self, screen):
        #avança a animação em loop
        self.frame_atual += self.velocidade_animacao
        if self.frame_atual >= len(self.frames):
            self.frame_atual = 0

        imagem_atual = self.frames[int(self.frame_atual)]

        # Renderiza o slime na tela
        screen.blit(imagem_atual, self.rect)


class Platform(Entity):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, (100, 100, 150))