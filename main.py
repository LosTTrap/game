import pygame

print('Iniciando')
pygame.init()
win = pygame.display.set_mode((600, 480))
print('Finalizando')

print('Loop Iniciando')
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()


