import pygame
from .level import Level
from .menu import Menu
from .player import Player
from .background import Background


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("Miguel o colecionador de moedas")
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = "menu"

        self.background = Background(self.screen)

        self.menu = Menu(self.screen)

        # audio
        pygame.mixer.init()
        pygame.mixer.music.load('./asset/15. Volcanic Crater.mid')
        pygame.mixer.music.set_volume(0.35)
        pygame.mixer.music.play(-1)# toca em loop

        # Som das moedas
        self.som_moeda = pygame.mixer.Sound('./asset/coin.mp3')
        self.som_moeda.set_volume(0.45)

        self.menu = Menu(self.screen)
        self.level = None
        self.player = None
        self.coins_collected = 0
        self.total_coins = 0
        self.time_limit = 30 # limite de tempo
        self.start_time = 0
        self.font = pygame.font.Font(None, 36)

    def start_game(self):
        # Para a música do menu quando a gameplay começar
        pygame.mixer.music.stop()
        # Toca musica in game
        pygame.mixer.music.load('./asset/24 game.mid')
        pygame.mixer.music.set_volume(0.25)
        pygame.mixer.music.play(-1)

        self.level = Level()
        self.player = Player(400, 500)
        self.coins_collected = 0
        self.total_coins = self.level.get_total_coins()
        self.start_time = pygame.time.get_ticks()
        self.state = "playing"

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Botão esquerdo
                    if self.state == "menu":
                        resposta = self.menu.checar_clique(event.pos)

                        if resposta == "iniciar":
                            self.start_game()
                        elif resposta == "sair":
                            self.running = False

            elif event.type == pygame.KEYDOWN:
                if self.state == "menu":
                    if event.key == pygame.K_RETURN:
                        self.start_game()

                elif self.state in ["game_over", "victory"]:
                    if event.key == pygame.K_RETURN:
                        # Quando volta ao menu, coloca a música para tocar novamente
                        pygame.mixer.music.load('./asset/15. Volcanic Crater.mid')
                        pygame.mixer.music.play(-1)
                        self.state = "menu"

        if self.state == "playing":
            keys = pygame.key.get_pressed()
            self.player.handle_input(keys)

    def update(self):
        if self.state != "playing":
            return

        # colisão física
        self.player.update_physics(self.level.platforms)

        # Colisão com as Moedas
        coins = self.level.get_coins()
        for coin in coins[:]:
            if self.player.rect.colliderect(coin.rect):
                coins.remove(coin)
                self.som_moeda.play()
                self.coins_collected += 1

        # Colisão com Inimigos (Condição de Derrota 1)
        enemies = self.level.get_enemies()
        for enemy in enemies:
            if self.player.rect.colliderect(enemy.rect):
                pygame.mixer.music.stop()
                pygame.mixer.music.load('./asset/lose.mp3')
                pygame.mixer.music.play(1)
                self.state = "game_over"
                return

        # Tempo (Condição de Derrota 2)
        elapsed = (pygame.time.get_ticks() - self.start_time) / 1000
        self.remaining_time = max(0, self.time_limit - elapsed)
        if self.remaining_time <= 0:
            pygame.mixer.music.stop()
            pygame.mixer.music.load('./asset/lose.mp3')
            pygame.mixer.music.play(1)
            self.state = "game_over"
            return

        # Condição de Vitória
        if self.coins_collected >= self.total_coins:
            pygame.mixer.music.stop()
            pygame.mixer.music.load('./asset/victory sound.mp3')
            pygame.mixer.music.play(1)
            self.state = "victory"

    def draw(self):
        if self.state == "menu":
            self.menu.draw()
        elif self.state in ["playing", "game_over", "victory"]:

            if hasattr(self, 'background') and self.background:
                self.background.desenhar()

            # desenha o cenário (Plataformas, Moedas, Inimigos) por cima do fundo
            self.level.draw(self.screen)

            #desenha o jogador por cima do cenário e do fundo
            self.player.draw(self.screen)

            #Desenha hud no topo de tudo
            self.draw_hud()

            if self.state == "game_over":
                self.draw_overlay("FIM DE JOGO!", "Pressione ENTER para voltar ao menu")
            elif self.state == "victory":
                self.draw_overlay("VITÓRIA!", "Pressione ENTER para voltar ao menu")

        pygame.display.flip()

    def draw_hud(self):
        score_text = self.font.render(f"Moedas: {self.coins_collected}/{self.total_coins}", True, (255, 255, 255))
        self.screen.blit(score_text, (10, 10))

        timer_text = self.font.render(f"Tempo: {int(self.remaining_time)}s", True, (255, 255, 255))
        self.screen.blit(timer_text, (650, 10))

    def draw_overlay(self, title, subtitle):
        overlay = pygame.Surface((800, 600))
        overlay.set_alpha(128)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))

        title_text = pygame.font.Font(None, 74).render(title, True, (255, 215, 0))
        subtitle_text = self.font.render(subtitle, True, (255, 255, 255))

        self.screen.blit(title_text, (400 - title_text.get_width() // 2, 200))
        self.screen.blit(subtitle_text, (400 - subtitle_text.get_width() // 2, 300))

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)