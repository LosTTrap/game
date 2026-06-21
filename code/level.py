from .entityFactory import Coin, Enemy, Platform


class Level:
    def __init__(self):
        self.coins = []
        self.enemies = []
        self.platforms = []
        self.generate_level()

    def generate_level(self):
        coin_positions = [
            (150, 520), (450, 520),  # Moedas no chão
            (350, 370),              # Plataforma central inferior
            (620, 420),              # Plataforma da direita inferior
            (220, 270), (550, 270),  # Plataformas do meio (esquerda e direita)
            (100, 200), (400, 150)   # Plataforma mais alta e esquerda alta
        ]

        for pos in coin_positions:
            self.coins.append(Coin(pos[0], pos[1]))

        #  inimigos
        enemy_positions = [(300, 520), (550, 520), (200, 420)]
        for pos in enemy_positions:
            self.enemies.append(Enemy(pos[0], pos[1]))

        #plataformas
        platform_positions = [
            (250, 400, 200, 20),
            (550, 450, 150, 20),
            (150, 300, 150, 20),
            (500, 300, 150, 20),
            (350, 200, 120, 20),
            (0, 480, 80, 15),
            (720, 480, 80, 15)
        ]

        for plat in platform_positions:
            self.platforms.append(Platform(plat[0], plat[1], plat[2], plat[3]))

    def get_total_coins(self):
        return len(self.coins)

    def get_coins(self):
        return self.coins

    def get_enemies(self):
        return self.enemies

    def draw(self, screen):
        for platform in self.platforms:
            platform.draw(screen)
        for coin in self.coins:
            coin.draw(screen)
        for enemy in self.enemies:
            enemy.update()
            enemy.draw(screen)