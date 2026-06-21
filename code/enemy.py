import random
import math
from entity import Entity


class Enemy(Entity):
    def __init__(self, largura, altura):
        # bordas
        lado = random.choice(['cima', 'baixo', 'esquerda', 'direita'])
        if lado == 'cima':
            x = random.randint(0, largura)
            y = -20
        elif lado == 'baixo':
            x = random.randint(0, largura)
            y = altura + 20
        elif lado == 'esquerda':
            x = -20
            y = random.randint(0, altura)
        else:
            x = largura + 20
            y = random.randint(0, altura)

        super().__init__(x, y, 20, 20, (255, 0, 0))
        self.velocidade = 3

    def update(self, jogador):
        dx = jogador.rect.centerx - self.rect.centerx
        dy = jogador.rect.centery - self.rect.centery
        distancia = math.sqrt(dx ** 2 + dy ** 2)

        if distancia > 0:
            self.rect.x += (dx / distancia) * self.velocidade
            self.rect.y += (dy / distancia) * self.velocidade