import pygame


class Background:
    def __init__(self, tela):
        self.tela = tela

        # Carrega a imagem de fundo
        self.imagem = pygame.image.load('./asset/7.png')
        self.imagem = pygame.transform.scale(self.imagem, (800, 600))

    def desenhar(self):
        self.tela.blit(self.imagem, (0, 0))