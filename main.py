import pygame
from pygame.locals import K_w, K_s, K_UP, K_DOWN

from Pelota import Pelota
from Pala import Pala
from Settings import Settings

pygame.init()
pygame.font.init()

def main():
    settings = Settings()
    clock = pygame.time.Clock()
    counter_font = pygame.font.Font(None, 50)
    
    screen = pygame.display.set_mode((settings.DISPLAY.get("MAX_WIDTH"), settings.DISPLAY.get("MAX_HEIGHT")))
    ball = Pelota()
    pala_izq = Pala(15, "Player")
    pala_drcha = Pala(settings.DISPLAY.get("MAX_WIDTH") - 15, "Computer")
    
    pygame.key.set_repeat(1, 25)
    while True:
        p1_counter_surface = counter_font.render(f"{pala_izq.get_points()}", False, "GREEN")
        p2_counter_surface = counter_font.render(f"{pala_drcha.get_points()}", False, "GREEN")
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == K_w:
                    pala_izq.up()
                if event.key == K_s:
                    pala_izq.down()
                if event.key == K_UP:
                    pala_drcha.up()
                if event.key == K_DOWN:
                    pala_drcha.down()

        # Mover la bola
        result = ball.update()
        if result == settings.CROSS_BORDERS.get("LEFT"):
            pala_drcha.point()
            ball.reset()
        elif result == settings.CROSS_BORDERS.get("RIGHT"):
            pala_izq.point()
            ball.reset()
        ball.collision(pala_drcha)
        ball.collision(pala_izq)
        # Limpiar la escena para evitar estelas
        screen.fill((0, 0, 0))
        screen.blit(p1_counter_surface, (200, 15))
        screen.blit(p2_counter_surface, (settings.DISPLAY.get("MAX_WIDTH") - 200, 15))
        
        screen.blit(ball.image, ball.rect)
        screen.blit(pala_izq.image, pala_izq.rect)
        screen.blit(pala_drcha.image, pala_drcha.rect)

        pygame.display.flip()
        clock.tick(60)
if __name__ == '__main__':
    main()
        