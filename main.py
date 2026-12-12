import pygame

pygame.init()

#Screen Setup
Width = 1000
Height = 600

screen = pygame.display.set_mode(Width, Height)
pygame.display.set_caption("Gold Rush Game")
clock = pygame.time.Clock()
#Colors and Fonts
BACKGROUND = (30,30,30)
GOLD = (255,215,0)
BROWN = (150, 100, 40)
WHITE = (255, 255, 255)
GRAY = (100,100,100)
GREEN = (70,140,70)

title_font = pygame.font.Font(None, 140)
button_font = pygame.font.Font(None, 40)
character_font = pygame.font.Font(None, 35)

#characters

class Character:
    def __init__(self, name, x, y):
        self.name = name
        self.rect = pygame.Rect(x, y, 220,250)
        self.selected = False
    def draw(self, surface):
        if self.selected:
            color = GREEN
        else:
            color = GRAY
        pygame.draw.rect(surface, color, self.rect)
        name_text = character_font.render(self.name, True, WHITE)
        name_rect = name_text.get_rect()
        name_rect.center = self.rect.center
        surface.blit(name_text, name_rect)
        