import pygame


class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.font_title = pygame.font.Font(None, 60)
        self.font_sub = pygame.font.Font(None, 36)

        # Carrega e redimensiona as imagens de fundo
        self.surf = pygame.image.load('./asset/5.1.png')
        self.surf = pygame.transform.scale(self.surf, (800, 600))
        self.overlay_img = pygame.image.load('./asset/4.png')
        self.overlay_img = pygame.transform.scale(self.overlay_img, (800, 600))

        self.estado_menu = "principal"

        # posições dos botões
        # pygame.Rect(X, Y, Largura, Altura)
        self.btn_jogar_rect = pygame.Rect(300, 320, 200, 40)
        self.btn_controles_rect = pygame.Rect(300, 380, 200, 40)
        self.btn_voltar_rect = pygame.Rect(300, 480, 200, 40)
        self.btn_sair_rect = pygame.Rect(300, 420, 200, 40)

    def checar_clique(self, pos_mouse):
        if self.estado_menu == "principal":
            if self.btn_jogar_rect.collidepoint(pos_mouse):
                pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN))
                return "iniciar"

            elif self.btn_controles_rect.collidepoint(pos_mouse):
                self.estado_menu = "controles"
                return None

            elif self.btn_sair_rect.collidepoint(pos_mouse):
                return "sair"

        elif self.estado_menu == "controles":
            if self.btn_voltar_rect.collidepoint(pos_mouse):
                self.estado_menu = "principal"
                return None

        return None

    def draw(self):
        #desenha o fundo igual para ambas as telas
        self.screen.blit(self.surf, (30, 0))
        self.screen.blit(self.overlay_img, (0, 0))

        # Hover
        pos_mouse = pygame.mouse.get_pos()

        # Menu principal
        if self.estado_menu == "principal":
            title = self.font_title.render("MIGUEL", True, (255, 215, 0))
            subtitle1 = self.font_sub.render("O colecionador de moedas", True, (255, 215, 0))
            cor_sair = (255, 0, 0) if self.btn_sair_rect.collidepoint(pos_mouse) else (255, 255, 255)
            opcoes3 = self.font_sub.render("SAIR DO JOGO", True, cor_sair)
            self.screen.blit(opcoes3, (400 - opcoes3.get_width() // 2, self.btn_sair_rect.y))

            # Efeito Hover no botão JOGAR
            cor_jogar = (255, 255, 255) if not self.btn_jogar_rect.collidepoint(pos_mouse) else (0, 255, 0)
            txt_jogar = self.font_sub.render("JOGAR", True, cor_jogar)

            # Efeito Hover no botão CONTROLES
            cor_controles = (255, 255, 255) if not self.btn_controles_rect.collidepoint(pos_mouse) else (0, 255, 0)
            txt_controles = self.font_sub.render("CONTROLES", True, cor_controles)

            # Renderiza os elementos na tela
            self.screen.blit(title, (400 - title.get_width() // 2, 180))
            self.screen.blit(subtitle1, (400 - subtitle1.get_width() // 2, 230))

            # Desenha os textos centralizados nos botões
            self.screen.blit(txt_jogar, (400 - txt_jogar.get_width() // 2, self.btn_jogar_rect.y))
            self.screen.blit(txt_controles, (400 - txt_controles.get_width() // 2, self.btn_controles_rect.y))

        elif self.estado_menu == "controles":
            titulo_ctrl = self.font_title.render("CONTROLES", True, (255, 215, 0))
            ctrl1 = self.font_sub.render("Movimentação: Setas ou WASD", True, (255, 255, 255))
            ctrl2 = self.font_sub.render("Pular: Barra de Espaço ou W / Seta Cima", True, (255, 255, 255))

            # Efeito Hover no botão VOLTAR
            cor_voltar = (255, 255, 255) if not self.btn_voltar_rect.collidepoint(pos_mouse) else (255, 0, 0)
            txt_voltar = self.font_sub.render("VOLTAR", True, cor_voltar)

            # Renderiza os textos de instruções
            self.screen.blit(titulo_ctrl, (400 - titulo_ctrl.get_width() // 2, 180))
            self.screen.blit(ctrl1, (400 - ctrl1.get_width() // 2, 280))
            self.screen.blit(ctrl2, (400 - ctrl2.get_width() // 2, 340))

            # botão de voltar
            self.screen.blit(txt_voltar, (400 - txt_voltar.get_width() // 2, self.btn_voltar_rect.y))
